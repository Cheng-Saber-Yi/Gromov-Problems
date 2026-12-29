# Gromov 问题研究稿

[English](README.md)

这里收录三篇研究稿和一份补充材料，围绕 Gromov《Four Lectures on Scalar Curvature》中的两个问题展开。G01 研究欧氏球内浸入子流形的曲率界，G02 研究圆球面开子集上的标量曲率刚性。

> **审查状态** · 三篇论文均为研究稿，尚未确认有独立人工审查者完整核验全部证明。下文概括各稿提出的数学结论。各项目的阅读说明列出开放问题和计算核验范围。

## 论文目录

| 问题 | 论文 PDF | 页数 | LaTeX |
|:---|:---|---:|:---|
| [G01](papers/G01/README.zh-CN.md) · §3.7.3 | [欧氏球内超曲面的尖锐球面定理与刚性](papers/G01/sphere-rigidity/G01-Sphere-Rigidity.pdf) | 13 | [源码](papers/G01/sphere-rigidity/main.tex) |
| [G01](papers/G01/README.zh-CN.md) · §3.7.3 | [欧氏球内的尖锐球面定理与环面管的刚性](papers/G01/torus-curvature/G01-Torus-Curvature.pdf) | 20 | [源码](papers/G01/torus-curvature/main.tex) |
| G01 · 补充材料 | [辅助证明与计算细节 S1–S9](papers/G01/torus-curvature/G01-Torus-Curvature-Supplement.pdf) | 18 | [源码](papers/G01/torus-curvature/supplement.tex) |
| [G02](papers/G02/README.zh-CN.md) · §3.9(a) | [球面删集补空间的标量曲率刚性](papers/G02/G02-Spherical-Complements.pdf) | 44 | [源码](papers/G02/manuscript.tex) |

## 阅读指南

- **G01 · 临界值 3 的等号分类。** 对闭连通非球面浸入超曲面，最小包围球半径与最大绝对主曲率的乘积至少为 3。13 页稿给出所有等号模型和有限覆盖，并推广到正负主曲率界不同的情形。
- **G01 · 环面问题。** 20 页稿与 13 页稿共享上述阈值定理，进一步研究环面管的等号情形。对浸入四维单位球的一般三环面，稿件给出 $167/50 < C_3 \le 1+2\sqrt{2}$，精确下确界仍开放。18 页补充材料与这篇长稿配套。
- **G02 · 球面删集。** 稿件研究到特定球面补空间的长度不增适当映射，给出充分稠密有限删集的严格反例，并证明零容量假设下的共形可去性。一般删集分类和 $S^3$ 中指定的八点构型仍开放。

## AI 参与和人工审查

生成式 AI 深度参与了数学探索、候选证明生成、论文起草、文献核对、核验程序编写和证明审读。各稿的参与程度有所区别。例如，13 页稿披露，临界等号分类及其不对称曲率界推广的完整证明初稿由 AI 生成。

据项目研究历程，部分结果在 **GPT-6.2** 推出前使用 **GPT-6-Astra** 形成，另一些结果在 **GPT-6.3** 推出前使用 **GPT-6.2-Astra** 形成。G01 两篇稿件还记载了 **GPT-6.3-Astra** 在后期语言和行文修订中的作用。现有记录只支持按部分研究阶段归属模型。修订稿中列出的模型可能在原始论证形成之后才参与编辑。

[G01 说明](papers/G01/README.zh-CN.md) 和 [G02 说明](papers/G02/README.zh-CN.md) 分别列出有记录可查的 AI 工作、人工审查状态和各项结论的适用范围。作者信息及人机贡献的完整分工仍待确认。自动审读与计算复现完成后，整体数学证明和文献优先权仍需独立核验。

## 编译与复算

论文源码已展开，和 PDF 放在同一目录。各项目说明中的命令均从仓库根目录开始执行。归档 PDF 采用描述性文件名，编译结果另存为源码同名 PDF。

| 稿件 | 复算内容 | 所需环境 |
|:---|:---|:---|
| G01 · 球面定理 | [局部恒等式](papers/G01/verification/) | Python 3 和 SymPy |
| G01 · 环面曲率 | [18 组有理数证书及核验程序](papers/G01/torus-curvature/anc/README.zh.md) | Python 3.9 以上，三维独立复算另需 SymPy |
| G02 · 定理 6.1 | [正单纯形构造的轴向和平面证书](papers/G02/supplements/README.txt) | Python 3 及符合指定浮点运算条件的 C++17 编译器 |
