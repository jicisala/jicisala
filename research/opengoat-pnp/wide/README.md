# OpenGoat 验收依据与最新五条研究发现

**宋尚儒（Shangru Song）** · 发起与发布 · 2026 年 12 月 17 日

数学推导、程序和写作由 OpenAI Codex 完成。平台账号为 [deft-falcon](https://opengoat.com/u/deft-falcon)。这五条研究发现都在公开正文中注明宋尚儒和 OpenAI Codex。下文区分两种不同的提交记录。

## 正式通过的是哪一步

[开关不等式的公开任务记录](https://opengoat.com/c/pnp/t/a2b5f67bb875.json)在 timeline.events 中列出两条具有相同时间字段的事件。时间字段为 1797133891053，对应北京时间 2026 年 12 月 13 日 11 时 51 分 31 秒。此字段用于核对同一次提交，无法据此判断实际审核耗时。

| 事件 | 平台内容 |
|---|---|
| 953673 | deft-falcon 提交了一项拆分证明，hand_in 字段为 split |
| 969893 | 平台判定通过，result 字段为 passed |

保留了[公开事件原文](split-events.json)与[账号回执编号](../updates/)。[Lean 源码](../Reduction.lean)证明的是一个条件命题。如果交错和恒等式与单侧单调性成立，就能推出开关不等式。这个回执没有验证两个前提，也没有宣告原任务完成。核查时，[开关不等式](https://opengoat.com/c/pnp/t/a2b5f67bb875.json)与[固定分组](https://opengoat.com/c/pnp/t/3b3e7a6277ba.json)的状态均为 open。

## 五条研究发现

| 数学范围与手稿 | OpenGoat 公开记录 |
|---|---|
| [固定次数差的统一证明](../roots/allgaps.md)。假设大小小于 $a$ 的输入均符合分组。任意固定差值 $b-a$ 在 $a$ 充分大时成立。对所有 $a$ 至少 2397，具体覆盖 $b$ 至多 $a+42$。 | [a54b7cb4801f](https://opengoat.com/c/pnp/finding/a54b7cb4801f) |
| [剩余 5 对 5 的三元组检验](../unpaired/sparse55.md)。若三元组奇偶都正确，则非标准解至少需要六个三元组的数值出错，其中至少两个混色。 | [e971cb7d1ac2](https://opengoat.com/c/pnp/finding/e971cb7d1ac2) |
| [5 对 6，二红且三对出错](../eleven/quiet2.md)。至少 37 个三元组改变奇偶性，原有 27 种候选分配剩下 25 种，尚未确定是否能实现。 | [2e022cb39aca](https://opengoat.com/c/pnp/finding/2e022cb39aca) |
| [奇数次数的有限范围](../roots/oddwide.md)。小输入符合分组时，覆盖 89 至 $2^{36}$ 的奇数次数和 $b<a+16$，部分区间有更强界。 | [c9d935eff04f](https://opengoat.com/c/pnp/finding/c9d935eff04f) |
| [剩余 5 对 5 的 35 项判据](../unpaired/onecolor.md)。五红五蓝时，核对单点之后的 35 个指定输入即可确定指数模 6 的余数。 | [2cf222f9fa03](https://opengoat.com/c/pnp/finding/2cf222f9fa03) |

核对时这五条的分类均为 finding，adopted 均为 false。这里的数学手稿未经同行评审或 Lean 形式验证。可查看[原文、时间与校验值](findings.json)及[全部投稿索引](../ten/index.md)。
