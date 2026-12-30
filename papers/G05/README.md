# G05 · The large-inradius Dirichlet spectrum of the full spin twist in dimension four

[All papers](../../README.md) · [简体中文](README.zh-CN.md) · [Paper, 20 pp.](G05-Large-Inradius-Spectrum.pdf) · [LaTeX](main.tex) · [Appendix A files](verification/)

This is the 11 December 2026 manuscript on large inradius. The related finite-radius studies of marked quotient balls and normal balls are separate projects.

## Question and scope

Gromov asks when an inradius bound $R$ and sectional curvature pinching ensure the existence of a nonzero almost harmonic spinor twisted by the spin bundle. [Four Lectures on Scalar Curvature, §4.6.4(A), p. 246](https://arxiv.org/pdf/1908.10612#page=246)

The paper treats compact oriented spin four-manifolds with smooth boundary, inradius at least $R$ and $-1-\delta\le K\le-1$. It uses the full spin twist, with zero trace in every component. The squared operator corresponds to the Hodge problem over all form degrees. Write $F_4(R,\delta)$ for the supremum of the lowest squared energy over these manifolds. The threshold in the norm formulation is $\sqrt{F_4(R,\delta)}$.

- **Theorem 1.1, p. 2.** As $R$ tends to infinity with fixed sufficiently small $\delta\ge0$, the first exponential correction involves the exact marked moment $641/6144$ of the unit cubic Hantzsche–Wendt manifold. In equation (1.4) the second coefficient is $B_{\ast}$ at constant curvature and $B_{\ast}+S_{\ast}/2$ for fixed positive pinching, with $S_{\ast}>0$.
- **Theorem 1.2, p. 2.** The paper gives a transition formula when the pinching varies with $R$ under the stated limiting ratio. The estimates are asymptotic. The general finite-radius problem, other dimensions and §4.6.4(B) lie outside these claims.

## Appendix A · Exact arithmetic

For the folded mark $p$ let $m(p)$ be its mean squared distance to the points of the flat quotient. The set $\mathcal A$ consists of the three maximizing marks listed in Appendix A. The certified bound is

$$
m(p)+\frac{\operatorname{dist}(p,\mathcal A)^2}{96}\le \frac{641}{6144}.
$$

The [global program](verification/verify_cubic_marked_moment.py) computes rational cell moments and subdivides boxes. The [local program](verification/verify_cubic_marked_stability.py) imports the first and checks nine centers. The inputs are embedded. Use Python 3.9 or later with the standard library, with assertions enabled and `PYTHONOPTIMIZE` unset. Run from the repository root.

```sh
(
  set -e
  cd papers/G05/verification
  python3 -B verify_cubic_marked_moment.py --complement 18 --stability
  python3 -B verify_cubic_marked_stability.py
)
```

[Recorded output](verification/expected-output.txt) · Python 3.11.0

| Check | Expected result |
|:---|:---|
| Boxes visited / strictly excluded / passed to the local argument | 20,585 / 18,000 / 12 |
| Largest center denominator | 4,194,304 |
| Local centers | 3 maximizing marks and 6 corners, all 9 rational bounds above $1/96$ |

Only the last column of the local output converts a fraction to a decimal for display. These checks cover the flat marked moment. The geometric reduction, collar construction and spectral asymptotics require separate mathematical review.

## AI contribution and review

AI contributed substantially to exploration, proof development, drafting, certificate code and internal review. Early Rethlas-OSV runs used GPT-6.2-Astra for generation and GPT-6-Sol for automated checking. The later integrated manuscript was reviewed in the drafting session. The early run records do not establish model attribution for each later argument. Independent human verification of the whole proof and priority remain unconfirmed. See the [collection history](../../README.md).

## Build

From the repository root, use a recent TeX Live installation. The bibliography is included. The build produces `main.pdf` and leaves the archived PDF unchanged.

```sh
(
  set -e
  cd papers/G05
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
```
