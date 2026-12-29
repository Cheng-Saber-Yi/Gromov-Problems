"""Build both simplex verifiers and compare a complete replay with the archive."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parent
PARTITIONS = 32
FACTORED_PARTITION = 19
FLAGS = ["-O3", "-std=c++17", "-ffp-contract=off"]
PLANE_OUTPUT = re.compile(
    r"part (\d+)/(\d+), visited (\d+) leaves (\d+) depth (\d+) "
    r"cuts by tests (\d+) (\d+) (\d+)"
)
ROUNDING_GUARD = """
#include <cfenv>
#include <cstdio>
#include <cstdlib>
#include <limits>

static_assert(std::numeric_limits<double>::is_iec559 &&
              std::numeric_limits<double>::digits == 53 &&
              std::numeric_limits<double>::max_exponent == 1024,
              "The certificate requires IEEE binary64.");
#ifdef __FAST_MATH__
#error "The certificate requires fast-math to be disabled."
#endif

namespace {
struct RoundingGuard {
    RoundingGuard() {
        if (std::fegetround() != FE_TONEAREST) {
            std::fputs("The certificate requires round-to-nearest.\\n", stderr);
            std::exit(EXIT_FAILURE);
        }
    }
};
const RoundingGuard rounding_guard;
}
"""


def run(command):
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(
            f"{command!r} exited with status {result.returncode}\n"
            f"{result.stdout}{result.stderr}"
        )
    return result


def verify_sources(archived):
    hashes = {}
    for source in json.loads((ROOT / "SOURCE_HASHES.json").read_text()):
        name = source["file"]
        data = (ROOT / name).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        expected = archived["sources"][source["frozen_source"]]
        if digest != source["sha256"] or expected != {
            "sha256": digest,
            "bytes": len(data),
        }:
            raise RuntimeError(f"Source does not match the archive: {name}")
        hashes[name] = digest
    if set(hashes) != {"axis_certificate.py", "plane_certificate.cpp"}:
        raise RuntimeError("The source inventory must contain both verifiers.")
    return hashes


def replay_band(executable, expected):
    part = expected["band"]
    start = time.monotonic()
    result = run([str(executable), str(part), str(PARTITIONS)])
    match = PLANE_OUTPUT.fullmatch(result.stdout.strip())
    if match is None:
        raise RuntimeError(f"Malformed output for partition {part}: {result.stdout!r}")
    reported_part, reported_total, *counts = map(int, match.groups())
    if (
        (reported_part, reported_total) != (part, PARTITIONS)
        or counts != expected["counts"]
        or result.stdout != expected["stdout"]
        or result.stderr != expected["stderr"]
        or expected["exit_code"] != 0
    ):
        raise RuntimeError(
            f"Partition {part} differs from the archived replay.\n"
            f"Expected: {expected['stdout']}Actual: {result.stdout}{result.stderr}"
        )
    visits, leaves, _, *split_counts = counts
    if visits != 2 * leaves - 1 or sum(split_counts) != leaves - 1:
        raise RuntimeError(f"Inconsistent tree counts for partition {part}")
    return {
        "band": part,
        "variant": expected["variant"],
        "counts": counts,
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "elapsed_seconds": round(time.monotonic() - start, 3),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cxx", default="c++", help="C++17 compiler executable")
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1))
    parser.add_argument("--report", type=Path, help="write a JSON record on success")
    args = parser.parse_args()
    if not 1 <= args.jobs <= PARTITIONS:
        parser.error(f"--jobs must be between 1 and {PARTITIONS}")

    archived = json.loads((ROOT / "REPLAY_SUMMARY.json").read_text())
    hashes = verify_sources(archived)
    expected = sorted(archived["bands"], key=lambda record: record["band"])
    if [record["band"] for record in expected] != list(range(PARTITIONS)):
        raise RuntimeError("The archive must contain every partition exactly once.")
    for record in expected:
        variant = "factored" if record["band"] == FACTORED_PARTITION else "standard"
        if record["variant"] != variant:
            raise RuntimeError(f"Wrong verifier variant for partition {record['band']}")

    start = time.monotonic()
    axis = run([sys.executable, str(ROOT / "axis_certificate.py")])
    if any(
        getattr(axis, field) != archived["axis"][field]
        for field in ("stdout", "stderr")
    ):
        raise RuntimeError(f"Axis verification differs from the archive:\n{axis.stdout}")
    print("Axis certificate matches the archive.", flush=True)

    compiler = run([args.cxx, "--version"]).stdout
    with tempfile.TemporaryDirectory(prefix="simplex-replay-") as tmp:
        build = Path(tmp)
        guard = build / "rounding_guard.cpp"
        guard.write_text(ROUNDING_GUARD)
        executables = {}
        for variant in ("standard", "factored"):
            binary = build / variant
            define = ["-DUSE_FACTORED_BOUND"] if variant == "factored" else []
            run([
                args.cxx, *FLAGS, *define, str(guard),
                str(ROOT / "plane_certificate.cpp"), "-o", str(binary),
            ])
            executables[variant] = binary

        bands = []
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            jobs = [
                pool.submit(replay_band, executables[row["variant"]], row)
                for row in expected
            ]
            for job in as_completed(jobs):
                result = job.result()
                bands.append(result)
                print(result["stdout"].strip(), flush=True)

    bands.sort(key=lambda band: band["band"])
    columns = list(zip(*(band["counts"] for band in bands)))
    totals = [max(col) if i == 2 else sum(col) for i, col in enumerate(columns)]
    if totals != archived["totals"]:
        raise RuntimeError(f"Aggregate counts differ from the archive: {totals}")
    elapsed = round(time.monotonic() - start, 3)
    if args.report is not None:
        report = {
            "sources": hashes,
            "compiler": compiler,
            "compiler_flags": FLAGS,
            "factored_partition": FACTORED_PARTITION,
            "axis": {"exit_code": axis.returncode, "stdout": axis.stdout},
            "bands": bands,
            "totals": totals,
            "elapsed_seconds": elapsed,
        }
        args.report.write_text(json.dumps(report, indent=2) + "\n")
    print(f"All {PARTITIONS} partitions match the archive in {elapsed:.1f} s.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
