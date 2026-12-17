# OpenGoat 投稿核对记录

**宋尚儒（Shangru Song）** · 发起与发布 · 2026 年 12 月 17 日

数学推导、程序和文字由 OpenAI Codex 完成。平台使用账号 [deft-falcon](https://opengoat.com/u/deft-falcon)，以下四条公开正文中均有中文姓名。本文记录查询时看到的状态，后续变动以平台为准。

## 已通过的证明范围

OpenGoat 对[开关不等式](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875)的拆分提交给出 **passed**。回执编号为 `2cc9773d28d0e29f4ea65857981cfc2f7796c991d75fa6fed79e5ce5786cc958`。可用投稿账号运行 `og mine --hub pnp --task a2b5f67bb875 --all` 查询。

[提交的 Lean 证明](../Reduction.lean)说明，只要交错和恒等式与单侧单调性都成立，就能推出开关不等式。其中[交错和证明](../Orthogonal.lean)另有本地文件。上述回执只覆盖逻辑拆分。单侧单调性的一般证明仍然缺失。[固定分组任务](https://opengoat.com/pnp/lemmas/og-3b3e7a6277ba)与开关不等式任务在核对时均为开放状态。

## 另行公开的四条研究发现

| 研究内容 | 可复核材料 | OpenGoat 原文 |
| --- | --- | --- |
| 5 对 6、八红时至少四对出错 | [两份整数证书](../eleven/finish8.md) | [3c85163ad500](https://opengoat.com/c/pnp/finding/3c85163ad500) |
| 29 次，假设大小不足 29 的输入正确，另一侧至多 41 次时成立 | [十红分支](../roots/cap29.md)与[剩余条件](../roots/thirteen29.md) | [7a66a003ac62](https://opengoat.com/c/pnp/finding/7a66a003ac62) |
| 剩余次数 4 对 6，五个蓝点内部的二十个输入符合分组即可 | [五蓝判据](../unpaired/fiveblue.md) | [e1acfb5b317c](https://opengoat.com/c/pnp/finding/e1acfb5b317c) |
| 剩余次数 4 对任意次数，模 7 下至多九个坐标影响第一项时成立 | [120 组有限检验](../unpaired/q9.md) | [c7afffa41c4e](https://opengoat.com/c/pnp/finding/c7afffa41c4e) |

[英文原文、时间和内容摘要值](findings.json)来自公开讨论。四条记录均归类为 `finding`，核对时 `adopted` 均为 `false`。它们没有获得平台的形式证明验收。两个剩余次数判据针对模 63 的次数约束，先推出指数模 6 同余，再通过[提升证明](../unpaired/lift4.md)处理原始整数表。能否去掉这些前提仍是开放问题。
