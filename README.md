# Gromov Problems

[简体中文](README.zh-CN.md)

Three research manuscripts and one supplement on Gromov’s questions about immersed hypersurfaces, tori and scalar curvature on spherical complements.

> **Research status** · All three manuscripts are working drafts. Independent human verification of the full proofs remains unconfirmed. The results below are claims of the manuscripts. The guides identify open cases and explain what the computations check.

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

## Reading guide

- **G01 · Two-tori.** For the two-torus in the unit three-ball, the minimum of $\kappa$ is three. The minimizers are the standard torus with major radius $2/3$ and minor radius $1/3$ and its finite covers, up to orthogonal transformations. This gives the two-dimensional case of *Four Lectures on Scalar Curvature*, §3.7.3, Question III.
- **G01 · Unequal curvature bounds.** Corollary 7.1 treats two-sided nonspherical hypersurfaces whose principal curvatures lie in $[-1/a,1/b]$ for $a,b>0$. The sharp radius bound is $\rho\ge a+b+\min(a,b)$.
- **G01 · Tori.** The 20-page paper shares the threshold theorem with the 13-page paper. It studies a different equality problem for tubes over tori. For unrestricted immersed three-tori in the unit four-ball, it gives $167/50 < C_3 \le 1+2\sqrt{2}$. The exact infimum remains open. The 18-page supplement accompanies this paper.
- **G02 · Spherical complements.** The paper studies proper length-nonincreasing maps to certain spherical complements, constructs strict counterexamples for sufficiently dense finite deletions and treats conformal removability under a zero-capacity hypothesis. A classification of all deletions and the specific eight-point configuration in $S^3$ remain open.

## Research process and review

Generative AI contributed substantially to the research, including exploration, candidate proofs, manuscript drafting, reference checks, verification code and proof review. The extent varied by paper. For example, the 13-page paper records that AI generated full proof drafts for its equality classification and its extension to unequal curvature bounds.

According to the project’s research history, some results were developed with **GPT-6-Astra** before GPT-6.2 became available. Other results were developed with **GPT-6.2-Astra** before GPT-6.3 became available. The G01 manuscripts also credit **GPT-6.3-Astra** for later editorial work. The available records support only partial attribution by stage. A model named in a revised draft may have worked on the exposition after the original argument was developed.

The [G01 guide](papers/G01/README.md) and [G02 guide](papers/G02/README.md) describe the documented roles of AI, the status of human review and the scope of each result. Author details and the full division of human and AI contributions remain to be confirmed. Automated review and successful computations leave the global proofs and priority claims open to independent scrutiny.

## Building and reproducing the calculations

The sources are unpacked next to the PDFs. Each guide includes build commands starting at the repository root. The PDF filenames distinguish the archived copies from local build products.

| Paper | Reproducible checks | Requirements |
|:---|:---|:---|
| G01 · Sphere theorem | [Local identities](papers/G01/verification/) | Python 3 and SymPy |
| G01 · Tori | [18 rational certificates and verification programs](papers/G01/torus-curvature/anc/README.md) | Python 3.9+ and SymPy for the separate three-dimensional check |
| G02 · Theorem 6.1 | [Axis and plane certificates for the simplex construction](papers/G02/supplements/README.txt) | Python 3 and a C++17 compiler with the specified floating-point behavior |
