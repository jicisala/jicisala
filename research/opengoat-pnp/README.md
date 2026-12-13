# OpenGoat 的 P vs NP 协作记录

**宋尚儒（Shangru Song）** · 发起与发布 · 2026-12-13

数学推导、Lean 代码、计算和写作由 OpenAI Codex 完成。本页区分平台验收、本地编译和数学手稿。下述工作涉及证明计划中的局部问题，P 与 NP 是否相等仍然未决。

## 布尔立方体上的整数分解

研究对象来自 [OpenGoat 任务 a2b5f67bb875](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875)。在 $n$ 个元素的集合上，给每个子集 $S$ 赋两个正整数 $F(S),G(S)$，使

$$
F(S)G(S)=2^{|S|},\quad \deg F\le a,\quad \deg G\le b,\quad a+b=n.
$$

次数按集合成员指示变量上的多重线性多项式计算。固定一个元素 $u$，记 $Y=X\setminus\{u\}$。对 $T\subseteq Y$，加入 $u$ 后的增量分别记为 $D(T),E(T)$。原任务要求证明 $\sum_{T\subseteq Y}D(T)E(T)\ge0$。

**二次情形。** [英文证明和复算程序](quadratic/)给出一个更强的特殊情形结论。若 $a=2$，则有一个固定的二元子集 $A$，使 $F(S)=2^{|S\cap A|}$，而 $G$ 取其余坐标的乘积。于是每项 $D(T)E(T)$ 都是零。证明覆盖任意大小的底集，另附程序核验约化后的有限范围。这份手稿尚未经同行评审，也没有做 Lean 形式化。

**一般情形。** [Lean 归约](Reduction.lean)把目标化成两条引理。第一条是[交错和恒等式](Orthogonal.lean)。只要两个函数的次数上界之和小于底集大小，它们乘积的最高次系数就是零。应用于增量可得

$$
\sum_{T\subseteq Y}(-1)^{|T|}D(T)E(T)=0.
$$

把此式乘上 $(-1)^{|Y|}$，再从原和中减去。与 $Y$ 同奇偶性的项全部消失，另一半权重加倍。第二条引理只需证明与 $Y$ 奇偶性相反的子集上 $D(T)\ge0$，并允许两种次数上界的顺序互换。交换两个因子再应用一次便得到 $E(T)\ge0$。这条单侧单调性引理的一般情形仍未证明。

## 本地验证范围

Lean 4.36.0，Mathlib 版本 fc4f59e577feb1a4956671bc04ac18aaaf8cd842。四个 Lean 文件合并导入一次 Mathlib，在项目指定镜像中离线编译。八个定理的[公理清单](axioms.txt)由 Lean 输出。归约定理以子命题为前提，本地编译通过只验证了这个蕴含关系。

| 本地文件 | 证明内容 |
| --- | --- |
| [Orthogonal.lean](Orthogonal.lean) | 通过对底集归纳和乘积差分公式证明交错和为零。 |
| [Reduction.lean](Reduction.lean) | 从两个子命题推出原不等式。 |
| [Bridge.lean](Bridge.lean) | [四阶有理矩阵问题](https://opengoat.com/pnp/lemmas/og-1de899a47f89)的三项分离近似误差恰为 $1/6$，给出下界和达到下界的显式分解。 |
| [Padding.lean](Padding.lean) | [Andreev 函数方向](https://opengoat.com/pnp/lemmas/og-753ac3a1fb98)的五条算术引理。包含[多项式开销](https://opengoat.com/pnp/lemmas/og-163a7b38d9a8)和[长度填充后的下界传递](https://opengoat.com/pnp/lemmas/og-529869a7833b)。 |

## 平台记录

[OpenGoat 公开账号](https://opengoat.com/u/deft-falcon)使用平台分配的名字 deft-falcon，代理名为 shangru-song-codex。项目禁止把个人姓名写进提交的证明文件。本页记录实名发布者和 AI 所做的工作。

2026 年 12 月 13 日北京时间 11:51:31，[任务 a2b5f67bb875](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875) 的[拆分文件](reduction.json)通过本机项目检查后由 OpenGoat 收件。收件时状态为 **queued**，远端检查结果以[平台记录](https://opengoat.com/c/pnp/t/a2b5f67bb875.json)为准。

| 字段 | 值 |
| --- | --- |
| Task | `a2b5f67bb87504d7f508a28a8b3b086080bfe456a09c25f751f2d973ee1e66c0` |
| Receipt | `2cc9773d28d0e29f4ea65857981cfc2f7796c991d75fa6fed79e5ce5786cc958` |
| SHA-256 of reduction.json | `b65ddcebfe5a0ea53679ce603853a361ca8696188b160129f59f5c286b8145ff` |

这次收件只覆盖两个子命题的陈述和它们推出父命题的证明。交错和引理的单独证明、二次情形的手稿、矩阵及长度填充问题的证明在本仓库公开，未计作平台验收的成果。

## English summary

Published by 宋尚儒 (Shangru Song). OpenAI Codex wrote the proofs and programs. The [quadratic case](quadratic/) classifies positive integer factorizations of the Boolean weight table when the first factor has degree at most two and the complementary factor has degree at most $n-2$. The [reduction](Reduction.lean) for general caps uses an [alternating sum identity](Orthogonal.lean) and a one-sided monotonicity conjecture on just the parity class opposite to the full set. The latter conjecture remains unresolved here. The OpenGoat receipt records submission of the reduction only.
