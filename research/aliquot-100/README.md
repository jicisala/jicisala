# 为 100 条真因数和数列各补齐一项分解

**宋尚儒** 发起并发布 · 2026 年 12 月 13 日（北京时间）  
OpenAI Codex（AI）完成选题、计算、程序、核验与写作。文末附英文摘要。

[完整算式](splits.md) · [原始数值及查询记录](records.json) · [素性证书](pratt.json) · [上一批 30 项](../aliquot-30/README.md)

**100 项均已由 FactorDB 记功。** 未登录时逐一查看 100 个原项页面，均能看到 **Shangru Song**。上报前，原项均为部分分解的 `CF`，余因子均为无已知分解的 `C`。上报后，原项与余因子均为完整分解的 `FF`，共新增 200 个因子编号。数据库将全部 200 个因子标为素数（`P`）。

[前 98 项的首次提交](https://github.com/jicisala/jicisala/commit/49b58c73f99b16a4713bb7165535a948e3f78f5f)记录于北京时间 03:16:28。[两项补充结果](https://github.com/jicisala/jicisala/commit/188710b4707625eb1aaf4371ad341e3bf925d323)也在各自上报前公开。FactorDB 的[上报回执](receipts.json)时间从 03:16:53 到 03:21:32。数据库列出的 100 个下一项都与各自上报前的预测一致。

**清单修订**　[初版](https://github.com/jicisala/jicisala/tree/49b58c73f99b16a4713bb7165535a948e3f78f5f/research/aliquot-100)末两项涉及[起点 30452268](https://factordb.com/index.php?id=1100000015989655991)和[起点 30465204](https://factordb.com/index.php?id=1100000015989649908)。初版公开后、向数据库上报这两项前，原库已将两项记给 James Heinrich。两项均从计数中剔除。现表第 99、100 项改用起点 12582570 和 14407980，前 98 项保持原编号。

## 要解的问题

从正整数 $a_0$ 出发，每次把当前项除自身以外的所有正因数相加，所得的数就是下一项。例如 $a_0=12$ 时，$a_1=1+2+3+4+6=16$。如果当前项的素因数分解缺了一块，往往就无法按这个办法继续计算。

本次从 [FactorDB 跟踪的真因数和数列](https://factordb.com/sequences.php) 中选取 100 个不同起点，逐一补齐原先最后一项的分解。每条只计一个问题。原数列、上游各项的分解和原项的已知因子来自 FactorDB 及其贡献者。本次求出的 200 个素因子互不相同，每个至少有 30 位。按余因子的十进制长度统计，71 位的有 1 个、72 位的有 4 个、73 位的有 90 个、74 位的有 5 个。

## 走得最远的一例

[起点 25103960](https://factordb.com/sequences.php?aq=25103960&type=1) 的数列从下标 0 开始。走过 2,694 步，来到[原项](https://factordb.com/index.php?id=1100000012343774478)。已知部分之外还剩一个 72 位的[合数](https://factordb.com/index.php?id=1100000012838681820)。

~~~text
a(2693) = 5956654806104339027825403682316697202699768224589264135084048617547429630537670170132884090428197322459972340
a(2694) = 14838914607819763235614531969129386943987266489746172302634804781954226407715024196680656233825159458998910220
        = 2^2 × 3 × 5 × 7 × 11 × 113 × 13421 × 752351 × 5480741267042628964661 × C
C = 513614217613139327226705854959810907693514632005103277533883776335720927
  = 119296341089445978038011994489
  × 4305364380186998354214908210720921762181143
a(2695) = 37424769240620301372886766147548698746467374868641545667411203495274700572725175463002531220601243749362500340
~~~

若 $n=\prod p^e$ 是完整素因数分解，则 $n$ 的每个正因数都对应一组独立选择的指数。真因数和因此等于 $\prod (1+p+\cdots+p^e)-n$。将上式中的 $C$ 替换为求出的两个素数，连同已知因子就能算出下标 2695 的值。

## 如何核对

1. 在本目录运行 `python verify.py`。仅需 Python 3.9 或更高版本的标准库。程序核对 100 个分解、200 个新素因子、前一项到原项及原项到下一项的共 200 步递推。
2. 安装 `python-flint` 后运行 `python verify_paths.py`。程序从每条数列的起点离线复算到原下标，共 93,660 步。复算时用 FLINT 的 `is_prime` 核验沿途素因子。
3. 用 `python check_public.py` 在线复查。程序向 [FactorDB](https://factordb.com/api) 发送 17 批只读请求，无需登录，逐项核对因子、署名和下一项。

本次用 FLINT 3.6.0 的二次筛分解余因子，使用 python-flint 0.9.0。另一个核验程序枚举前一项和原项的全部真因数，直接求和，结果与公式一致。

[证书文件](pratt.json)包含 3,702 个递归证明节点，覆盖 100 个原项和各自前一项中所有大于等于 10000 的素因子。小于 10000 的数用试除法。对每个较大的 $p$，核对 $p-1$ 的完整素因数分解及见证数 $a$，验证 $a^{p-1}\equiv1\pmod p$。对每个素因子 $q\mid p-1$，验证 $\gcd(a^{(p-1)/q}-1,p)=1$。于是对任意素因子 $r\mid p$，$a$ 模 $r$ 的阶都是 $p-1$。由 $p-1\mid r-1$ 得 $r\ge p$，所以 $p$ 为素数。

[复算文件](paths.txt)用 `@起点` 区分各条路径。之后每行按重数列出当前项的素因子，省去一次最大素因子，复算时用除法恢复。SHA-256 摘要按下标从 0 到原下标计算，每个十进制整数后附一个 LF 换行。

## 100 项记录

起点链接到数列，余因子和原项链接到 FactorDB 的对应记录。最后一列可查完整十进制算式。前 98 项按起点升序排列，末尾列出两项补充结果。

### 001 – 025

| 编号 | 起点 | 下标 | 余因子 | 两个因子的位数 | 原项页面 | 计算 |
| ---: | ---: | ---: | ---: | ---: | --- | --- |
| 001 | [10295820](https://factordb.com/sequences.php?aq=10295820&type=1) | 860 | [73 位](https://factordb.com/index.php?id=1100000011907491490) | 36 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000011905717038) | [算式][s1] |
| 002 | [10362630](https://factordb.com/sequences.php?aq=10362630&type=1) | 1364 | [73 位](https://factordb.com/index.php?id=1100000011572820056) | 35 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000011455476778) | [算式][s2] |
| 003 | [10392690](https://factordb.com/sequences.php?aq=10392690&type=1) | 1017 | [73 位](https://factordb.com/index.php?id=1100000011592053970) | 33 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000011215194098) | [算式][s3] |
| 004 | [10496574](https://factordb.com/sequences.php?aq=10496574&type=1) | 2140 | [73 位](https://factordb.com/index.php?id=1100000013670628119) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000012836887034) | [算式][s4] |
| 005 | [10558548](https://factordb.com/sequences.php?aq=10558548&type=1) | 912 | [73 位](https://factordb.com/index.php?id=1100000013764689673) | 31 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000013733999353) | [算式][s5] |
| 006 | [10737678](https://factordb.com/sequences.php?aq=10737678&type=1) | 1166 | [73 位](https://factordb.com/index.php?id=1100000013821884039) | 36 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000013821640310) | [算式][s6] |
| 007 | [10913286](https://factordb.com/sequences.php?aq=10913286&type=1) | 564 | [73 位](https://factordb.com/index.php?id=1100000011578682897) | 33 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000011577798702) | [算式][s7] |
| 008 | [10938072](https://factordb.com/sequences.php?aq=10938072&type=1) | 880 | [73 位](https://factordb.com/index.php?id=1100000012552745308) | 33 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000011935032669) | [算式][s8] |
| 009 | [10967382](https://factordb.com/sequences.php?aq=10967382&type=1) | 771 | [73 位](https://factordb.com/index.php?id=1100000012820853348) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012818200458) | [算式][s9] |
| 010 | [11020128](https://factordb.com/sequences.php?aq=11020128&type=1) | 1045 | [73 位](https://factordb.com/index.php?id=1100000012867830277) | 35 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000012848263400) | [算式][s10] |
| 011 | [11032938](https://factordb.com/sequences.php?aq=11032938&type=1) | 1407 | [73 位](https://factordb.com/index.php?id=1100000012546151967) | 32 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000012546135276) | [算式][s11] |
| 012 | [11054814](https://factordb.com/sequences.php?aq=11054814&type=1) | 2530 | [73 位](https://factordb.com/index.php?id=1100000011821624841) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000011819294545) | [算式][s12] |
| 013 | [11091780](https://factordb.com/sequences.php?aq=11091780&type=1) | 654 | [73 位](https://factordb.com/index.php?id=1100000011575756666) | 33 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000011572773564) | [算式][s13] |
| 014 | [11137608](https://factordb.com/sequences.php?aq=11137608&type=1) | 364 | [73 位](https://factordb.com/index.php?id=1100000011906933404) | 32 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000011685806245) | [算式][s14] |
| 015 | [11185632](https://factordb.com/sequences.php?aq=11185632&type=1) | 2032 | [73 位](https://factordb.com/index.php?id=1100000011572611350) | 34 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000011566931284) | [算式][s15] |
| 016 | [11309940](https://factordb.com/sequences.php?aq=11309940&type=1) | 534 | [73 位](https://factordb.com/index.php?id=1100000011906497971) | 34 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000011874744582) | [算式][s16] |
| 017 | [11340840](https://factordb.com/sequences.php?aq=11340840&type=1) | 578 | [73 位](https://factordb.com/index.php?id=1100000013801254206) | 33 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000013801250796) | [算式][s17] |
| 018 | [11405028](https://factordb.com/sequences.php?aq=11405028&type=1) | 1652 | [73 位](https://factordb.com/index.php?id=1100000012660584697) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012542958094) | [算式][s18] |
| 019 | [11613768](https://factordb.com/sequences.php?aq=11613768&type=1) | 1109 | [73 位](https://factordb.com/index.php?id=1100000011780285702) | 31 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000011780272528) | [算式][s19] |
| 020 | [11760294](https://factordb.com/sequences.php?aq=11760294&type=1) | 1736 | [73 位](https://factordb.com/index.php?id=1100000012534988488) | 30 × 44 | [Shangru Song](https://factordb.com/index.php?id=1100000012534916842) | [算式][s20] |
| 021 | [11884968](https://factordb.com/sequences.php?aq=11884968&type=1) | 623 | [73 位](https://factordb.com/index.php?id=1100000013615371680) | 33 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000013559573553) | [算式][s21] |
| 022 | [12147768](https://factordb.com/sequences.php?aq=12147768&type=1) | 843 | [73 位](https://factordb.com/index.php?id=1100000011701997405) | 35 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000011701365436) | [算式][s22] |
| 023 | [12175600](https://factordb.com/sequences.php?aq=12175600&type=1) | 1994 | [73 位](https://factordb.com/index.php?id=1100000011591447695) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000011591394662) | [算式][s23] |
| 024 | [12208680](https://factordb.com/sequences.php?aq=12208680&type=1) | 460 | [73 位](https://factordb.com/index.php?id=1100000011623261000) | 31 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000011612352167) | [算式][s24] |
| 025 | [12214152](https://factordb.com/sequences.php?aq=12214152&type=1) | 446 | [73 位](https://factordb.com/index.php?id=1100000011656815267) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000011656803591) | [算式][s25] |

### 026 – 050

| 编号 | 起点 | 下标 | 余因子 | 两个因子的位数 | 原项页面 | 计算 |
| ---: | ---: | ---: | ---: | ---: | --- | --- |
| 026 | [12238290](https://factordb.com/sequences.php?aq=12238290&type=1) | 410 | [73 位](https://factordb.com/index.php?id=1100000011648367514) | 36 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000011647682071) | [算式][s26] |
| 027 | [12306144](https://factordb.com/sequences.php?aq=12306144&type=1) | 401 | [73 位](https://factordb.com/index.php?id=1100000013800222342) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000013800213105) | [算式][s27] |
| 028 | [12424596](https://factordb.com/sequences.php?aq=12424596&type=1) | 2062 | [73 位](https://factordb.com/index.php?id=1100000013293431921) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000013290345537) | [算式][s28] |
| 029 | [12428526](https://factordb.com/sequences.php?aq=12428526&type=1) | 970 | [73 位](https://factordb.com/index.php?id=1100000011953385309) | 34 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000011953385109) | [算式][s29] |
| 030 | [12458280](https://factordb.com/sequences.php?aq=12458280&type=1) | 556 | [73 位](https://factordb.com/index.php?id=1100000011565080530) | 35 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000011565075121) | [算式][s30] |
| 031 | [12517350](https://factordb.com/sequences.php?aq=12517350&type=1) | 942 | [73 位](https://factordb.com/index.php?id=1100000013744369035) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000013674635268) | [算式][s31] |
| 032 | [12531018](https://factordb.com/sequences.php?aq=12531018&type=1) | 807 | [73 位](https://factordb.com/index.php?id=1100000012894624369) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012894620748) | [算式][s32] |
| 033 | [12600960](https://factordb.com/sequences.php?aq=12600960&type=1) | 1029 | [73 位](https://factordb.com/index.php?id=1100000011686173603) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000008838184827) | [算式][s33] |
| 034 | [12703140](https://factordb.com/sequences.php?aq=12703140&type=1) | 625 | [73 位](https://factordb.com/index.php?id=1100000013351174550) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000013323263586) | [算式][s34] |
| 035 | [12779940](https://factordb.com/sequences.php?aq=12779940&type=1) | 1002 | [73 位](https://factordb.com/index.php?id=1100000011651828268) | 33 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000011647868417) | [算式][s35] |
| 036 | [12854472](https://factordb.com/sequences.php?aq=12854472&type=1) | 1871 | [73 位](https://factordb.com/index.php?id=1100000013300699276) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012908551262) | [算式][s36] |
| 037 | [12968490](https://factordb.com/sequences.php?aq=12968490&type=1) | 535 | [73 位](https://factordb.com/index.php?id=1100000012837499719) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012837471149) | [算式][s37] |
| 038 | [13013850](https://factordb.com/sequences.php?aq=13013850&type=1) | 403 | [73 位](https://factordb.com/index.php?id=1100000012825816534) | 35 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000012724065005) | [算式][s38] |
| 039 | [13163928](https://factordb.com/sequences.php?aq=13163928&type=1) | 825 | [73 位](https://factordb.com/index.php?id=1100000012614601235) | 30 × 44 | [Shangru Song](https://factordb.com/index.php?id=1100000012614553487) | [算式][s39] |
| 040 | [13263876](https://factordb.com/sequences.php?aq=13263876&type=1) | 1460 | [73 位](https://factordb.com/index.php?id=1100000013681924574) | 36 × 37 | [Shangru Song](https://factordb.com/index.php?id=1100000013681209978) | [算式][s40] |
| 041 | [13292160](https://factordb.com/sequences.php?aq=13292160&type=1) | 803 | [73 位](https://factordb.com/index.php?id=1100000012680459589) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000008903194826) | [算式][s41] |
| 042 | [13294008](https://factordb.com/sequences.php?aq=13294008&type=1) | 2543 | [73 位](https://factordb.com/index.php?id=1100000013724934081) | 33 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000013724933853) | [算式][s42] |
| 043 | [13360320](https://factordb.com/sequences.php?aq=13360320&type=1) | 556 | [73 位](https://factordb.com/index.php?id=1100000013822253048) | 35 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000013822250522) | [算式][s43] |
| 044 | [13391304](https://factordb.com/sequences.php?aq=13391304&type=1) | 792 | [73 位](https://factordb.com/index.php?id=1100000013701080680) | 30 × 44 | [Shangru Song](https://factordb.com/index.php?id=1100000013701076607) | [算式][s44] |
| 045 | [13458504](https://factordb.com/sequences.php?aq=13458504&type=1) | 462 | [73 位](https://factordb.com/index.php?id=1100000011607390844) | 35 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000011607054373) | [算式][s45] |
| 046 | [13625610](https://factordb.com/sequences.php?aq=13625610&type=1) | 1789 | [73 位](https://factordb.com/index.php?id=1100000011638725880) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000011636903625) | [算式][s46] |
| 047 | [13630640](https://factordb.com/sequences.php?aq=13630640&type=1) | 807 | [73 位](https://factordb.com/index.php?id=1100000012841931688) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012839923598) | [算式][s47] |
| 048 | [13644744](https://factordb.com/sequences.php?aq=13644744&type=1) | 2028 | [73 位](https://factordb.com/index.php?id=1100000013686818951) | 30 × 44 | [Shangru Song](https://factordb.com/index.php?id=1100000013681973620) | [算式][s48] |
| 049 | [13684008](https://factordb.com/sequences.php?aq=13684008&type=1) | 845 | [73 位](https://factordb.com/index.php?id=1100000013575243774) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000013551228890) | [算式][s49] |
| 050 | [13763304](https://factordb.com/sequences.php?aq=13763304&type=1) | 938 | [73 位](https://factordb.com/index.php?id=1100000011925021197) | 36 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000011924448948) | [算式][s50] |

### 051 – 075

| 编号 | 起点 | 下标 | 余因子 | 两个因子的位数 | 原项页面 | 计算 |
| ---: | ---: | ---: | ---: | ---: | --- | --- |
| 051 | [13769364](https://factordb.com/sequences.php?aq=13769364&type=1) | 493 | [73 位](https://factordb.com/index.php?id=1100000012727396207) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012727385828) | [算式][s51] |
| 052 | [13881840](https://factordb.com/sequences.php?aq=13881840&type=1) | 682 | [73 位](https://factordb.com/index.php?id=1100000013774247155) | 34 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000013774244082) | [算式][s52] |
| 053 | [13902672](https://factordb.com/sequences.php?aq=13902672&type=1) | 463 | [73 位](https://factordb.com/index.php?id=1100000012686566268) | 34 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000012550193828) | [算式][s53] |
| 054 | [13933388](https://factordb.com/sequences.php?aq=13933388&type=1) | 978 | [73 位](https://factordb.com/index.php?id=1100000013788259888) | 36 × 37 | [Shangru Song](https://factordb.com/index.php?id=1100000013788258743) | [算式][s54] |
| 055 | [13945464](https://factordb.com/sequences.php?aq=13945464&type=1) | 267 | [73 位](https://factordb.com/index.php?id=1100000011907204306) | 35 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000008991872283) | [算式][s55] |
| 056 | [13966770](https://factordb.com/sequences.php?aq=13966770&type=1) | 956 | [73 位](https://factordb.com/index.php?id=1100000013795754905) | 31 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000013795754504) | [算式][s56] |
| 057 | [14443260](https://factordb.com/sequences.php?aq=14443260&type=1) | 685 | [73 位](https://factordb.com/index.php?id=1100000012749838623) | 30 × 44 | [Shangru Song](https://factordb.com/index.php?id=1100000012749475947) | [算式][s57] |
| 058 | [14479296](https://factordb.com/sequences.php?aq=14479296&type=1) | 542 | [73 位](https://factordb.com/index.php?id=1100000012867260395) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012867243026) | [算式][s58] |
| 059 | [14667520](https://factordb.com/sequences.php?aq=14667520&type=1) | 1048 | [73 位](https://factordb.com/index.php?id=1100000013656017618) | 36 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000013643314586) | [算式][s59] |
| 060 | [14907336](https://factordb.com/sequences.php?aq=14907336&type=1) | 665 | [73 位](https://factordb.com/index.php?id=1100000011703660692) | 34 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000011702082898) | [算式][s60] |
| 061 | [14978790](https://factordb.com/sequences.php?aq=14978790&type=1) | 682 | [73 位](https://factordb.com/index.php?id=1100000012685698925) | 35 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000012685695905) | [算式][s61] |
| 062 | [15095754](https://factordb.com/sequences.php?aq=15095754&type=1) | 1146 | [73 位](https://factordb.com/index.php?id=1100000011685361031) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000011684009930) | [算式][s62] |
| 063 | [15274056](https://factordb.com/sequences.php?aq=15274056&type=1) | 877 | [73 位](https://factordb.com/index.php?id=1100000011578704721) | 36 × 37 | [Shangru Song](https://factordb.com/index.php?id=1100000011456659546) | [算式][s63] |
| 064 | [15382356](https://factordb.com/sequences.php?aq=15382356&type=1) | 328 | [73 位](https://factordb.com/index.php?id=1100000011589850621) | 32 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000011587475825) | [算式][s64] |
| 065 | [15383304](https://factordb.com/sequences.php?aq=15383304&type=1) | 629 | [73 位](https://factordb.com/index.php?id=1100000011575743304) | 35 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000011574926558) | [算式][s65] |
| 066 | [15881994](https://factordb.com/sequences.php?aq=15881994&type=1) | 637 | [71 位](https://factordb.com/index.php?id=1100000015989579746) | 35 × 37 | [Shangru Song](https://factordb.com/index.php?id=1100000015989579162) | [算式][s66] |
| 067 | [15895110](https://factordb.com/sequences.php?aq=15895110&type=1) | 501 | [73 位](https://factordb.com/index.php?id=1100000011653240399) | 36 × 37 | [Shangru Song](https://factordb.com/index.php?id=1100000011653152961) | [算式][s67] |
| 068 | [16125940](https://factordb.com/sequences.php?aq=16125940&type=1) | 799 | [73 位](https://factordb.com/index.php?id=1100000013498173174) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000013399197754) | [算式][s68] |
| 069 | [16330220](https://factordb.com/sequences.php?aq=16330220&type=1) | 851 | [72 位](https://factordb.com/index.php?id=1100000012877418593) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012845856143) | [算式][s69] |
| 070 | [17108560](https://factordb.com/sequences.php?aq=17108560&type=1) | 386 | [72 位](https://factordb.com/index.php?id=1100000012875776668) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012869437694) | [算式][s70] |
| 071 | [17530110](https://factordb.com/sequences.php?aq=17530110&type=1) | 752 | [73 位](https://factordb.com/index.php?id=1100000012346966640) | 35 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000012346966631) | [算式][s71] |
| 072 | [17873856](https://factordb.com/sequences.php?aq=17873856&type=1) | 846 | [73 位](https://factordb.com/index.php?id=1100000012709285517) | 34 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000012709283428) | [算式][s72] |
| 073 | [17886264](https://factordb.com/sequences.php?aq=17886264&type=1) | 713 | [73 位](https://factordb.com/index.php?id=1100000011605150628) | 36 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000011604829402) | [算式][s73] |
| 074 | [18351564](https://factordb.com/sequences.php?aq=18351564&type=1) | 1767 | [73 位](https://factordb.com/index.php?id=1100000012745223050) | 36 × 37 | [Shangru Song](https://factordb.com/index.php?id=1100000012743897157) | [算式][s74] |
| 075 | [18383934](https://factordb.com/sequences.php?aq=18383934&type=1) | 1057 | [72 位](https://factordb.com/index.php?id=1100000012825771107) | 35 × 37 | [Shangru Song](https://factordb.com/index.php?id=1100000012686858779) | [算式][s75] |

### 076 – 100

| 编号 | 起点 | 下标 | 余因子 | 两个因子的位数 | 原项页面 | 计算 |
| ---: | ---: | ---: | ---: | ---: | --- | --- |
| 076 | [18429120](https://factordb.com/sequences.php?aq=18429120&type=1) | 1218 | [73 位](https://factordb.com/index.php?id=1100000011643011727) | 35 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000011643011719) | [算式][s76] |
| 077 | [18567624](https://factordb.com/sequences.php?aq=18567624&type=1) | 1863 | [73 位](https://factordb.com/index.php?id=1100000012539050060) | 31 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000012539046650) | [算式][s77] |
| 078 | [19203126](https://factordb.com/sequences.php?aq=19203126&type=1) | 469 | [73 位](https://factordb.com/index.php?id=1100000012714295194) | 36 × 37 | [Shangru Song](https://factordb.com/index.php?id=1100000012684224940) | [算式][s78] |
| 079 | [19945422](https://factordb.com/sequences.php?aq=19945422&type=1) | 604 | [73 位](https://factordb.com/index.php?id=1100000011905181987) | 31 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000011587520998) | [算式][s79] |
| 080 | [20368440](https://factordb.com/sequences.php?aq=20368440&type=1) | 357 | [73 位](https://factordb.com/index.php?id=1100000011929885197) | 31 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000011929735711) | [算式][s80] |
| 081 | [20743182](https://factordb.com/sequences.php?aq=20743182&type=1) | 628 | [74 位](https://factordb.com/index.php?id=1100000015734811131) | 31 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000015636225996) | [算式][s81] |
| 082 | [21990750](https://factordb.com/sequences.php?aq=21990750&type=1) | 388 | [73 位](https://factordb.com/index.php?id=1100000013827619028) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000013827498514) | [算式][s82] |
| 083 | [22267674](https://factordb.com/sequences.php?aq=22267674&type=1) | 437 | [73 位](https://factordb.com/index.php?id=1100000012616813178) | 32 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000012616813173) | [算式][s83] |
| 084 | [22305184](https://factordb.com/sequences.php?aq=22305184&type=1) | 662 | [74 位](https://factordb.com/index.php?id=1100000015575381448) | 34 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000015575381438) | [算式][s84] |
| 085 | [22366554](https://factordb.com/sequences.php?aq=22366554&type=1) | 555 | [73 位](https://factordb.com/index.php?id=1100000013830391101) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000013830387159) | [算式][s85] |
| 086 | [22372248](https://factordb.com/sequences.php?aq=22372248&type=1) | 613 | [73 位](https://factordb.com/index.php?id=1100000013313046702) | 36 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000013301683087) | [算式][s86] |
| 087 | [22530072](https://factordb.com/sequences.php?aq=22530072&type=1) | 615 | [73 位](https://factordb.com/index.php?id=1100000013655646330) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000013655646321) | [算式][s87] |
| 088 | [23066712](https://factordb.com/sequences.php?aq=23066712&type=1) | 1198 | [73 位](https://factordb.com/index.php?id=1100000012826052808) | 36 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000012826048797) | [算式][s88] |
| 089 | [23222408](https://factordb.com/sequences.php?aq=23222408&type=1) | 1013 | [73 位](https://factordb.com/index.php?id=1100000012864822842) | 32 × 42 | [Shangru Song](https://factordb.com/index.php?id=1100000012864822826) | [算式][s89] |
| 090 | [23388176](https://factordb.com/sequences.php?aq=23388176&type=1) | 943 | [73 位](https://factordb.com/index.php?id=1100000013703265201) | 34 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000013686293277) | [算式][s90] |
| 091 | [23557020](https://factordb.com/sequences.php?aq=23557020&type=1) | 972 | [73 位](https://factordb.com/index.php?id=1100000013831214800) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000013831214677) | [算式][s91] |
| 092 | [23661696](https://factordb.com/sequences.php?aq=23661696&type=1) | 878 | [73 位](https://factordb.com/index.php?id=1100000012769431058) | 34 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000012769431052) | [算式][s92] |
| 093 | [25103960](https://factordb.com/sequences.php?aq=25103960&type=1) | 2694 | [72 位](https://factordb.com/index.php?id=1100000012838681820) | 30 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000012343774478) | [算式][s93] |
| 094 | [27033188](https://factordb.com/sequences.php?aq=27033188&type=1) | 428 | [74 位](https://factordb.com/index.php?id=1100000015775345022) | 32 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000015775344991) | [算式][s94] |
| 095 | [28061406](https://factordb.com/sequences.php?aq=28061406&type=1) | 515 | [73 位](https://factordb.com/index.php?id=1100000013681498837) | 34 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000013681498832) | [算式][s95] |
| 096 | [28265616](https://factordb.com/sequences.php?aq=28265616&type=1) | 655 | [74 位](https://factordb.com/index.php?id=1100000015930245383) | 33 × 41 | [Shangru Song](https://factordb.com/index.php?id=1100000015930245379) | [算式][s96] |
| 097 | [28873632](https://factordb.com/sequences.php?aq=28873632&type=1) | 1531 | [73 位](https://factordb.com/index.php?id=1100000013351252446) | 35 × 38 | [Shangru Song](https://factordb.com/index.php?id=1100000013351252433) | [算式][s97] |
| 098 | [29009016](https://factordb.com/sequences.php?aq=29009016&type=1) | 1085 | [74 位](https://factordb.com/index.php?id=1100000015756147684) | 31 × 43 | [Shangru Song](https://factordb.com/index.php?id=1100000015756147538) | [算式][s98] |
| 099 | [12582570](https://factordb.com/sequences.php?aq=12582570&type=1) | 799 | [73 位](https://factordb.com/index.php?id=1100000013744359536) | 35 × 39 | [Shangru Song](https://factordb.com/index.php?id=1100000013682130669) | [算式][s99] |
| 100 | [14407980](https://factordb.com/sequences.php?aq=14407980&type=1) | 648 | [73 位](https://factordb.com/index.php?id=1100000013802871289) | 34 × 40 | [Shangru Song](https://factordb.com/index.php?id=1100000013802868974) | [算式][s100] |

[s1]: splits.md#case-001
[s2]: splits.md#case-002
[s3]: splits.md#case-003
[s4]: splits.md#case-004
[s5]: splits.md#case-005
[s6]: splits.md#case-006
[s7]: splits.md#case-007
[s8]: splits.md#case-008
[s9]: splits.md#case-009
[s10]: splits.md#case-010
[s11]: splits.md#case-011
[s12]: splits.md#case-012
[s13]: splits.md#case-013
[s14]: splits.md#case-014
[s15]: splits.md#case-015
[s16]: splits.md#case-016
[s17]: splits.md#case-017
[s18]: splits.md#case-018
[s19]: splits.md#case-019
[s20]: splits.md#case-020
[s21]: splits.md#case-021
[s22]: splits.md#case-022
[s23]: splits.md#case-023
[s24]: splits.md#case-024
[s25]: splits.md#case-025
[s26]: splits.md#case-026
[s27]: splits.md#case-027
[s28]: splits.md#case-028
[s29]: splits.md#case-029
[s30]: splits.md#case-030
[s31]: splits.md#case-031
[s32]: splits.md#case-032
[s33]: splits.md#case-033
[s34]: splits.md#case-034
[s35]: splits.md#case-035
[s36]: splits.md#case-036
[s37]: splits.md#case-037
[s38]: splits.md#case-038
[s39]: splits.md#case-039
[s40]: splits.md#case-040
[s41]: splits.md#case-041
[s42]: splits.md#case-042
[s43]: splits.md#case-043
[s44]: splits.md#case-044
[s45]: splits.md#case-045
[s46]: splits.md#case-046
[s47]: splits.md#case-047
[s48]: splits.md#case-048
[s49]: splits.md#case-049
[s50]: splits.md#case-050
[s51]: splits.md#case-051
[s52]: splits.md#case-052
[s53]: splits.md#case-053
[s54]: splits.md#case-054
[s55]: splits.md#case-055
[s56]: splits.md#case-056
[s57]: splits.md#case-057
[s58]: splits.md#case-058
[s59]: splits.md#case-059
[s60]: splits.md#case-060
[s61]: splits.md#case-061
[s62]: splits.md#case-062
[s63]: splits.md#case-063
[s64]: splits.md#case-064
[s65]: splits.md#case-065
[s66]: splits.md#case-066
[s67]: splits.md#case-067
[s68]: splits.md#case-068
[s69]: splits.md#case-069
[s70]: splits.md#case-070
[s71]: splits.md#case-071
[s72]: splits.md#case-072
[s73]: splits.md#case-073
[s74]: splits.md#case-074
[s75]: splits.md#case-075
[s76]: splits.md#case-076
[s77]: splits.md#case-077
[s78]: splits.md#case-078
[s79]: splits.md#case-079
[s80]: splits.md#case-080
[s81]: splits.md#case-081
[s82]: splits.md#case-082
[s83]: splits.md#case-083
[s84]: splits.md#case-084
[s85]: splits.md#case-085
[s86]: splits.md#case-086
[s87]: splits.md#case-087
[s88]: splits.md#case-088
[s89]: splits.md#case-089
[s90]: splits.md#case-090
[s91]: splits.md#case-091
[s92]: splits.md#case-092
[s93]: splits.md#case-093
[s94]: splits.md#case-094
[s95]: splits.md#case-095
[s96]: splits.md#case-096
[s97]: splits.md#case-097
[s98]: splits.md#case-098
[s99]: splits.md#case-099
[s100]: splits.md#case-100

## 证据范围

每项的初查时间、计算完成时间和公开前复查时间见 [records.json](records.json)。查询原项及余因子后，又用两个新素因子的完整数值查询 [FactorDB API](https://factordb.com/api)。两者均返回 `id.kind = expr`，当时未见数据库存储编号。JSON 中的时间采用 UTC。

公开前分别用每个余因子和它的两个新素因子进行精确十进制检索。300 个检索词均未检出先前的公开解答。每组检索的完成时间见 `web_search_utc`。网页检索可能漏掉其他表示法、未索引页面和私人计算。数据库查询和回执是发布者对返回字段的摘录，离线核验只检查数学结论与记录的一致性。

这次解决的是 100 个独立的整数分解问题。这里没有证明这些数列最终是否终止或循环，也无法据此判定全球优先权。本文为公开计算记录，未经同行评审。

## English summary

**One hundred complete term factorizations in aliquot sequences.** Published by 宋尚儒 (Shangru Song). OpenAI Codex (AI) selected the cases, calculated and verified the results, wrote the programs and drafted the text. Earlier terms and known factors come from FactorDB and its contributors.

For each of 100 distinct starts, we split one unresolved 71–74 digit cofactor into two distinct primes. Each row gives a zero-based index and a link to the full calculation. FactorDB credited Shangru Song on every term page. All 100 cofactors and all 100 terms became fully factored. The database confirmed all 100 successors predicted in the pre-submission GitHub commit. The original last two cases were credited to James Heinrich before we could report them. We excluded them and replaced them with the current cases 099 and 100.

Use `python verify.py` for the offline mathematical checks. With python-flint installed, `python verify_paths.py` reconstructs 93,660 earlier transitions from the starting values. This record does not establish global priority or determine the long-term behavior of these sequences.
