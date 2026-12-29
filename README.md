# Gromov Problems

[简体中文](README.zh-CN.md)

Three research manuscripts and one supplement on questions from Gromov’s *Four Lectures on Scalar Curvature*. G01 concerns curvature bounds for immersions in Euclidean balls. G02 concerns scalar curvature on open subsets of the round sphere.

> **Research status** · All three manuscripts are working drafts. Independent human verification of the full proofs remains unconfirmed. The results below are claims of the manuscripts. The guides identify open cases and explain what the computations check.

## Manuscripts

| Problem | Manuscript (PDF) | Pages | LaTeX |
|:---|:---|---:|:---|
| [G01](papers/G01/README.md) · §3.7.3 | [A sharp sphere theorem and rigidity for hypersurfaces in Euclidean balls](papers/G01/sphere-rigidity/G01-Sphere-Rigidity.pdf) | 13 | [Source](papers/G01/sphere-rigidity/main.tex) |
| [G01](papers/G01/README.md) · §3.7.3 | [A sharp sphere theorem and rigidity of tubes over tori in Euclidean balls](papers/G01/torus-curvature/G01-Torus-Curvature.pdf) | 20 | [Source](papers/G01/torus-curvature/main.tex) |
| G01 · Supplement | [Supporting proofs and computational details, S1–S9](papers/G01/torus-curvature/G01-Torus-Curvature-Supplement.pdf) | 18 | [Source](papers/G01/torus-curvature/supplement.tex) |
| [G02](papers/G02/README.md) · §3.9(a) | [Scalar curvature rigidity of spherical complements](papers/G02/G02-Spherical-Complements.pdf) | 44 | [Source](papers/G02/manuscript.tex) |

## Reading guide

- **G01 · Equality at three.** For a closed connected nonspherical hypersurface in Euclidean space, the product of the enclosing radius and the largest absolute principal curvature is at least three. The 13-page paper classifies the equality cases, including multiple covers. It also treats unequal bounds on the two signs of curvature.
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
