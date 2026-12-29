Computational supplements for the three-dimensional simplex construction

axis_certificate.py and plane_certificate.cpp are unchanged, byte-identical
copies of the programs used in the construction. SOURCE_HASHES.json records
their identities. No certificate code was changed during English revision.

The manuscript supplies the analytic reduction, interval bounds, closed-domain
coverage and interpretation of each test. Termination alone does not prove
those reductions. The strict calculations use IEEE 754 binary64 in nearest
rounding mode and the documented outward bounds and compiler assumptions.

A fresh execution on 24 November 2026 reproduced the Python certificate and
all 32 plane-certificate partitions. The aggregate counts are 178333358 visits,
89166695 leaves, maximum split depth 34, and test cuts 10811 / 89155015 / 837.
Partition 19 used the factored variant; all other partitions used the standard
variant. Every process exited zero. REPLAY_SUMMARY.json preserves per-partition
counts, outputs and timings without workstation-specific command paths.
ROUNDING_ENVIRONMENT.json records the compiler-environment probe; it is not a
portability guarantee or a trace of every floating-point operation.

Full replay with Python 3 and a C++17 compiler:
  python3 replay_certificate.py
For example, to use Clang with six workers and save a JSON report:
  python3 replay_certificate.py --cxx clang++ --jobs 6 --report replay.json

The driver checks the verifier source hashes, runs the axis certificate,
and builds both plane verifiers with -O3 -std=c++17 -ffp-contract=off.
A separate translation unit checks binary64 and round-to-nearest in each
plane verifier process before main. The driver compares each exit status,
partition output, and aggregate count with REPLAY_SUMMARY.json. It exits
nonzero on failure or a mismatch.

To run the programs directly, start with the axis certificate:
  python3 axis_certificate.py
The southern leaf counts are 130, 16, 16; northern counts are 96, 16, 16.

Build the direct version with a conforming C++17 compiler:
  c++ -O3 -std=c++17 -ffp-contract=off plane_certificate.cpp -o plane_certificate
Run each partition j (0 through 31) with:
  ./plane_certificate j 32
For partition 19, compile a second executable with -DUSE_FACTORED_BOUND and
run it with arguments 19 32. Do not use fast-math, reassociation or fused
multiply-add. See Section 6 for the distinction between the two versions.

The code, analytic correspondence and citation support were subjected to
mathematical review; this is not formal machine verification. Human review of
the paper remains pending. Original raw execution records are retained in the
separate private review-evidence package.
