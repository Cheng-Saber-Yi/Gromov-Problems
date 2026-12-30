# Gromov Problems

[简体中文](README.zh-CN.md)

Seven research manuscripts and one supplement across six projects on Gromov’s questions about immersed hypersurfaces, spherical complements, connections, twisted Dirac spectra and Lipschitz stabilization.

> **Research status** · All seven manuscripts are working drafts. Independent human verification of the full proofs remains unconfirmed. The results below are claims of the manuscripts. The guides identify open cases and explain what the computations check.

## G01 · Gromov’s §10.D problem in codimension one

Can a closed connected manifold of dimension $n\ge 2$ that is not diffeomorphic to $S^n$ immerse smoothly in the Euclidean unit $(n+1)$-ball with all principal curvatures of absolute value less than three? Gromov also proposed the equality models. [*Lectures on Immersions with Controlled Curvatures*, §10.D and footnote 33, p. 36](https://arxiv.org/pdf/2511.01796#page=36)

**Sharp lower bound.** Theorem 1.1 of the 13-page manuscript gives a negative answer. For any smooth immersion $F:M^n\to\mathbb R^{n+1}$ of such a manifold, let $\rho(F)$ be the smallest enclosing radius and $\kappa(F)$ the largest absolute principal curvature. Then

$$
\boxed{\rho(F)\cdot\kappa(F)\ge 3}
$$

**Complete equality classification.** Equality holds if and only if, up to a Euclidean similarity, $F$ is a finite smooth covering of the unit tube around a round $p$-sphere of radius two, for some $1\le p<n$. In the unit ball the models minimizing $\kappa$ have core radius $2/3$ and tube radius $1/3$. [Theorem 1.1, p. 1](papers/G01/sphere-rigidity/G01-Sphere-Rigidity.pdf) · [Tube formula and covering maps](papers/G01/README.md)

## Manuscripts

| Problem | Manuscript (PDF) | Pages | LaTeX |
|:---|:---|---:|:---|
| [G01](papers/G01/README.md) · §10.D | [A sharp sphere theorem and rigidity for hypersurfaces in Euclidean balls](papers/G01/sphere-rigidity/G01-Sphere-Rigidity.pdf) | 13 | [Source](papers/G01/sphere-rigidity/main.tex) |
| [G01](papers/G01/README.md) · §3.7.3 | [A sharp sphere theorem and rigidity of tubes over tori in Euclidean balls](papers/G01/torus-curvature/G01-Torus-Curvature.pdf) | 20 | [Source](papers/G01/torus-curvature/main.tex) |
| G01 · Supplement | [Supporting proofs and computational details, S1–S9](papers/G01/torus-curvature/G01-Torus-Curvature-Supplement.pdf) | 18 | [Source](papers/G01/torus-curvature/supplement.tex) |
| [G02](papers/G02/README.md) · §3.9(a) | [Scalar curvature rigidity of spherical complements](papers/G02/G02-Spherical-Complements.pdf) | 44 | [Source](papers/G02/manuscript.tex) |
| [G03](papers/G03/README.md) · §4.1.4(a) | [Flat-component mergers of curvature-bounded unitary connections on metric spheres](papers/G03/G03-Metric-Spheres.pdf) | 30 | [Source files](papers/G03/) |
| [G04](papers/G04/README.md) · §6.3.1 | [Holonomy and sharp curvature thresholds for noncompact connections on surfaces](papers/G04/G04-Surface-Holonomy.pdf) | 22 | [Source](papers/G04/main.tex) |
| [G05](papers/G05/README.md) · §4.6.4(A) | [The large-inradius Dirichlet spectrum of the full spin twist in dimension four](papers/G05/G05-Large-Inradius-Spectrum.pdf) | 20 | [Source](papers/G05/main.tex) |
| [G06](papers/G06/README.md) · §7.4 | [A counterexample to uniform Lipschitz stabilization for surfaces](papers/G06/G06-Lipschitz-Stabilization.pdf) | 5 | [Source](papers/G06/main.tex) |

## Reading guide

- **G01 · Two-tori.** For the two-torus in the unit three-ball, the minimum of $\kappa$ is three. The minimizers are the standard torus with major radius $2/3$ and minor radius $1/3$ and its finite covers, up to orthogonal transformations. This gives the two-dimensional case of *Four Lectures on Scalar Curvature*, §3.7.3, Question III.
- **G01 · Unequal curvature bounds.** Corollary 7.1 treats two-sided nonspherical hypersurfaces whose principal curvatures lie in $[-1/a,1/b]$ for $a,b>0$. The sharp radius bound is $\rho\ge a+b+\min(a,b)$.
- **G01 · Tori.** The 20-page paper shares the threshold theorem with the 13-page paper. It studies a different equality problem for tubes over tori. For unrestricted immersed three-tori in the unit four-ball, it gives $167/50 < C_3 \le 1+2\sqrt{2}$. The exact infimum remains open. The 18-page supplement accompanies this paper.
- **G02 · Spherical complements.** The paper studies proper length-nonincreasing maps to certain spherical complements, constructs strict counterexamples for sufficiently dense finite deletions and treats conformal removability under a zero-capacity hypothesis. A classification of all deletions and the specific eight-point configuration in $S^3$ remain open.
- **G03 · Unitary connections.** On the specified polar spheres of dimension $n=2m+1\ge3$ and rank $k\ge2^m$, all connections below a fixed subcritical bound merge into one path component exactly when the larger bound reaches $1/(2R^2)$ or higher. The arbitrary-metric problem remains open.
- **G04 · Surface holonomy.** In the surface model the paper relates holonomy to compact reductions and a twisted Dirac index. For lines of nonzero degree and $p>2$, the joint estimate has sharp exponent $2p/(p+2)$ and the supremum estimate has an $L\log L$ endpoint. The general Hilbert-bundle question remains open.
- **G05 · Large inradius.** For spin four-manifolds with boundary and sectional curvature close to $-1$, the paper gives two exponential corrections to the extremal squared Dirichlet energy for the full spin twist. Appendix A certifies the flat marked moment $641/6144$.
- **G06 · Lipschitz stabilization.** [Theorem 1.1](papers/G06/G06-Lipschitz-Stabilization.pdf) gives $\inf (L_3^{\mathrm{st}}/L_2)=0$ over closed connected oriented surfaces with varying genus and metric. On the surfaces, the Lipschitz constants of all nonzero-degree maps to the unit two-sphere have a lower bound tending to infinity. On their products with the real line, degree-one maps to the unit three-sphere have a common Lipschitz bound and the same value at both ends. The conclusion holds even when both degrees must equal one.

## Research process and review

Generative AI contributed substantially to the research, including exploration, candidate proofs, manuscript drafting, reference checks, verification code and proof review. The extent varied by paper. For example, the 13-page paper records that AI generated full proof drafts for its equality classification and its extension to unequal curvature bounds.

According to the project’s research history, some results were developed with **GPT-6-Astra** before GPT-6.2 became available. Other results were developed with **GPT-6.2-Astra** before GPT-6.3 became available. The G01 manuscripts also credit **GPT-6.3-Astra** for later editorial work. The available records support only partial attribution by stage. A model named in a revised draft may have worked on the exposition after the original argument was developed.

The individual guides ([G01](papers/G01/README.md) · [G02](papers/G02/README.md) · [G03](papers/G03/README.md) · [G04](papers/G04/README.md) · [G05](papers/G05/README.md) · [G06](papers/G06/README.md)) describe the documented roles of AI, the status of human review and the scope of each result. The manuscripts list Yi Cheng and give a correspondence email on the final page. The full division of human and AI contributions remains to be confirmed. Automated review and successful computations leave the global proofs and priority claims open to independent scrutiny.

## Building and reproducing the calculations

The sources are unpacked next to the PDFs. Each guide includes build commands starting at the repository root. The PDF filenames distinguish the archived copies from local build products.

| Paper | Build or verification | Requirements |
|:---|:---|:---|
| G01 · Sphere theorem | [Local identities](papers/G01/verification/) | Python 3 and SymPy |
| G01 · Tori | [18 rational certificates and verification programs](papers/G01/torus-curvature/anc/README.md) | Python 3.9+ and SymPy for the separate three-dimensional check |
| G02 · Theorem 6.1 | [Axis and plane certificates for the simplex construction](papers/G02/supplements/README.txt) | Python 3 and a C++17 compiler with the specified floating-point behavior |
| G03 · Metric spheres | [Build the paper from five LaTeX files](papers/G03/README.md) | TeX Live, no separate computational certificate |
| G04 · Surface holonomy | [Build the paper and analytic counterexamples](papers/G04/README.md) | TeX Live, no separate computational certificate |
| G05 · Appendix A | [Rational moment and stability checks](papers/G05/README.md) · [Recorded output](papers/G05/verification/expected-output.txt) | Python 3.9+ standard library |
| G06 · Lipschitz stabilization | [Build the paper](papers/G06/README.md) | TeX Live, no separate computational certificate |
