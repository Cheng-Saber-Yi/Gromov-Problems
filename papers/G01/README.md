# G01 · Curvature of immersed hypersurfaces and tori

[All manuscripts](../../README.md) · [简体中文](README.zh-CN.md)

**Gromov’s §10.D problem.** Can a closed connected nonspherical manifold immerse as a hypersurface in the Euclidean unit ball with maximum absolute principal curvature below three? At three, do Gromov’s tubes and their finite covers exhaust the possibilities? Theorem 1.1 addresses both questions in codimension one. [*Lectures on Immersions with Controlled Curvatures*, §10.D and footnote 33, p. 36](https://arxiv.org/pdf/2511.01796#page=36)

The related question for tori appears in *Four Lectures on Scalar Curvature*, §3.7.3, Question III.

| Reading order | PDF | LaTeX |
|:---|:---|:---|
| Classification at the threshold · 18 December 2026 | [Sphere theorem and rigidity, 13 pp.](sphere-rigidity/G01-Sphere-Rigidity.pdf) | [main.tex](sphere-rigidity/main.tex) |
| Estimates for tori · 17 December 2026 | [Rigidity of tubes over tori, 20 pp.](torus-curvature/G01-Torus-Curvature.pdf) | [main.tex](torus-curvature/main.tex) |
| Proofs and certificates for the 20-page paper | [Supplement S1–S9, 18 pp.](torus-curvature/G01-Torus-Curvature-Supplement.pdf) | [supplement.tex](torus-curvature/supplement.tex) |

The 20-page paper and supplement revise an earlier 27-page preprint. The 13-page paper develops the bound from Theorem 2.1 of the longer paper into a classification. The shared inequality counts as one result. Cite the shorter paper for equality at three and the longer paper for the three-torus estimates.

## Codimension one · Sharp lower bound and complete equality classification

Let $\rho$ denote the smallest enclosing radius and $\kappa$ the maximum absolute principal curvature. The source is closed, connected and smooth, of dimension $n\ge 2$. A nonspherical source is one that is not diffeomorphic to the standard sphere. Self-intersections are allowed.

**Theorem 1.1.** Every smooth immersion $F:M^n\to\mathbb R^{n+1}$ of such a nonspherical source satisfies

$$
\boxed{\rho(F)\cdot\kappa(F)\ge 3}
$$

**Equality holds if and only if** there are an integer $1\le p<n$ and a finite smooth covering $\pi:M\to S^p\times S^{n-p}$ such that, up to a Euclidean similarity, $F=G_p\circ\pi$. Here $G_p$ parametrizes the unit tube around a round $p$-sphere of radius two.

$$
G_p(u,z)=\big((2+z_0)u,z'\big),\qquad
u\in S^p,\quad z=(z_0,z')\in S^{n-p}.
$$

Each model has $\rho=3$ and $\kappa=1$, so the bound is sharp in every dimension. A nontrivial connected cover is possible only when a factor is a circle. In the closed unit ball the models minimizing $\kappa$ are $G_p/3$ up to orthogonal transformations, with core radius $2/3$ and tube radius $1/3$.

**Corollary 1.2.** For $S^r\times S^s$ with $r,s\ge1$, the minimum of $\rho\kappa$ is three. The minimizing images are those of $G_r$ and $G_s$ up to similarity, distinct if $r\ne s$. In particular the two-torus in the unit three-ball has $\min\kappa=3$, attained by $G_1/3$ and its finite covers up to orthogonal transformations.

**Corollary 7.1.** If a global unit normal gives principal curvatures in $[-1/a,1/b]$ for $a,b>0$, the nonspherical bound becomes $\rho\ge a+b+\min(a,b)$. At equality the core has radius $a+b$ and the tube has radius $\min(a,b)$. Equation (7.2) excludes equality for each individual three-torus.

## What the longer paper adds

Write $C_n$ for the infimum of $\rho\kappa$ over immersions of $\mathbb T^n$ in $\mathbb R^{n+1}$. For unrestricted three-tori the claimed range is

$$
\frac{167}{50}<C_3\le 1+2\sqrt{2}.
$$

- **Uniform lower bound.** Theorem 6.1 and Corollary 7.2 use a uniform positive margin in the conformal Laplacian tests. For closed sources of dimension $n\ge3$ admitting no metric of positive scalar curvature, the general estimate is $\rho\kappa>\max\{33/10,\sqrt{n+1/10}\}$.
- **Sharp bounds under additional hypotheses.** The value $1+2\sqrt{2}$ is sharp with a fixed nonzero simple principal curvature everywhere (Theorem 3.1), or under the global doubly warped and diagonal shape-operator hypotheses of Theorem 5.1. Corollary 4.3 and Theorem 4.4 treat regular envelopes over a two-torus with $E_O\le0$ at the prescribed normalization. The equality model is the unit tube over the Clifford torus with both circle radii equal to two, allowing finite covers. The exact unrestricted $C_3$ remains open.
- **Two-tori in four dimensions.** In Corollary 4.5, $K_{\max}$ is the largest norm of the second fundamental form evaluated twice on a unit tangent vector. For $\mathbb T^2$ immersed in $\mathbb R^4$, the sharp product $\rho K_{\max}$ is $\sqrt{2}$. Equality gives the Clifford torus and its finite covers up to similarity.

## AI contribution and review

Both manuscripts credit GPT-6.2-Astra for mathematical exploration and GPT-6.3-Astra for later work on language and presentation. The [collection history](../../README.md) also records earlier work with GPT-6-Astra. A theorem-by-theorem model history is unavailable.

- **Sphere theorem.** The declaration on page 13 records AI assistance with the two-offset proof in §2 and full AI-generated drafts of the proofs in §§3–7, including the backward-flow estimate, semicircles and strip gluing. Codex assisted with literature searches, drafting, revision, proof review and symbolic checks. Two rounds of AI-assisted review led to clarifications in the introduction.
- **Torus paper and supplement.** The research and revision history also records AI assistance with proof exploration, construction of polynomial certificates, writing verification code, drafting, translation and review. The exact computations test inequalities used in the geometric argument.
- **Human review.** Independent human verification of either complete manuscript remains unconfirmed. The global classification, the geometric and spectral reductions and the priority of the results require independent assessment. Funding and competing-interest declarations remain to be completed in the torus paper.

## Building the PDFs

Run each block from the collection root with a full TeX Live installation. The two directories have separate `main.tex` files. The final pass in the second block embeds the supplement, manifest and 18 data tables.

```sh
(
  set -e
  cd papers/G01/sphere-rigidity
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
```

```sh
(
  set -e
  cd papers/G01/torus-curvature
  for source in main main main supplement supplement supplement main; do
    pdflatex -no-shell-escape -halt-on-error "$source.tex"
  done
)
```

## Reproducing the checks

Use Python 3.9 or newer. The symbolic checks and `independent_3d.py` require SymPy, tested with version 1.14.0. The other commands use the Python standard library.

```sh
python3 papers/G01/verification/identities.py
python3 papers/G01/verification/review_identities.py
```

These optional scripts check 17 groups of identities and 23 partly overlapping local tests. The 13-page proof is self-contained.

```sh
(
  set -e
  cd papers/G01/torus-curvature/anc
  python3 check_all.py
  python3 independent_3d.py
  python3 compare_bessel.py
)
```

| Computation | Expected result |
|:---|:---|
| `check_all.py` | 18 coefficient tables, 200 polynomial inequalities and 3,603 terminal rectangles across all rows |
| `independent_3d.py` | Ten tests at $167/50$, margin $1/100000$, 831 terminal rectangles |
| `compare_bessel.py` | Rational comparisons for supplement §S9 pass |

The separate three-dimensional implementation uses the same coefficient table and reconstructs the polynomials and Bernstein subdivisions. See the [manifest](torus-curvature/anc/manifest.json), [coefficient tables](torus-curvature/anc/data/) and [arithmetic guide](torus-curvature/anc/README.md) for inputs and individual counts.
