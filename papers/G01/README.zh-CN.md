# G01 · 浸入超曲面和环面的曲率

[全部论文](../../README.zh-CN.md) · [English](README.md)

**Gromov §10.D 的余维一问题。** 闭连通非球面流形能否作为超曲面浸入欧氏单位球，使最大绝对主曲率小于 3？达到 3 时，Gromov 提出的标准管面及其有限覆盖是否给出了所有可能？定理 1.1 同时处理这两个问题。[《Lectures on Immersions with Controlled Curvatures》§10.D 及脚注 33，第 36 页](https://arxiv.org/pdf/2511.01796#page=36)

相关的环面最优曲率问题见《Four Lectures on Scalar Curvature》§3.7.3 的问题 III。

| 阅读顺序 | PDF | LaTeX |
|:---|:---|:---|
| 临界分类 · 2026 年 12 月 18 日 | [球面定理与刚性，13 页](sphere-rigidity/G01-Sphere-Rigidity.pdf) | [main.tex](sphere-rigidity/main.tex) |
| 环面估计 · 2026 年 12 月 17 日 | [环面管的刚性，20 页](torus-curvature/G01-Torus-Curvature.pdf) | [main.tex](torus-curvature/main.tex) |
| 20 页稿的辅助证明和计算证书 | [补充材料 S1–S9，18 页](torus-curvature/G01-Torus-Curvature-Supplement.pdf) | [supplement.tex](torus-curvature/supplement.tex) |

20 页稿和补充材料由较早的 27 页预印本修订而来。13 页稿将长稿定理 2.1 的下界推进到全部等号情形的分类。两篇稿件共享的阈值定理计为一项结果。查临界值 3 的等号分类请读短稿，查三环面估计请读长稿。

## 余维一的尖锐下界与完整等号分类

记 $\rho$ 为最小包围球半径， $\kappa$ 为最大绝对主曲率。源流形光滑、闭、连通，维数 $n\ge2$。非球面指源流形与标准球面不微分同胚。浸入允许自交。

**定理 1.1。** 对上述非球面源流形的任意光滑浸入 $F:M^n\to\mathbb R^{n+1}$，有

$$
\boxed{\rho(F)\cdot\kappa(F)\ge 3}
$$

**等号成立当且仅当**存在整数 $1\le p<n$ 和有限光滑覆盖 $\pi:M\to S^p\times S^{n-p}$，使得经过欧氏相似变换后 $F=G_p\circ\pi$。这里 $G_p$ 是以半径为 2 的圆 $p$ 维球面为核心、管半径为 1 的标准管面参数化。

$$
G_p(u,z)=\big((2+z_0)u,z'\big),\qquad
u\in S^p,\quad z=(z_0,z')\in S^{n-p}.
$$

每个模型都满足 $\rho=3$ 和 $\kappa=1$，因此该下界在每个维数都能达到。只有当一个因子为圆周时，才可能有非平凡的连通覆盖。在闭单位球内，允许正交变换后，使 $\kappa$ 最小的模型为 $G_p/3$，核心半径为 $2/3$，管半径为 $1/3$。

**推论 1.2。** 对 $r,s\ge1$， $S^r\times S^s$ 的 $\rho\kappa$ 最小值为 3。在相似变换意义下，极小像由 $G_r$ 和 $G_s$ 给出，且在 $r\ne s$ 时彼此不同。特别地，二维环面浸入闭单位三维球时， $\kappa$ 的最小值为 3。允许正交变换后，所有极小浸入均由 $G_1/3$ 及其有限覆盖给出。

**推论 7.1。** 若存在全局单位法向，使主曲率落在 $[-1/a,1/b]$ 内， $a,b>0$，则非球面源满足 $\rho\ge a+b+\min(a,b)$。取等模型的核心半径为 $a+b$，管半径为 $\min(a,b)$。式 (7.2) 对每个三环面浸入排除了取等的可能。

## 长稿中的环面问题

记 $C_n$ 为 $\mathbb T^n$ 浸入 $\mathbb R^{n+1}$ 时 $\rho\kappa$ 的下确界。对一般三环面，长稿给出的范围是

$$
\frac{167}{50}<C_3\le 1+2\sqrt{2}.
$$

- **统一下界。** 定理 6.1 和推论 7.2 使用共形拉普拉斯算子检验中的一致正余量。对 $n\ge3$ 且不容许正标量曲率度量的闭源流形，一般估计为 $\rho\kappa>\max\{33/10,\sqrt{n+1/10}\}$。
- **有附加假设的尖锐结果。** 若处处有同一个非零单重主曲率（定理 3.1），或满足定理 5.1 的全局双重翘曲和形算子对角化等假设，锐界为 $1+2\sqrt{2}$。推论 4.3 和定理 4.4 处理以二维环面为核心、在指定归一化下满足 $E_O\le0$ 的正则球包络。等号模型是绕两个圆半径均为 2 的 Clifford 环面所作的单位管及其有限覆盖。一般 $C_3$ 的精确值仍开放。
- **四维空间中的二维环面。** 推论 4.5 以 $K_{\max}$ 表示第二基本形式在同一单位切向量上取值的最大模。对浸入 $\mathbb R^4$ 的 $\mathbb T^2$， $\rho K_{\max}$ 的最小值为 $\sqrt{2}$。相似变换意义下，取等者为 Clifford 环面及其有限覆盖。

## AI 参与和人工审查

两篇稿件均记载了 GPT-6.2-Astra 参与数学探索、GPT-6.3-Astra 参与后期语言与行文修订。[总说明](../../README.zh-CN.md) 另列出更早使用 GPT-6-Astra 的研究阶段。目前的记录难以将每条定理逐一归属到具体模型。

- **球面定理稿。** 据第 13 页的声明，AI 参与了第 2 节双法向偏移证明的改写，并生成了第 3 至 7 节的完整证明初稿，涉及反向流长度估计、半圆和条带粘合等步骤。Codex 参与了文献检索、撰写、修订、证明审读及符号核验。两轮 AI 辅助审读后，引言中的极小量、临界集范围和焦时术语得到澄清。
- **环面长稿和补充材料。** 研究与修订记录还列出 AI 参与的证明探索、多项式证书构造、核验程序编写、撰稿、翻译和审读。精确计算检查几何证明所用的代数不等式。
- **人工审查。** 两稿全部证明的独立人工核验均待确认。整体等号分类、几何与谱论归约及文献优先权仍需独立评估。所收录的稿件中，作者资料和部分声明尚待确认。

## 编译 PDF

以下命令块分别从仓库根目录执行，使用完整的 TeX Live 环境。两个目录各有一份 `main.tex`。长稿最后一次编译将嵌入补充材料、清单和 18 份数据表。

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

## 复算

使用 Python 3.9 或更新版本。符号核验和 `independent_3d.py` 需要 SymPy，已用 1.14.0 版测试。其余命令只需 Python 标准库。

```sh
python3 papers/G01/verification/identities.py
python3 papers/G01/verification/review_identities.py
```

这两个可选脚本分别检查 17 组恒等式和 23 项局部计算，覆盖范围有重叠。13 页稿的几何证明可独立阅读。

```sh
(
  set -e
  cd papers/G01/torus-curvature/anc
  python3 check_all.py
  python3 independent_3d.py
  python3 compare_bessel.py
)
```

| 计算 | 预期结果 |
|:---|:---|
| `check_all.py` | 各行合计 18 组系数、200 项多项式不等式、3,603 个终止子矩形 |
| `independent_3d.py` | 半径 $167/50$，余量 $1/100000$，10 项检验共 831 个终止子矩形 |
| `compare_bessel.py` | 补充材料 S9 的有理数比较通过 |

三维复算使用同一份原始系数表，另行实现多项式构造和 Bernstein 细分。各组输入和计数详见[清单](torus-curvature/anc/manifest.json)、[系数表](torus-curvature/anc/data/)和[复算说明](torus-curvature/anc/README.zh.md)。
