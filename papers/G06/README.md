# G06 · A counterexample to uniform Lipschitz stabilization for surfaces

[All papers](../../README.md) · [简体中文](README.zh-CN.md) · [Paper, 5 pp.](G06-Lipschitz-Stabilization.pdf) · [LaTeX](main.tex)

## Question and result

How much can the optimal Lipschitz constant of a nonzero-degree map to a sphere decrease on taking a product with the real line? Gromov singles out the surface case in [Four Lectures on Scalar Curvature, §7.4, p. 351](https://arxiv.org/pdf/1908.10612v6#page=351). An earlier version asks whether the corresponding radius can increase strictly. [§4.2.1, printed p. 76](https://arxiv.org/pdf/1908.10612v1#page=77)

For a closed connected oriented Riemannian surface $X$, write $L_2$ for the infimum over smooth nonzero-degree maps $X\to S^2$ and $L_3^{\mathrm{st}}$ for the analogous infimum on $X\times\mathbb R\to S^3$. Both spheres are unit round. The cylinder has the full product metric. Maps on it are constant on each end outside a compact set.

**Theorem 1.1.** The paper constructs surfaces $X_r$ with $L_2(X_r)\ge b/r$ and a single upper bound $K$ for the Lipschitz constants of smooth degree-one cylinder maps. The maps have the same value at both ends. Thus

$$
\frac{L_3^{\mathrm{st}}(X_r)}{L_2(X_r)}\le \frac{K r}{b}\longrightarrow 0 .
$$

The ratio still tends to zero if both degrees are required to equal one. The surfaces and their metrics vary. The argument gives no fixed-genus conclusion and concerns $k=1$. The $k=2$ volume norm in the lectures is a separate question.

## Proof and provenance

- **Lemma 2.1, pp. 2–3.** The proof adapts [Guth’s construction, §5](https://arxiv.org/pdf/math/0501027v1#page=27). The distance estimate (1) and an explicit interpolation give a homotopy factorization through the same map that carries the fundamental class.
- **Lemma 3.1 and Theorem 1.1, pp. 4–5.** In the oriented connected sum of two complex projective planes, the intersection form is positive definite. A sphere of self-intersection two pairs once with the chosen line. Its normal bundle becomes trivial after adding the time direction. A fixed collapse map then gives degree one on all the cylinders.
- **Remark 3.2, p. 5.** The earlier construction uses a conic in a single projective plane and gives degree two. This already suffices for the nonzero-degree question. Remark 3.3 explains the loop of maps interpretation.

## Research and review

The original Rethlas-OSV run records GPT-6-Sol for generation and GPT-5.6-Sol for automated review of the degree-two argument. Codex reconstructed the metric estimates, developed the degree-one refinement, checked the proof and literature, and drafted the English text. The earlier automated review predates the refinement. Independent human verification and priority remain unconfirmed.

## Building the paper

Run from the collection root with TeX Live. The proof requires no computational certificate.

~~~sh
(
  set -e
  cd papers/G06
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
~~~
