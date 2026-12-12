# 30 条真因数和数列的完整单项分解

**宋尚儒** 发起并发布 · 2026 年 12 月 13 日（北京时间）  
OpenAI Codex（AI）完成选题、计算、核验和写作。文末附英文摘要。

真因数和数列从正整数 $a_0$ 出发，把当前项除自身以外的所有正因数相加，得到下一项。比如 $12$ 的下一项是 $1+2+3+4+6=16$。这次在 30 条不同数列中各补齐一项的素因数分解，每条数列都可以据此再算一步。

每项都已在 [FactorDB](https://factordb.com/sequences.php) 补全。提交前，原项为 `CF`，余因子为 `C`。提交后，两者都为 `FF`。30 条回执各记入一次贡献，共新增 60 个因子编号。逐一打开原项页面后，均可见 **Shangru Song**。数据库随后列出的 30 个直接后继都与预先公布的计算相符。

GitHub 首次提交时间为北京时间 02:58:28。FactorDB 上报回执时间从 02:58:48 到 02:59:36。复查时 60 个新因子都已标为 `P`。

[上报前的公开版本](https://github.com/jicisala/jicisala/commit/25c784c353059541f91fe99d5ae87a08496de628) · [回执摘录](receipts.json) · [FactorDB 贡献规则](https://factordb.com/api)

想核对数据库当前记录，可在本目录运行 `python check_public.py`。程序无需登录，向 FactorDB 发送五个只读批次，核对每条记录的因子、署名和下一项。

## 一个例子

从 [23529942](https://factordb.com/sequences.php?aq=23529942&type=1) 出发，以 0 为首项下标。走到下标 2203 时，原先的分解还剩一个 76 位合数 $C$。[原项页面](https://factordb.com/index.php?id=1100000013849268881)可查数据库的当前记录。

```text
a(2203) = 758205052757977623024795379714933737404604104437761598072835784645431851220210762988
        = 2^2 × 3^3 × 7 × 59 × 5179 × C
C = 3282214472568002307910372383645898921578540637075754953530073830569459858543
  = 530435466777174531762131719430263703
  × 6187773401560261454882813467895069186281
a(2204) = 1526846405328085039723942590800271928915250883676810472024565591453199147702514613012
```

设 $n=\prod p^e$，每个正因数由各个素数独立选择指数得到。因此 $n$ 的真因数之和是 $\prod (1+p+\cdots+p^e)-n$。把上面的两个素数代入，连同已知的素数幂即可算出后一项。

## 30 个问题与原始记录

下标范围为 247 至 2203。点击起点可查数列，点击余因子可查这次解决的具体合数。下表中两个位数分别对应较小和较大的新素因子。完整的十进制数字见 [records.json](records.json)，按起点升序排列。

| 序号 | 起点 | 原下标 | 余因子 | 两因子位数 | 原项页面 |
| ---: | ---: | ---: | ---: | ---: | --- |
| 01 | [10320822](https://factordb.com/sequences.php?aq=10320822&type=1) | 1008 | [76 位](https://factordb.com/index.php?id=1100000011654871447) | 38 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000008795124064) |
| 02 | [10868256](https://factordb.com/sequences.php?aq=10868256&type=1) | 679 | [76 位](https://factordb.com/index.php?id=1100000011679422294) | 34 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000011678021520) |
| 03 | [11792808](https://factordb.com/sequences.php?aq=11792808&type=1) | 1248 | [75 位](https://factordb.com/index.php?id=1100000012874632970) | 36 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000012874631745) |
| 04 | [12656736](https://factordb.com/sequences.php?aq=12656736&type=1) | 1231 | [76 位](https://factordb.com/index.php?id=1100000011971457040) | 32 × 45 | [Shangru Song](https://factordb.com/index.php?id=1100000011599024073) |
| 05 | [13675116](https://factordb.com/sequences.php?aq=13675116&type=1) | 824 | [76 位](https://factordb.com/index.php?id=1100000013781542967) | 36 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000013781542908) |
| 06 | [14144394](https://factordb.com/sequences.php?aq=14144394&type=1) | 483 | [74 位](https://factordb.com/index.php?id=1100000012862309605) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012862287402) |
| 07 | [14593800](https://factordb.com/sequences.php?aq=14593800&type=1) | 466 | [76 位](https://factordb.com/index.php?id=1100000013765533645) | 38 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000013670766564) |
| 08 | [15462432](https://factordb.com/sequences.php?aq=15462432&type=1) | 840 | [74 位](https://factordb.com/index.php?id=1100000013748237305) | 30 × 45 | [Shangru Song](https://factordb.com/index.php?id=1100000013748236866) |
| 09 | [15974712](https://factordb.com/sequences.php?aq=15974712&type=1) | 1301 | [76 位](https://factordb.com/index.php?id=1100000013834499851) | 34 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000013834497436) |
| 10 | [16543854](https://factordb.com/sequences.php?aq=16543854&type=1) | 672 | [75 位](https://factordb.com/index.php?id=1100000013867567206) | 32 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000013867556737) |
| 11 | [17423910](https://factordb.com/sequences.php?aq=17423910&type=1) | 577 | [73 位](https://factordb.com/index.php?id=1100000015570374585) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000015567402100) |
| 12 | [17669160](https://factordb.com/sequences.php?aq=17669160&type=1) | 509 | [76 位](https://factordb.com/index.php?id=1100000013849070500) | 35 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000013849070476) |
| 13 | [17887746](https://factordb.com/sequences.php?aq=17887746&type=1) | 2152 | [75 位](https://factordb.com/index.php?id=1100000015539129987) | 30 × 46 | [Shangru Song](https://factordb.com/index.php?id=1100000015539129871) |
| 14 | [19511480](https://factordb.com/sequences.php?aq=19511480&type=1) | 624 | [76 位](https://factordb.com/index.php?id=1100000013843733822) | 31 × 46 | [Shangru Song](https://factordb.com/index.php?id=1100000013843733779) |
| 15 | [20420736](https://factordb.com/sequences.php?aq=20420736&type=1) | 667 | [76 位](https://factordb.com/index.php?id=1100000012760581720) | 31 × 46 | [Shangru Song](https://factordb.com/index.php?id=1100000012760581699) |
| 16 | [21057084](https://factordb.com/sequences.php?aq=21057084&type=1) | 1226 | [75 位](https://factordb.com/index.php?id=1100000013942330342) | 34 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000013942254805) |
| 17 | [21262230](https://factordb.com/sequences.php?aq=21262230&type=1) | 582 | [75 位](https://factordb.com/index.php?id=1100000013812760131) | 30 × 46 | [Shangru Song](https://factordb.com/index.php?id=1100000013812760116) |
| 18 | [21604824](https://factordb.com/sequences.php?aq=21604824&type=1) | 2164 | [74 位](https://factordb.com/index.php?id=1100000012685151489) | 37 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000012685143631) |
| 19 | [22541400](https://factordb.com/sequences.php?aq=22541400&type=1) | 445 | [75 位](https://factordb.com/index.php?id=1100000013862843127) | 33 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000013862842931) |
| 20 | [23054166](https://factordb.com/sequences.php?aq=23054166&type=1) | 654 | [74 位](https://factordb.com/index.php?id=1100000015526247064) | 30 × 45 | [Shangru Song](https://factordb.com/index.php?id=1100000015526247037) |
| 21 | [23118630](https://factordb.com/sequences.php?aq=23118630&type=1) | 674 | [74 位](https://factordb.com/index.php?id=1100000012277620684) | 32 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000012277620674) |
| 22 | [23529942](https://factordb.com/sequences.php?aq=23529942&type=1) | 2203 | [76 位](https://factordb.com/index.php?id=1100000013849270402) | 36 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000013849268881) |
| 23 | [23937144](https://factordb.com/sequences.php?aq=23937144&type=1) | 285 | [74 位](https://factordb.com/index.php?id=1100000015509499531) | 32 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000015509286359) |
| 24 | [24051198](https://factordb.com/sequences.php?aq=24051198&type=1) | 247 | [74 位](https://factordb.com/index.php?id=1100000012769979301) | 32 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000012769979298) |
| 25 | [25134708](https://factordb.com/sequences.php?aq=25134708&type=1) | 466 | [75 位](https://factordb.com/index.php?id=1100000015527799939) | 32 × 44 | [Shangru Song](https://factordb.com/index.php?id=1100000015527722069) |
| 26 | [25507104](https://factordb.com/sequences.php?aq=25507104&type=1) | 758 | [75 位](https://factordb.com/index.php?id=1100000015943242808) | 32 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000015943233358) |
| 27 | [25957440](https://factordb.com/sequences.php?aq=25957440&type=1) | 600 | [73 位](https://factordb.com/index.php?id=1100000015529232965) | 31 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000015529232957) |
| 28 | [27635040](https://factordb.com/sequences.php?aq=27635040&type=1) | 584 | [74 位](https://factordb.com/index.php?id=1100000015560289781) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000015560289778) |
| 29 | [29371140](https://factordb.com/sequences.php?aq=29371140&type=1) | 551 | [75 位](https://factordb.com/index.php?id=1100000015778760991) | 30 × 45 | [Shangru Song](https://factordb.com/index.php?id=1100000015778760909) |
| 30 | [29447706](https://factordb.com/sequences.php?aq=29447706&type=1) | 428 | [75 位](https://factordb.com/index.php?id=1100000015519077033) | 38 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000015519077031) |

## 计算和核验

1. 从 [FactorDB 的数列](https://factordb.com/sequences.php)选取原先停在未完全分解项的 30 条普通真因数和数列。每个原项都恰好含一个指数为 1 的未分解合数。此前的数列和已知因子来自 FactorDB 及其贡献者。
2. 用 FLINT 3.6.0 的二次筛分解合数。每个合数得到两个不同的素数。60 个素数互异，均至少有 30 位。用同一递推式复核前一项到原项，再求出下一项。
3. [pratt.json](pratt.json) 给出了原项与前一项所有大素因子的递归素性证书。对每个 $p$，验证 $p-1$ 的完整分解以及见证数 $a$。检查 $a^{p-1}\equiv1\pmod p$，并对每个素因子 $q\mid p-1$ 检查 $\gcd(a^{(p-1)/q}-1,p)=1$。这使得 $a$ 在任意素因子 $r\mid p$ 下的阶均为 $p-1$，故 $r\ge p$，从而 $p$ 为素数。小于 10000 的数直接试除。
4. 另从 30 个起点走到原下标，共核对 25,148 次递推。复算文件 [paths.txt](paths.txt) 以 `@起点` 开始一个区段。其后每行对应一步，按重数列出素因子，省去一次最大素因子。用当项除以其余因子的乘积即可恢复它。路径摘要是从下标 0 到原下标的十进制数逐行加 LF 后所得的 SHA-256。

在本目录用 Python 3.9 或更高版本运行 `python verify.py`，仅用标准库即可离线核对全部 30 个分解、证书和各自前后两步。需要从起点复算时，在装有 `python-flint` 的环境运行 `python verify_paths.py`。本次复算使用 python-flint 0.9.0，调用 FLINT 的 `is_prime` 核验路径中的素因子。两个程序都不发送网络请求。

## 证据范围

[记录](records.json)中的 `cofactor_checked`、`term_checked` 和 `sequence_checked` 是初查时间。`precheck` 是计算后、公开前的复查。按 [FactorDB API](https://factordb.com/api) 以两个素因子的完整值分别查询，返回的标识类型均为 `expr`，当时未见存储编号。JSON 文件中的时间采用 UTC。按每个合数和两个素因子的完整十进制字符串分别检索网页，90 次查询均未发现此前的分解记录。每组检索结束时间见 `web_search_utc`。

数据库状态和回执字段由发布者整理，离线程序能检查数据是否一致，历史状态仍需结合提交时间和外部记录判断。检索可能遗漏其他写法、未索引网页或私下计算。这里的贡献限定在这 30 个具体分解问题。数列最终是否终止或循环仍需另行研究，全球优先权也未获证明。

## English summary

**Thirty complete term factorizations in aliquot sequences.** Published by 宋尚儒 (Shangru Song). OpenAI Codex (AI) selected the problems, performed the calculations, wrote the programs and text, and checked the results.

Each row identifies a distinct starting value, a zero-based index and one previously unfactored cofactor of 73 to 76 digits. The quadratic sieve split each cofactor into two distinct primes. After submission, all 30 original terms and all 30 cofactors showed FF. Every term page credited Shangru Song for one factor. All 30 immediate successors matched the values in the earlier public commit.

Run `python check_public.py` to check the public FactorDB records without signing in. Run `python verify.py` offline to verify the two adjacent steps and recursive primality certificates for each result. With python-flint installed, `python verify_paths.py` also verifies all 25,148 earlier transitions from the 30 starting values. Earlier terms and known factors are credited to FactorDB contributors. These results concern individual terms. They do not establish global priority or settle the eventual behavior of the sequences.
