# Gromov 问题研究稿

[English](README.md)

本仓库收录六个项目的七篇研究稿和一份补充材料，涉及 Gromov 提出的浸入曲率、球面删集刚性、联络曲率、扭曲 Dirac 谱和 Lipschitz 稳定化问题。

> **审查状态** · 七篇论文均为研究稿，尚未确认有独立人工审查者完整核验全部证明。下文概括各稿提出的数学结论。各项目的阅读说明列出开放问题和计算核验范围。

## G01 · Gromov §10.D 中欧氏球内的余维一问题

设 $n\ge 2$， $M^n$ 是与标准球面 $S^n$ 不微分同胚的闭连通光滑流形。它能否光滑浸入欧氏单位 $(n+1)$ 维球，使所有主曲率的绝对值都严格小于 3？Gromov 还提出了临界值处的预期模型。[《Lectures on Immersions with Controlled Curvatures》§10.D 及脚注 33，第 36 页](https://arxiv.org/pdf/2511.01796#page=36)

**尖锐下界。** 13 页稿的定理 1.1 给出否定回答。对任意光滑浸入 $F:M^n\to\mathbb R^{n+1}$，记 $\rho(F)$ 为最小包围球半径， $\kappa(F)$ 为最大绝对主曲率，则

$$
\boxed{\rho(F)\cdot\kappa(F)\ge 3}
$$

**完整等号分类。** 等号成立当且仅当经过欧氏相似变换后， $F$ 是标准管面的有限光滑覆盖。管面的核心是半径为 2 的圆 $p$ 维球面，管半径为 1，其中 $1\le p<n$。在单位球内达到最小曲率时，核心半径为 $2/3$，管半径为 $1/3$。[定理 1.1，第 1 页](papers/G01/sphere-rigidity/G01-Sphere-Rigidity.pdf) · [管面公式与覆盖映射](papers/G01/README.zh-CN.md)

## 论文目录

| 问题 | 论文 PDF | 页数 | LaTeX |
|:---|:---|---:|:---|
| [G01](papers/G01/README.zh-CN.md) · §10.D | [欧氏球内超曲面的尖锐球面定理与刚性](papers/G01/sphere-rigidity/G01-Sphere-Rigidity.pdf) | 13 | [源码](papers/G01/sphere-rigidity/main.tex) |
| [G01](papers/G01/README.zh-CN.md) · §3.7.3 | [欧氏球内的尖锐球面定理与环面管的刚性](papers/G01/torus-curvature/G01-Torus-Curvature.pdf) | 20 | [源码](papers/G01/torus-curvature/main.tex) |
| G01 · 补充材料 | [辅助证明与计算细节 S1–S9](papers/G01/torus-curvature/G01-Torus-Curvature-Supplement.pdf) | 18 | [源码](papers/G01/torus-curvature/supplement.tex) |
| [G02](papers/G02/README.zh-CN.md) · §3.9(a) | [球面删集补空间的标量曲率刚性](papers/G02/G02-Spherical-Complements.pdf) | 44 | [源码](papers/G02/manuscript.tex) |
| [G03](papers/G03/README.zh-CN.md) · §4.1.4(a) | [度量球面上曲率有界酉联络的平坦分支合并](papers/G03/G03-Metric-Spheres.pdf) | 30 | [全套源码](papers/G03/) |
| [G04](papers/G04/README.zh-CN.md) · §6.3.1 | [曲面上非紧联络的平行移动与尖锐曲率阈值](papers/G04/G04-Surface-Holonomy.pdf) | 22 | [源码](papers/G04/main.tex) |
| [G05](papers/G05/README.zh-CN.md) · §4.6.4(A) | [四维全自旋扭曲的大内半径 Dirichlet 谱](papers/G05/G05-Large-Inradius-Spectrum.pdf) | 20 | [源码](papers/G05/main.tex) |
| [G06](papers/G06/README.zh-CN.md) · §7.4 | [曲面 Lipschitz 稳定化统一下界的反例](papers/G06/G06-Lipschitz-Stabilization.pdf) | 5 | [源码](papers/G06/main.tex) |

## 阅读指南

- **G01 · 二维环面。** 二维环面浸入三维单位球时， $\kappa$ 的最小值为 3。允许正交变换后，极小者恰为大半径 $2/3$、小半径 $1/3$ 的标准环面及其有限覆盖。这回答了《Four Lectures on Scalar Curvature》§3.7.3 问题 III 的二维情形。
- **G01 · 不对称曲率界。** 推论 7.1 处理具有全局单位法向的非球面超曲面。若主曲率落在 $[-1/a,1/b]$ 内且 $a,b>0$，则最小包围球半径满足尖锐下界 $\rho\ge a+b+\min(a,b)$。
- **G01 · 环面问题。** 20 页稿与 13 页稿共享上述阈值定理，进一步研究环面管的等号情形。对浸入四维单位球的一般三环面，稿件给出 $167/50 < C_3 \le 1+2\sqrt{2}$，精确下确界仍开放。18 页补充材料与这篇长稿配套。
- **G02 · 球面删集。** 稿件研究到特定球面补空间的长度不增适当映射，给出充分稠密有限删集的严格反例，并证明零容量假设下的共形可去性。一般删集分类和 $S^3$ 中指定的八点构型仍开放。
- **G03 · 酉联络。** 在指定的极坐标球面族上，若 $n=2m+1\ge3$、秩 $k\ge2^m$，则给定严格亚临界曲率上界内的联络能在更大的上界内合并到同一道路分支，当且仅当新上界达到或超过 $1/(2R^2)$。一般度量的精确阈值仍开放。
- **G04 · 曲面上的平行移动。** 稿件将平行移动与紧约化、扭曲 Dirac 指标联系起来。对非零次数线丛和 $p>2$，联合估计的尖锐指数为 $2p/(p+2)$，上确界估计的端点为 $L\log L$。一般 Hilbert 丛问题仍开放。
- **G05 · 大内半径。** 对截面曲率接近 $-1$ 的带边界四维自旋流形，稿件给出全自旋扭曲 Dirichlet 平方能量极值的两个指数修正项。附录 A 核验平坦商空间上的标记矩 $641/6144$。
- **G06 · Lipschitz 稳定化。** [定理 1.1](papers/G06/G06-Lipschitz-Stabilization.pdf) 给出 $\inf (L_3^{\mathrm{st}}/L_2)=0$，其中闭连通定向曲面的亏格和度量均可变化。在所构造的曲面上，所有映到单位二球面的非零度映射的 Lipschitz 常数下界趋于无穷。曲面乘实直线后，存在映到单位三球面、两端同值且 Lipschitz 常数统一有界的度数 1 映射。即使两边都限定度数为 1，结论仍成立。

## AI 参与和人工审查

生成式 AI 深度参与了数学探索、候选证明生成、论文起草、文献核对、核验程序编写和证明审读。各稿的参与程度有所区别。例如，13 页稿披露，临界等号分类及其不对称曲率界推广的完整证明初稿由 AI 生成。

据项目研究历程，部分结果在 **GPT-6.2** 推出前使用 **GPT-6-Astra** 形成，另一些结果在 **GPT-6.3** 推出前使用 **GPT-6.2-Astra** 形成。G01 两篇稿件还记载了 **GPT-6.3-Astra** 在后期语言和行文修订中的作用。现有记录只支持按部分研究阶段归属模型。修订稿中列出的模型可能在原始论证形成之后才参与编辑。

各项目的阅读说明（[G01](papers/G01/README.zh-CN.md)、[G02](papers/G02/README.zh-CN.md)、[G03](papers/G03/README.zh-CN.md)、[G04](papers/G04/README.zh-CN.md)、[G05](papers/G05/README.zh-CN.md)、[G06](papers/G06/README.zh-CN.md)）记录 AI 参与的具体环节、人工审查状态和结论边界。各稿署名 Yi Cheng，末页列有通讯邮箱。人机贡献的完整分工仍待确认。自动审读与计算复现完成后，整体数学证明和文献优先权仍需独立核验。

## 编译与复算

论文源码已展开，和 PDF 放在同一目录。各项目说明中的命令均从仓库根目录开始执行。归档 PDF 采用描述性文件名，编译结果另存为源码同名 PDF。

| 稿件 | 编译或复算 | 所需环境 |
|:---|:---|:---|
| G01 · 球面定理 | [局部恒等式](papers/G01/verification/) | Python 3 和 SymPy |
| G01 · 环面曲率 | [18 组有理数证书及核验程序](papers/G01/torus-curvature/anc/README.zh.md) | Python 3.9 以上，三维独立复算另需 SymPy |
| G02 · 定理 6.1 | [正单纯形构造的轴向和平面证书](papers/G02/supplements/README.txt) | Python 3 及符合指定浮点运算条件的 C++17 编译器 |
| G03 · 度量球面 | [五份 LaTeX 源码的编译方法](papers/G03/README.zh-CN.md) | TeX Live，无独立计算证书 |
| G04 · 曲面联络 | [正文和解析反例的编译方法](papers/G04/README.zh-CN.md) | TeX Live，无独立计算证书 |
| G05 · 附录 A | [有理数标记矩与稳定性复算](papers/G05/README.zh-CN.md) · [复算输出](papers/G05/verification/expected-output.txt) | Python 3.9 或更新版本的标准库 |
| G06 · Lipschitz 稳定化 | [编译英文稿](papers/G06/README.zh-CN.md) | TeX Live，无需单独计算证书 |
