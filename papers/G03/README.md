# G03 · Curvature thresholds for unitary connections on metric spheres

[All papers](../../README.md) · [简体中文](README.zh-CN.md) · [Paper, 30 pp.](G03-Metric-Spheres.pdf) · [Main LaTeX file](main.tex)

*Flat-Component Mergers of Curvature-Bounded Unitary Connections on Metric Spheres* · 4 December 2026

## Gromov’s question

When can any two connections with curvature at most $b_1$ be joined through connections with curvature at most $b_2>b_1$? [Four Lectures on Scalar Curvature, §4.1.4(a), p. 218](https://arxiv.org/pdf/1908.10612#page=218)

The manuscript studies smooth unitary connections on the trivial Hermitian bundle of rank $k$ over a metric sphere. It keeps gauge-equivalent connections as distinct points. Curvature is measured in operator norm on unit simple bivectors. The question concerns the components reached from the smaller space. Other components of the larger space may remain.

## Sharp threshold on a family of polar metrics

Write $h$ for the unit round metric on $S^{n-1}$. For $R>0$ and smooth $0<a(\theta)\le 1$ with $a=1$ near both poles, put

$$
g_a=R^2\big(a(\theta)^2 d\theta^2+a(\theta)^{-2}\sin^2\theta h\big),\qquad T_a=\frac{1}{2R^2}.
$$

- **Proposition 7.3, p. 14.** For every $n\ge 3$ and every rank, a connection with curvature at most $b_1<T_a$ can be joined to a flat connection under any strictly larger bound.
- **Theorem 7.4, p. 15.** If $n=2m+1\ge3$, $k\ge2^m$ and $0\le b_1<T_a$, the answer is affirmative exactly when $b_2\ge T_a$. The endpoint is attained. The proof combines the polar construction with a Clifford path credited to Li–Su–Wang.
- **Theorem 7.7 and Corollary 7.8, p. 17.** On round spheres the paper also treats higher homotopy in the strict subcritical range, giving a partial answer to §4.1.4(b). Proposition 7.9 treats the closed critical sublevel on the round three-sphere in rank two.

**Limits.** The exact criterion above is specific to the indicated metrics, ranks and source bounds. The general metric threshold and its attainment, the general polar critical source and the unrestricted rank-two transition for nonround Berger metrics remain open in this paper.

## AI contribution and review

Generative AI assisted proof exploration, drafting and consistency checks. The Rethlas-OSV record for the polar construction names GPT-6.2-Astra for candidate generation and GPT-6-Sol for automated review. That run reached `READY_FOR_HUMAN`. Later focused reviews of the revised polar and heat-flow arguments were interrupted. Independent human verification of the full manuscript and priority remain unconfirmed. See the [collection history](../../README.md).

## Source and build

Keep [repair2026.tex](repair2026.tex), [polar2026.tex](polar2026.tex), [round-flow2026.tex](round-flow2026.tex) and [berger12.tex](berger12.tex) beside [main.tex](main.tex). This paper has no separate computational certificate. Its proofs are in the five source files.

From the repository root, use a recent TeX Live installation. The bibliography is included. The build produces `main.pdf` and leaves the archived PDF unchanged.

```sh
(
  set -e
  cd papers/G03
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
```
