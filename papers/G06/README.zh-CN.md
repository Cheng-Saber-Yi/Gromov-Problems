# G06 · 曲面 Lipschitz 稳定化统一下界的反例

[全部论文](../../README.zh-CN.md) · [English](README.md) · [英文论文，5 页](G06-Lipschitz-Stabilization.pdf) · [LaTeX 源码](main.tex)

## 问题与结论

定义域乘上一条实直线后，映到相应维数单位球面的非零度映射，其最优 Lipschitz 常数能降低多少？Gromov 在 [《Four Lectures on Scalar Curvature》§7.4，第 351 页](https://arxiv.org/pdf/1908.10612v6#page=351) 单独提出曲面问题。早期版本还问，相应的半径能否严格增大。[§4.2.1，印刷页码 76](https://arxiv.org/pdf/1908.10612v1#page=77)

设 $X$ 是闭连通定向黎曼曲面。记 $L_2$ 为光滑非零度映射 $X\to S^2$ 的 Lipschitz 常数下确界， $L_3^{\mathrm{st}}$ 为 $X\times\mathbb R\to S^3$ 的相应下确界。目标均为单位球面，取标准圆度量。圆柱使用完整的乘积度量，映射在紧集外的每一端为常值。

**定理 1.1。** 稿件构造的曲面 $X_r$ 满足 $L_2(X_r)\ge b/r$，而圆柱上存在度数为 1、两端同值的光滑映射，Lipschitz 常数有统一上界 $K$。因此

$$
\frac{L_3^{\mathrm{st}}(X_r)}{L_2(X_r)}\le \frac{Kr}{b}\longrightarrow 0 .
$$

即使两边都限定度数为 1，结论仍成立。曲面和度量随参数变化。本文没有给出固定亏格下的结论，讨论的量是 $k=1$ 的 Lipschitz 常数。讲义中 $k=2$ 的体积范数问题不在本文结论范围内。

## 证明与版本关系

- **引理 2.1，第 2–3 页。** 沿用 [Guth 第 5 节的构造思想](https://arxiv.org/pdf/math/0501027v1#page=27)，用式 (1) 的距离估计和显式插值证明同伦分解。分解所经过的映射同时保留曲面的基本类信息。
- **引理 3.1 与定理 1.1 的证明，第 4–5 页。** 两个复射影平面按复定向做连通和，其交叉型正定。自交数为 2 的球面与指定直线的交数为 1。加上时间方向后法丛平凡，固定的管邻域压缩映射在各圆柱上诱导度数为 1 的映射。
- **注 3.2，第 5 页。** 原构造只用一个复射影平面和一条二次曲线，度数为 2，已足以回答非零度问题。注 3.3 解释了映射空间中的闭路表述。

## AI 参与及审查状态

Rethlas-OSV 的原运行记录显示，度数 2 的候选证明由 GPT-6-Sol 生成，GPT-5.6-Sol 参与自动审查。本次由 Codex 重建度量估计、提出度数 1 的加强、审读证明、检索文献并撰写英文稿。原运行的自动审查早于此次加强。独立人工核验和优先权均待确认。

## 编译

安装 TeX Live 后，从仓库根目录运行以下命令。证明无需计算证书。

~~~sh
(
  set -e
  cd papers/G06
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
~~~
