# G05 · 四维全自旋扭曲的大内半径 Dirichlet 谱

[全部论文](../../README.zh-CN.md) · [English](README.md) · [英文论文，20 页](G05-Large-Inradius-Spectrum.pdf) · [LaTeX 源码](main.tex) · [附录 A 复算文件](verification/)

*The Large-Inradius Dirichlet Spectrum of the Full Spin Twist in Dimension Four* · 2026 年 12 月 11 日。本稿研究大内半径渐近问题。有限半径的标记商空间球和正规测地球另有专题稿。

## 原题与适用范围

Gromov 询问内半径下界 $R$ 和截面曲率夹逼在什么条件下能保证存在非零的自旋丛扭曲近调和旋量。[《Four Lectures on Scalar Curvature》§4.6.4(A)，第 246 页](https://arxiv.org/pdf/1908.10612#page=246)

本文考虑具有光滑边界的紧致定向四维自旋流形，内半径至少为 $R$，截面曲率满足 $-1-\delta\le K\le-1$。采用全自旋扭曲，要求所有分量的边界迹为零。平方算子对应所有次数微分形式的 Hodge 问题。记该类流形上最低平方能量的上确界为 $F_4(R,\delta)$。原题以范数表示的阈值是 $\sqrt{F_4(R,\delta)}$。

- **定理 1.1，第 2 页。** 固定充分小的 $\delta\ge0$ 并令 $R$ 趋于无穷。第一指数修正项用到单位立方 Hantzsche–Wendt 流形的精确标记矩 $641/6144$。式 (1.4) 中第二指数项的系数在恒曲率时为 $B_{\ast}$，在固定正夹逼时为 $B_{\ast}+S_{\ast}/2$，其中 $S_{\ast}>0$。
- **定理 1.2，第 2 页。** 当夹逼宽度随 $R$ 改变且满足指定极限比例时，稿件给出系数的过渡公式。一般有限半径问题、其他维数和 §4.6.4(B) 均在本稿结论之外。

## 附录 A · 精确算术复算

在对称折叠后的区域内，记 $m(p)$ 为标记点 $p$ 到平坦商空间各点的平方距离均值，集合 $\mathcal A$ 由附录 A 列出的三个极大标记组成。证书所核验的界为

$$
m(p)+\frac{\operatorname{dist}(p,\mathcal A)^2}{96}\le \frac{641}{6144}.
$$

[全局程序](verification/verify_cubic_marked_moment.py) 计算有理数胞腔矩并细分区域。[局部程序](verification/verify_cubic_marked_stability.py) 导入前者，检验九个中心。输入数据已内嵌。使用 Python 3.9 或更高版本及标准库，保持断言开启，不设置 `PYTHONOPTIMIZE`。从仓库根目录运行。

```sh
(
  set -e
  cd papers/G05/verification
  python3 -B verify_cubic_marked_moment.py --complement 18 --stability
  python3 -B verify_cubic_marked_stability.py
)
```

[本次复算输出](verification/expected-output.txt) · Python 3.11.0

| 项目 | 预期结果 |
|:---|:---|
| 遍历盒数 / 严格排除数 / 转交局部证明的终端盒数 | 20,585 / 18,000 / 12 |
| 最大中心公分母 | 4,194,304 |
| 局部中心 | 3 个极大标记与 6 个角点，9 个有理数下界均大于 $1/96$ |

局部输出的最后一列将分数转为小数，仅用于显示。复算覆盖平坦商空间的标记矩。几何归约、领圈构造和谱渐近展开仍需另行审查。

## AI 参与和人工审查

AI 深度参与探索、证明推导、起草、证书编程和内部审读。早期 Rethlas-OSV 记录显示，GPT-6.2-Astra 生成候选论证，GPT-6-Sol 进行自动检查。后期统一稿在起草会话内复核。早期记录不足以逐项认定后续论证所用的模型。尚未确认有独立人工审查者完整核验全稿及文献优先权。另见[仓库研究历程](../../README.zh-CN.md)。

## 编译

在仓库根目录使用较新的 TeX Live 执行以下命令。参考文献已内嵌。生成的 `main.pdf` 不会覆盖归档 PDF。

```sh
(
  set -e
  cd papers/G05
  for pass in 1 2 3; do
    pdflatex -no-shell-escape -halt-on-error main.tex
  done
)
```
