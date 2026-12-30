# G03 · 度量球面上酉联络的曲率阈值

[全部论文](../../README.zh-CN.md) · [English](README.md) · [英文论文，30 页](G03-Metric-Spheres.pdf) · [LaTeX 主文件](main.tex)

*Flat-Component Mergers of Curvature-Bounded Unitary Connections on Metric Spheres* · 2026 年 12 月 4 日

## Gromov 的问题

任意两个曲率不超过 $b_1$ 的联络，能否用一条曲率始终不超过 $b_2>b_1$ 的联络路径连接？[《Four Lectures on Scalar Curvature》§4.1.4(a)，第 218 页](https://arxiv.org/pdf/1908.10612#page=218)

稿件研究度量球面上平凡秩 $k$ Hermitian 丛的光滑酉联络。规范等价的联络仍视为不同的点。曲率上界取单位简单二向量上的算子范数。问题只要求从较小空间出发的各分支在较大空间中合并，较大空间仍可能有其他分支。

## 一族极坐标度量的尖锐阈值

记 $h$ 为 $S^{n-1}$ 上的单位圆度量。取 $R>0$ 和光滑函数 $0<a(\theta)\le 1$，要求两极附近 $a=1$。令

$$
g_a=R^2\big(a(\theta)^2 d\theta^2+a(\theta)^{-2}\sin^2\theta h\big),\qquad T_a=\frac{1}{2R^2}.
$$

- **命题 7.3，第 14 页。** 对任意维数 $n\ge3$ 和任意秩，曲率不超过 $b_1<T_a$ 的联络均可在任意严格大于 $b_1$ 的上界内连接到平坦联络。
- **定理 7.4，第 15 页。** 当 $n=2m+1\ge3$、秩 $k\ge2^m$ 且 $0\le b_1<T_a$ 时，分支合并当且仅当 $b_2\ge T_a$。临界值可以达到。证明将极坐标构造与 Li–Su–Wang 的 Clifford 路径结合。
- **定理 7.7 和推论 7.8，第 17 页。** 圆球严格亚临界范围内的高阶同伦群结果也部分回答了 §4.1.4(b)。命题 7.9 处理圆三球面秩二联络的闭临界子水平集。

**结论边界。** 上述精确判据限于给定的度量族、秩和初始曲率范围。一般度量的精确阈值及其可达性、一般极坐标度量从临界值出发的情形，以及非圆 Berger 度量下不限路径的秩二阈值仍未解决。

## AI 参与和人工审查

生成式 AI 参与证明探索、起草和一致性检查。极坐标构造的 Rethlas-OSV 记录显示，GPT-6.2-Astra 生成候选证明，GPT-6-Sol 进行自动审查。该轮达到 `READY_FOR_HUMAN`。后来针对修订版极坐标论证和热流论证的两项专项审查中断。尚未确认有独立人工审查者完整核验全稿及文献优先权。另见[仓库研究历程](../../README.zh-CN.md)。

## 源码和编译

将 [repair2026.tex](repair2026.tex)、[polar2026.tex](polar2026.tex)、[round-flow2026.tex](round-flow2026.tex) 和 [berger12.tex](berger12.tex) 与 [main.tex](main.tex) 放在同一目录。证明包含在这五份源码中，本稿没有独立计算证书。

在仓库根目录使用较新的 TeX Live 执行以下命令。参考文献已内嵌。生成的 `main.pdf` 不会覆盖归档 PDF。

```sh
(
  set -e
  cd papers/G03
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
```
