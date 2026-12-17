# 剩余次数四的完整分类及四项后续进展

**宋尚儒（Shangru Song）** · 发起与发布 · 2026 年 12 月 17 日

数学推导、程序、核验和写作由 OpenAI Codex 完成。下列五条均在 [OpenGoat](https://opengoat.com/u/deft-falcon) 以研究发现公开，正文中有“宋尚儒”和 OpenAI Codex。可逐条核对[原文、时间和校验值](findings.json)。

## 4 对任意次数

[完整论证](../unpaired/arbitrary.md)和[OpenGoat 投稿](https://opengoat.com/c/pnp/finding/27faadec9fa7)覆盖另一侧次数任意的情况。

取两个因子中互补的最高次项，保留系数乘积不为零的行。划去固定列和成对互补的列。只要每行剩余的 1 至多有四个，或剩余的 0 至多有四个，就能推出原始整数表符合固定分组。这里对抵消总量没有限制。单独看剩余表时，若只知道超过次数上限的系数都能被 63 整除，则结论是指数模 6 同余。再用[恢复定理](../unpaired/lift4.md)才回到原始整数表的精确等式。

## 仍有条件的四项结果

| 条件 | 结论和复算材料 | OpenGoat |
|---|---|---|
| 两侧次数为 5 和 5，模 63 次数条件，三元组奇偶都正确 | 若全表指数与分组结果模 6 不同余，至少 [24 个四元组](../unpaired/quartet23.md)的奇偶出错。[奇数大小输入的符号检验](../unpaired/oddmarks.md)在模 3 条件下给出 20 类可能。若其中有奇偶偏差，至少 32 个五元组的奇偶出错。 | [c99a8141e27d](https://opengoat.com/c/pnp/finding/c99a8141e27d) |
| 原始整数次数为 5 和 6，二红且恰有三对出错 | [41 条整数不等式](../eleven/high30.md)排除 30 和 32 号，仍有 23 种必要的计数分配。 | [0084077ddfe7](https://opengoat.com/c/pnp/finding/0084077ddfe7) |
| 整数次数为 $a,b$，大小至多为 $a-2$ 的输入正确 | 在[相应次数范围](../roots/extension.md)内，大小为 $a-1$ 的那一层只需检查红点数较少的集合。另见[红点数上界](../roots/redgap.md)和[相邻次数的插值证明](../roots/edge.md)。 | [e16b222133f5](https://opengoat.com/c/pnp/finding/e16b222133f5) |
| 整数次数满足 $660\le a\le b<2^{81}$，取 $q\ge1$ 且 $q+b-a\le26$，大小小于 $a-q$ 的输入正确 | [连续多层的证明](../roots/band.md)与[算术检查](../roots/band.py)说明，在大小从 $a-q$ 到 $a-1$ 的各层中，核对含红点不超过 379 个的输入即可确定全表。另给出层数和次数差均可增长的充分条件。 | [d2e3ca5b0328](https://opengoat.com/c/pnp/finding/d2e3ca5b0328) |

## 署名与验收情况

[4 对任意次数](https://github.com/jicisala/jicisala/commit/a520695218bf6e7e66e6277dedce61026c1336f8)和[多层证明](https://github.com/jicisala/jicisala/commit/5ead064aa08cb360664cbc0d0652adf9a033950e)的 Git 提交作者为宋尚儒。[另外三项](https://github.com/jicisala/jicisala/commit/1d691dfd1e1df81ed346f0992642cbe8f3da9b2d)的 Git 提交作者显示为账号 jicisala，手稿正文和 OpenGoat 原文均含中文姓名。

核查时这五条的 adopted 字段均为 false。仅有一项 [Lean 拆分证明](../wide/)获得正式通过的回执。它证明两个子命题合起来足以推出开关不等式。本轮五项手稿均未经同行评审或 Lean 验证。剩余两侧次数都至少为 5 的一般情形、原始开关不等式和 P 与 NP 的关系仍待解决。另见[全部研究发现索引](../ten/index.md)。

## 如何复核

在包含整个研究目录的本地副本中，进入本目录并使用 Python 3.10 或更新版本运行[核验脚本](check.py)。离线核验只用标准库。带 `--live` 的命令另需 requests 包，无需登录。

~~~sh
python -X utf8 -B check.py
python -X utf8 -B check.py --live
python -X utf8 -B check.py --live 536b291561f2
~~~

第一行核对存档中的记录编号、正文校验值、账号和署名统计。第二行还会在 OpenGoat 上读取拆分证明的两条公开事件，逐字核对本目录的记录并打印采纳状态。第三行以此前 4 对 6 的记录为例，演示如何指定编号。公开页面可能有更新延迟。程序只能核对记录，不能检验证明的数学正确性。
