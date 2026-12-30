# G04 · Holonomy and sharp curvature thresholds for noncompact connections on surfaces

[All papers](../../README.md) · [简体中文](README.zh-CN.md) · [Paper, 22 pp.](G04-Surface-Holonomy.pdf) · [LaTeX](main.tex)

The 4 December 2026 manuscript brings the reduction estimates, endpoint counterexamples and critical compactness results together in one paper.

## Relation to Gromov’s problem

Gromov asks how curvature and parallel transport in a nonflat bundle might control an associated Hilbert bundle with extra structure suitable for an index theorem. [Four Lectures on Scalar Curvature, §6.3.1, p. 301](https://arxiv.org/pdf/1908.10612#page=301)

This paper treats a principal $\mathrm{PSL}_2(\mathbb R)$ bundle $P$ over a closed connected oriented Riemannian surface. The associated fibers are hyperbolic planes. A compact reduction gives a circle connection and ordinary character lines. The general Hilbert-bundle construction with compatible Fredholm structure remains open here.

## Results and hypotheses

- **Sections 2–3.** Based holonomy controls a comparison reduction. Two fiber points and a finite marking give curvature and energy bounds. Theorem 3.2 gives the chiral Dirac index $m e(P)$ for the character line of weight $m$. This index is nonzero when both factors are nonzero.
- **Theorems 4.1 and 4.3, pp. 7–8.** For a fixed Hermitian line of nonzero degree and $2<p<\infty$, the sharp curvature exponent for the joint supremum and covariant gradient estimate is $q_{\ast}(p)=2p/(p+2)$. The right side controls the first-order defects and the square root of the bracket norm.
- **Theorem 9.1, p. 13.** For the supremum alone, an $L\log L$ bound on the compact curvature suffices. The estimate fails for each $L\log^\beta L$ budget with $0\le\beta<1$, even on a fixed degree-one line over a flat torus.
- **Sections 10–11.** The minimizing reduction uses $e(P)\ne0$. Under the compactness hypotheses, Theorem 11.3 gives convergence of parallel transport along each fixed piecewise regular path on the selected subsequence.

## AI contribution and review

Generative AI contributed to proof development and checking, literature comparison and writing. The early Orlicz endpoint run used GPT-6-Astra. The later critical compactness run used GPT-6.2-Astra for generation and GPT-6-Sol for automated review. An earlier integrated draft underwent automated review before §11 was incorporated. That review could not compare the published Wu–Zhang theorem on harmonic metrics with its preprint. This dependency and the full revised proof remain subject to independent human verification. See the [collection history](../../README.md).

## Build

The single source includes the analytic counterexamples. There is no separate computational certificate.

From the repository root, use a recent TeX Live installation. The bibliography is included. The build produces `main.pdf` and leaves the archived PDF unchanged.

```sh
(
  set -e
  cd papers/G04
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
```
