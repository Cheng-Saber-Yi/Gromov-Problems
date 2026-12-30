# G02 · Scalar curvature rigidity of spherical complements

[All manuscripts](../../README.md) · [简体中文](README.zh-CN.md) · [Paper, 44 pp.](G02-Spherical-Complements.pdf) · [LaTeX](manuscript.tex) · [Computational supplement](supplements/README.txt)

The 4 December 2026 revision supersedes the earlier 41-page draft. It clarifies the relation to prior work, separates length and area comparisons and includes instructions for replaying the certificate in Theorem 6.1.

## Question and scope

In *Four Lectures on Scalar Curvature*, §3.9(a), Gromov asks for further deletions from the round sphere whose complements retain scalar curvature rigidity. Write $q$ for the unit round metric on $S^n$, $n\ge3$, and let $Y=S^n\setminus\Sigma$ be the connected complement of a closed set.

**Length comparison.** The fixed-source question asks whether $g\ge q$ and $\mathrm{Scal}_g\ge n(n-1)$ force $g=q$ on $Y$. The mapping version uses a smooth proper map $f:M^n\to Y$ of nonzero degree from a connected oriented spin manifold without boundary. It assumes $g\ge f^*q$ and the same scalar curvature bound, and asks whether $f$ is a global isometry.

- **Theorem 2.1.** The manuscript claims both forms of rigidity for every closed subset of a great $S^{n-3}$, including the complement of a great $S^2$ in $S^5$. The source metric may be incomplete and unbounded at the ends.
- **Theorem 6.1.** In $S^3$ the certified region contains the five open balls of radius $1/7000$ centered at the vertices of a regular simplex. The result concerns nonempty finite deletions contained in that region.
- **Theorems 7.1–7.2 and Corollary 7.4.** Sufficiently dense finite deletions admit metrics with $g\ge4q$ and $\mathrm{Scal}_g>n(n-1)$. Along a sequence of covering radii tending to $\pi/2$ from below, rigid and nonrigid examples occur at the same radius.

**Area comparison and removability.** Theorem 9.2 starts with a closed connected spin manifold $(X^n,b)$, a smooth map $F:X\to S^n$ of nonzero degree and a closed set $Z$ of zero $W^{1,2}$ capacity with connected complement. For smooth positive $u$ on that complement, assume

$$
g=u^{4/(n-2)}b,\qquad
\mathrm{Scal}_g\ge n(n-1)\,\lVert\Lambda^2dF\rVert_{g,q}.
$$

The stated conclusion is that $F$ is a diffeomorphism and $g=c^2F^*q$ for some $c>0$, so $g$ extends smoothly across $Z$. The conclusion strengthens to $c=1$ under the two separate bounds

$$
\mathrm{Scal}_g\ge n(n-1),\qquad \lVert\Lambda^2dF\rVert_{g,q}\le1.
$$

**Open questions.** The paper gives families of examples for §3.9(a). The general classification and §3.9(b) remain outside its conclusions. Appendix A leaves both rigidity questions open for the eight points $\{\pm e_1,\ldots,\pm e_4\}\subset S^3$. The symbol $C_3$ in that appendix denotes this set. In G01 it denotes a three-torus curvature infimum.

## Relation to earlier work

The introduction and §9 distinguish the following statements.

- Wang–Wang–Xie already cover the fixed-source comparison for closed subsets of a great $S^{n-3}$ under the additional upper bound $g\le Cq$. Theorem 2.1 treats proper maps on open sources and allows unbounded metrics.
- The existence of the one-puncture area counterexample follows from Wang–Xie, Remark 1.6, by restriction to a chart and rescaling. Section 9 gives the reduction and an explicit flat-fiber construction with quantitative bounds. Theorem 9.2 concerns removability under the conformal and capacity hypotheses above.

## AI contribution and review

Rethlas-OSV was used to explore cases, generate candidate arguments, consolidate results, draft the English manuscript and conduct automated proof reviews. Records for the English drafting run identify GPT-6.2-Astra as the generator and GPT-6-Sol as the automated verifier. Later AI-assisted work included revisions to §9, literature comparisons and certificate replay. The [collection history](../../README.md) covers earlier model generations. The available records do not support assigning every argument to a particular model.

Independent human verification of the whole paper remains unconfirmed. The recorded AI reviews and certificate replays cover specific arguments and tests. The analytic estimates, geometric reduction and coverage of the tested domains in §6 require mathematical review alongside the code. The full history of human contributions remains to be confirmed.

## Building and replaying the certificate

Run from the repository root with a recent TeX Live installation. The bibliography is included in `manuscript.tex`.

```sh
(
  set -e
  cd papers/G02
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error manuscript.tex
  done
)
```

Use Python 3.9 or newer and a C++17 compiler. Run Python with assertions enabled. The [driver](supplements/replay_certificate.py) checks the [source hashes](supplements/SOURCE_HASHES.json), runs the [rational axis test](supplements/axis_certificate.py), builds two variants of the [plane verifier](supplements/plane_certificate.cpp) in a temporary directory and compares every partition with the [archived output](supplements/REPLAY_SUMMARY.json).

```sh
python3 papers/G02/supplements/replay_certificate.py
```

The plane calculation assumes IEEE 754 binary64, rounding to nearest and no fast-math or floating-point contraction. The driver uses `-ffp-contract=off` and checks the rounding mode at startup. Partition 19 uses the factored bound. All other partitions use the standard bound. See the [rounding probe](supplements/ROUNDING_ENVIRONMENT.json) and [technical notes](supplements/README.txt).

| Check | Expected result |
|:---|:---|
| Axis leaves, south / north | 130, 16, 16 / 96, 16, 16 |
| Plane partitions | All 32 match, numbered 0–31 |
| Visits / terminal boxes | 178,333,358 / 89,166,695 |
| Maximum split depth | 34 |

The computational verification covers the axis and plane tests for the simplex construction in Theorem 6.1.
