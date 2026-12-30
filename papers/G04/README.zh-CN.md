# G04 · 曲面上非紧联络的平行移动与尖锐曲率阈值

[全部论文](../../README.zh-CN.md) · [English](README.md) · [英文论文，22 页](G04-Surface-Holonomy.pdf) · [LaTeX 源码](main.tex)

*Holonomy and Sharp Curvature Thresholds for Noncompact Connections on Surfaces* · 2026 年 12 月 4 日。此稿将约化估计、端点反例和临界紧性合为一篇。

## 与 Gromov 原题的关系

Gromov 询问如何利用非平坦丛的曲率与平行移动，控制具有适当附加结构、可用于指标定理的相关 Hilbert 丛。[《Four Lectures on Scalar Curvature》§6.3.1，第 301 页](https://arxiv.org/pdf/1908.10612#page=301)

本文处理闭连通定向黎曼曲面上的 $\mathrm{PSL}_2(\mathbb R)$ 主丛 $P$，关联纤维为双曲平面。紧约化给出圆群联络和普通特征线丛。一般非平坦丛上具有相容 Fredholm 结构的 Hilbert 丛构造仍未解决。

## 主要结果与假设

- **第 2–3 节。** 用基点闭路的平行移动控制比较约化。两个纤维点和有限标记给出曲率与能量界。定理 3.2 给出权重为 $m$ 的特征线丛的手征 Dirac 指标 $m e(P)$。两个因子均非零时，指标非零。
- **定理 4.1、4.3，第 7–8 页。** 固定非零次数的 Hermitian 线丛，取 $2<p<\infty$。联合控制上确界与协变梯度的尖锐曲率指数为 $q_{\ast}(p)=2p/(p+2)$。估计右端含一阶缺陷项和括号项范数的平方根。
- **定理 9.1，第 13 页。** 单独控制上确界时，紧联络曲率满足 $L\log L$ 界即可。对任意 $0\le\beta<1$，改用 $L\log^\beta L$ 界时，即使在平坦环面上固定一个次数为 1 的线丛，估计也会失效。
- **第 10–11 节。** 极小约化使用 $e(P)\ne0$。在紧性定理的假设下，定理 11.3 给出所选子列沿每条预先固定的分段正则路径的平行移动收敛。

## AI 参与和人工审查

生成式 AI 参与证明生成与检查、文献比较和写作。早期 Orlicz 端点研究使用 GPT-6-Astra。后期临界紧性研究由 GPT-6.2-Astra 生成候选证明，GPT-6-Sol 自动审查。早先合稿的自动审查在第 11 节并入前完成，当时未能逐项比对 Wu–Zhang 调和度量定理的正式发表版与预印本。该外部依赖及修订稿全部证明仍需独立人工核验。另见[仓库研究历程](../../README.zh-CN.md)。

## 编译

单份源码包含解析反例的构造，本稿没有独立计算证书。

在仓库根目录使用较新的 TeX Live 执行以下命令。参考文献已内嵌。生成的 `main.pdf` 不会覆盖归档 PDF。

```sh
(
  set -e
  cd papers/G04
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
```
