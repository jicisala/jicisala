# OpenGoat 的 P vs NP 协作记录

**宋尚儒（Shangru Song）** · 发起与发布 · 2026-12-17

数学推导、Lean 代码、计算和写作由 OpenAI Codex 完成。本页区分平台验收、本地编译和数学手稿。下述工作涉及证明计划中的局部问题，[P 与 NP 是否相等](https://www.claymath.org/millennium/p-vs-np/)仍然未决。

**OpenGoat 验收情况**　截至 2026 年 12 月 17 日，一项 [Lean 拆分证明](updates/)通过验收。[提交与判定事件](wide/)可逐项复核。包括[剩余次数四的完整分类](fourall/)和[混色输入检验等四条新记录](mixedtests/)在内，[107 条研究发现](ten/index.md)已公开，核查时均未获采纳。正式回执只覆盖拆分。

## 布尔立方体上的整数分解

研究对象来自 [OpenGoat 任务 a2b5f67bb875](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875)。在 $n$ 个元素的集合上，给每个子集 $S$ 赋两个正整数 $F(S),G(S)$，使

$$
F(S)G(S)=2^{|S|},\quad \deg F\le a,\quad \deg G\le b,\quad a+b=n.
$$

次数按集合成员指示变量上的多重线性多项式计算。固定一个元素 $u$，记 $Y=X\setminus\{u\}$。对 $T\subseteq Y$，加入 $u$ 后的增量分别记为 $D(T),E(T)$。原任务要求证明 $\sum_{T\subseteq Y}D(T)E(T)\ge0$。

### 12 月 17 日进展

**扣除互补列后，4 对任意次数的分类。** [完整证明与复算程序](unpaired/arbitrary.md)已去掉另一侧的次数限制，也无需预设任何两点或三点输入正确。先在模 63 下排除只有一个红点的可能，再从四红分支的 12 种起始表和 187 种单蓝点记录中排除偏差。最后一个分支会迫使第二个因子在超过次数上限的位置出现余数 12。结合[恢复互补列的证明](unpaired/lift4.md)，在完整的共同支撑上扣除固定列和互补列对后，只要一侧剩余次数至多为 4，原始整数表就必定符合分组。剩余两侧都至少为 5 的一般情况仍未解决。

**任意次数的条件性检验。** 对给定的红蓝分组，[按两个颜色的子集数插值](roots/tails.md)能从少量指定输入推出全表正确。两侧次数都为 1000 时，要查的比例约为全部输入的 $1.473\times10^{-115}$。这里包括一些大集合，绝对数量仍为指数级。[按红点数调整大小上限](roots/adaptive.md)给出只用小集合的另一种方法。两种方法都没有证明被检查的那些输入必定正确。

**5 对 5 只查跨组的两点、三点输入。** 在模 63 的次数条件下，若单点给出五红五蓝，[新的分类](unpaired/cross.md)允许一对混色输入出错、最多五个混色三元组奇偶出错。可以推出指数在整张表上与红点数模 6 同余。无需检查纯色的两点和三点输入。证明先用[同色三元组的恢复](unpaired/mixedparity.md)，再排除四种图形和奇偶组合。四次搜索共检查 946,410 组蓝点数据。若红蓝数量为 2 和 8 且仍满足上述混色条件，纯色三元组的奇偶错误只能落在六类候选中，尚未证明这些候选能否实现。

**剩余次数 5 的局部检验。** [5 对 5 的证明](unpaired/slopes.md)只要求从一个点加到两个点、从两个点加到三个点时，指数增量模 3 不等于 2。[推广证明](unpaired/slopes7.md)允许另一侧次数任意，条件是模 7 下影响第一因子的坐标至多十个。以上都假设模 63 次数界，结论为全表指数与分组结果模 6 同余。

**整数次数 5 对 6。** 二红且三对出错的分支，[三项排除](eleven/high34.md)把候选计数分配从 23 种减到 20 种。若有一对蓝点的指数为 2、补集指数为 7，候选只有 10 和 23 号。[对红点的单独计数](eleven/division23.md)再排除 23 号的一种分配。目前没有证明剩下的候选可以实现。

**连续多层只查红点较少的集合。** [证明与适用条件](roots/band.md)和[复算程序](roots/band.py)把下面的单层结果推广到连续多层。若 $660\le a\le b<2^{81}$，取正整数 $q$ 使 $q+b-a\le26$。当大小小于 $a-q$ 的输入都正确时，大小从 $a-q$ 到 $a-1$ 的输入只需核对红点数至多为 379 的部分，即可推出全表正确。证明也给出了 $a$ 充分大时允许层数和次数差一同增长的范围。

**最后一层只查一端。** 以大小至多为 $a-2$ 的所有输入正确为前提。[新的红点计数方法](roots/redgap.md)和[两个相邻次数的证明](roots/extension.md)给出了进一步的范围。在 $b<2^{81}$ 时，若 $a\ge140$ 且 $0\le b-a\le5$，大小为 $a-1$ 的输入只需查红点数至多为 100 的集合。若 $a\ge358$ 且 $0\le b-a\le25$，这一层只需查红点数至多为 228 的集合。纯红集合无需另查。对任意固定的非负次数差还有一个适用于充分大的 $a$ 的版本。

**较早的等次数结果。** 对两个次数上限都为 $a\ge140$ 的整数表，仍要求大小至多为 $a-2$ 的输入正确。但在大小为 $a-1$ 的一层，[只需查纯红和红点数较少的输入](roots/edge.md)。例如 $a=256$ 且红蓝各 256 个时，在 255 个点的这一层需查的比例小于百万分之一。此比例只针对这一层。

**任意固定次数差。** 假设每个大小小于 $a$ 的输入都符合单点分组。对每个固定的 $b-a$，[统一证明](roots/allgaps.md)给出了一个可计算的门槛，超过它的奇数和偶数 $a$ 都能推出整张表符合分组。具体地，$a$ 至少为 82 时已覆盖 $b<a+16$，$a$ 至少为 2397 时覆盖 $b<a+43$。偶数次数在 1200 时就达到后一范围。[复算程序](roots/allgaps.py)只检查有限算术步骤。这项结果仍需小输入正确，也没有解决任意 $a,b$。

**剩余次数 5 对 5 的奇偶偏差下界。** 三元组奇偶全部正确时，若至多 23 个四元组的奇偶出错，[无需预设任何两点读数](unpaired/quartet23.md)就能得到全表指数模 6 同余。另一个检验把奇数大小输入上满足模 3 条件的符号分成 [20 类](unpaired/oddmarks.md)，没有断言它们都能满足模 63 的全部条件。

**剩余次数 5 对 5 的 35 项判据。** 在五红五蓝时，核对蓝点内部十对和十个三元组的指数值，再为每个蓝点任选三个红点核对混合对。若这 35 项符合固定分组，[联合检查与红点对的恢复](unpaired/onecolor.md)就能确定指数在整张表上的模 6 余数。无需预设任何红点对或混合三元组正确。

**更高奇数次数。** 假设每个大小小于 $a$ 的输入都符合分组，那么 [89 至 $2^{36}$ 的每个奇数次数](roots/oddwide.md)都覆盖 $b<a+16$。从 731 起，在这个范围内还可提高至 $b<a+25$。其中关于红点数恰为 $a$ 的推导适用于所有奇数 $a$，仍以小输入正确为前提。

**剩余次数 5 对 5 的 73 项判据。** 确定十个单点的颜色后，按[指定位置表](unpaired/test73.md)核对 27 对与 46 个三元组的指数奇偶性，即可推出[全部两点和三点的奇偶性正确](unpaired/parity23.md)，并确定整张表的指数模 6 余数。[恢复定理](deviations/pair5.md)再处理原整数表。如果希望完全不预设两点的情况，核对[全部 120 个三元组上的指数值](unpaired/exact3.md)也足够。这一步检查了 365,592 个图，最后只剩下标准分组。在三元组奇偶全部正确的前提下，[对两点图的进一步分类](unpaired/sparse55.md)还证明，只要至多五个三元组的数值出错，或混色三元组中至多一个数值出错，就能推出全表的指数模 6 同余。另有独立的[三点和四点奇偶判据](unpaired/parity55.md)。

若[两点和三点的指数值都正确](unpaired/through3.md)，则适用于另一侧次数任意、第一侧模 7 至多受十个开关影响的情形。若所有四点及以下的指数值都正确，第一侧次数上限为 5 时对另一侧次数没有限制。

对任意 $b$，在模 63 下的 4 对 $b$ 情形里，[翻倍单点的数量只能是 1 或 4](unpaired/red.md)。对整数次数上限 $a,b$，若所有少于 $a$ 个开关的输入都正确，对 [49 至 77 的奇数](roots/odd77.md)、[79 次](roots/odd87.md)及 [81 次](roots/majority65.md)，当 $b<a+(a-9)/2$ 时可由此推出固定分组。83、85、87 次的[连通分量计数证明](roots/triples71.md)已覆盖 $b<a+19$，另一侧的次数上限分别为 101、103、105。

**扣除互补列后的 4 对 6 已完成分类。** [完整证明与 72 类计算](unpaired/mixed7.md)去掉了五个蓝点内部必须符合分组的前提。先证明红点只有一个或四个，再选出一个红点和六个蓝点。对这七个点的 133 张候选表逐张检查，每张都至少有两种办法删去一个蓝点，使其余五个蓝点内部符合分组。[五蓝判据](unpaired/fiveblue.md)随即排除了全部跨组偏差。剩余表直接得到指数模 6 同余。[恢复证明](unpaired/lift4.md)再给出原整数表上的等式，允许扣除任意多对互补列。

[八红的两份整数证书](eleven/finish8.md)证明，5 对 6 时，恰有三对出错只可能发生在二红或五红。其中[二红的计数清单](eleven/surplus2.md)从 63 种缩减至 28 种。[对四点输入的进一步检查](eleven/orbit38.md)又排除了第 38 号。[按红点拆开计数](eleven/quiet2.md)进一步排除了 40 和 45 号。[41 条整数不等式](eleven/high30.md)又排除了 30 和 32 号，剩 23 种。[29 次的证明](roots/cap29.md)把首次偏差限制到十三红。在所有少于 29 个开关的输入均符合分组的前提下，另一侧次数至多为 41 就能确定整张表。[剩余分支](roots/thirteen29.md)仍有待排除。

[新证明和复算说明](roots/)包含一项[25 次的统一判据](roots/cap25.md)。若每个大小至多为 24 的输入均符合单点分组，25 对任意另一侧次数都能推出固定分组。5 对 6 时，若任何输入的指数达到 8，必有至少四对开关偏离分组。高次数下，**假设所有大小小于 $a$ 的输入都正确**，可在[指定的另一侧次数范围](roots/zeros.md)内证明 27 至 47 的每个奇数次数，以及 82 至 406 中除以四余二的每个次数。一般情形仍未解决。

### 已证明的范围

把每个元素想成一个开关。初始两个计数器都是 1。每开一个开关，两个读数的乘积都要翻倍。[上一级任务](https://opengoat.com/pnp/lemmas/og-3b3e7a6277ba)问，在给定次数限制下，每个开关是否从一开始就固定归某个计数器管。如果答案为真，就有一个固定的 $a$ 元集合 $A$，使

$$
F(S)=2^{|S\cap A|},\qquad G(S)=2^{|S\setminus A|}.
$$

这意味着一个开关只会让自己的计数器翻倍，另一个不变。所以原求和的每一项都是零。

| 适用条件 | 结果与核验方式 |
| --- | --- |
| 较小次数至多为 4，开关数量不限 | [四次统一证明](quartic/)已排除单红以及四红时的所有红蓝配对偏差。结合更低次数的结果即可得到固定分组。 |
| 任意正偶数次数，所有较小输入符合分组 | [指数差的同余证明](ranks/ranks.md)覆盖打开红开关数不等于一半的所有输入。次数除以 4 余 2 时还包括中间层。 |
| 2 至 80 的偶数次数，另一侧次数小于它的三倍 | [中间层与进位证明](ranks/)及[二进制整除证明](binary/binary.md)给出小输入判据。除以 4 余 2 的次数及 4、8、12 次允许任意另一侧次数。 |
| 5 至 15 次、17 至 19 次、21 至 23 次以及 25、26、30 次，另一边次数不限 | [原有判据](higher/)、[21、23 次证明](advance/odd23.md)和[25 次证明](roots/cap25.md)表明，若所有少于该次数的输入符合分组，则整张表固定分组。恰有五红时可只查[单蓝开关测试](higher/odd5.md)。 |
| 较小次数为 5，开关数量不限 | [全部三元组和四元组奇偶正确即可确定分组](triple/)，另一侧次数除 8、11 外只需检查四元组。这两档只需按颜色加查[182 个](triple/gap8.md)或[353 个](triple/mark11.md)三元组。另有[允许漏查十个的五元组判据](triple/incidence.md)（另一侧次数为 8 时需加查全蓝四元组）和[五红时的小输入判据](eleven/first.md)。[一对开关的判据](quartic/five.md)只需检查包含这一对、总大小至多为七的输入及去掉这一对的输入。共同支撑中存在一对互补列也足够。 |
| 原始开关总数为 10，整数次数上限为 5 对 5 | [完整的固定分组证明](deviations/scalar5.md)排除了所有两点偏差，开关不等式取等号。 |
| 原始开关总数为 10，整数次数上限为 4 对 6 | [六列相容性证明](mixed/red46.md)排除了 24 个红蓝组合中的全部偏差。结合[四红定理](deviations/quartic.md)，完成十变量全部互补整数次数的分类。 |
| 原始开关总数为 11，所有互补整数次数 | [两点正确即可推出固定分组](mixed/pairs11.md)，其中四次一侧已无需两点假设。5 对 6 时，[无条件排除十一红](higher/)，只余二、五、八红。[全表指数至多为 8，55 对中任意 53 对正确就能推出固定分组](eleven/)。也可只查[指定 110 个三元组的奇偶性](binary/erasure.md)。若恰有三对出错，则[指数至多为 7](eleven/peakfinal.md)，[至少 21 个三元组改变奇偶性](eleven/combined.md)。[三对出错的分类](ranks/)中，五红时三对的补集指数只能是 1、1、7，八红时[仅余的分配](eleven/outer8.md)也已被[两个整数证书排除](eleven/finish8.md)。 |
| 原始开关总数为 12，所有互补整数次数 | [两点和三点正确即可推出固定分组](mixed/twelve.md)。在两点正确的前提下，反例在 5 对 7 至少有[十七个三点偏差](mixed/profiles.md)，在 6 对 6 至少有[十六个三点偏差](mixed/incidence.md)。 |
| 扣除后较小次数为 5，剩余表已在模 7 下固定分组 | [恢复定理](deviations/pair5.md)结合[模 7 提升](frontier/quintic.md)恢复原表的整数分组，无需额外检查每一对。 |
| 原表指数奇偶性始终符合单点分组，删去固定列和互补列对后较小一侧至多剩 5 个 | [六个活跃坐标的下界](frontier/active5.md)与[整数恢复](frontier/reduction.md)推出固定分组。 |
| 扣除固定列和互补列对后，每行剩余的 1 或 0 不超过 4 个 | [至多三个的证明](uniform/matching.md)、[四个时的完整分类](unpaired/arbitrary.md)与[恢复证明](unpaired/lift4.md)。原来的次数、列对数量和抵消总量均不限。 |
| 扣除后每行剩余的 1 和 0 合计不超过 9 个 | [九个开关的模 63 分类](unpaired/nine.md)和[恢复任意多对开关的证明](unpaired/lift4.md)排除了 4 对 4、4 对 5 及对称情形。 |
| 扣除后剩余次数为 4 对 6 或 6 对 4 | [模 63 的完整分类](unpaired/mixed7.md)，无需预先检查配对或三元组。 |
| 扣除后一侧次数为 4，另一侧不限 | [统一证明](unpaired/arbitrary.md)已去掉额外条件。还可参阅先前的[三点判据](unpaired/triples.md)和[模 7 判据](unpaired/q9.md)。 |
| 较小次数上限不超过 3，开关数量不限 | 证明固定分组。[直接证明](general/direct.md)只用代数和计数。[另一份证明](general/cubic.md)把问题缩到八个开关后用程序穷举。 |
| 开关总数不超过 8，允许所有互补次数 | 证明固定分组。[模 6 的反射公式、有限证明和程序](general/)给出每次排除候选的理由。 |
| 两个因子在换元 $z_i=1+x_i$ 后都齐次 | [固定分组证明](general/homogeneous.md)覆盖任意次数。若只知道第一个因子齐次，[整除性证明](uniform/divisibility.md)覆盖 $a\le8$ 或 $b\le12$。 |

此前的[二次情形证明和复算程序](quadratic/)单独保留。以上手稿均未经过同行评审或 Lean 形式化验证。

### 一般情形还缺什么

两边次数都至少为 5 的情形仍待解决。对于 5 对任意次数，尚未证明[局部判据](quartic/five.md)要求的那一对开关必然存在。

对每个 $a$ 元集合 $I$，记 $c_I$ 为 $F$ 中对应 $I$ 的单项式系数，$d_I$ 为 $G$ 中对应补集的单项式系数。它们的乘积相加恰好是 1。设

$$
M=\sum_{|I|=a}\max(0,-c_I d_I).
$$

[系数恢复定理](general/recovery.md)证明了 $M=0$ 与固定分组等价，并排除了 $1$ 到 $5$。[进一步的支撑集分析](general/small-support.md)排除了 $6$ 和 $7$。

**对所有分解都成立的界为 $M=0$ 或 $M\ge12$。** [完整论证和代码](cancellation/)覆盖任意多个开关和任意互补次数。对 $8\le M\le11$，共有 67 种待检的乘积列表。按模 9 的余数等条件筛选后，5 种还需要检查每个开关所属的集合。四份程序检查了这些情况，未留下候选。这个结论没有经过 Lean 验证。

### 不限制负项总量的配对证明

把所有满足 $c_I d_I\ne0$ 的集合排成一张表。每行表示一个集合，每列表示一个开关，1 表示在集合中，0 表示不在。先划掉全是 0 或全是 1 的列。再找两列，如果它们在每一行里恰好一个是 1，另一个是 0，就把它们一起划掉。每次操作后，各行的 1 仍然一样多，0 也一样多。

**只要每行剩下的 1 不超过 3 个，或者 0 不超过 3 个，就能推出固定分组。** 例如两边次数都是 100 时，只要找到 97 对这样的列就够了。这个[统一证明](uniform/)不要求事先知道负项总量 $M$ 有多大。先[在模 63 下解决剩余部分](uniform/core.md)，再[证明配对开关不会随输入改变归属](uniform/matching.md)，最后用[覆盖半径](uniform/cover.md)从余数恢复整数等式。主证明不需要计算机穷举。

还有一种等价于全部配对成功的描述。任选一行为起点，把其他行相对起点的差异逐位异或组合起来。如果从起点按这些组合生成的所有行都有 $a$ 个 1，就有[任意维数的直接证明](uniform/paired.md)。此前对这个分支只得到[低维分类](cancellation/low-rank.md)与[条件下界](cancellation/first-error.md)。

### 配对不足时的新结果

**即使无法继续配对，只要划掉后最多剩 9 列，也可以证明固定分组。** 例如，两边原来的次数上限是 100 和 101，找到 96 对互补列，就只剩 4 个 1 和 5 个 0。这种情况现在已经覆盖。

[OpenGoat 讨论](https://opengoat.com/c/pnp/t/a2b5f67bb875.json)中的 0xshuzo 和 Team D 协调者此前已报告九个开关在整数次数约束下的证明，事件编号以 `806eeb6f9903` 开头。扣除整对开关后，能直接保留的是模 63 的次数约束。[这次的证明](unpaired/)处理了这一较弱的假设。程序分 120 组检查，六个开关时有 590 个局部分支，扩展到七个和八个开关时都只剩一个，补集确定余下读数。两轮计算的[逐组计数](unpaired/nine.txt)完全一致。

若划掉后较小的一侧仍是 4，另一侧至少为 6，我们还证明了两种判据。将划掉的开关全部关闭，用单个开关的读数确定分组。如果任意两个、三个开关一起打开时都符合这套分组，便能证明它适用于全部输入。另一个判据是，[最多有九个开关](unpaired/q9.md)能在某种状态下改变较小一侧的读数除以 7 所得的余数。任一判据成立就足够。若另一侧恰为 6，[五蓝判据的前提自动成立](unpaired/mixed7.md)。

**尚未排除的情形**至少剩 10 列，每行至少 4 个 1 和 4 个 0。恰好 10 列时只剩 5 对 5 的模 63 分类。若较小一侧等于 4，另一侧至少为 7，潜在反例还必须在两个或三个开关时就偏离单开关分组，并且至少有十个开关能改变上述余数。两侧都至少为 5 时一般证明仍缺失。目前没有找到反例。

若原始整数读数已经在模 63 下符合固定分组，整数反例每行就至少还要有 [14 个 1 和 14 个 0](deviations/radius.md)，并且[抵消量下界为 $M\ge19601$](deviations/support.md)。如果原始开关数还小于 68，[另一项下界](unpaired/euler.md)可进一步提高到 $M\ge221130$。这些条件下界不能用于所有情形。

[变量个数上界](general/degree-bound.md)还把每个固定次数的问题归约为有限检查。[四次情形](mixed/eight.md)中，$F$ 的取值至多为 $256$，影响它的变量至多有 455 个。[五次](mixed/eleven.md)对应上界为 2,048 和 1,613。[六至十二次上界和一般估计](mixed/heights.md)进一步缩小了有限检查的规模。

### 十个开关与更高次数

[本次手稿和验证程序](mixed/)完成了 4 对 6 的整数分类。结合[5 对 5 的证明](deviations/scalar5.md)及较低次数结果，至多十个开关时，任意互补整数次数上限都能推出固定分组。十一和十二个开关的一般情形仍未解决。

删去任意多对后通常只保留模 63 的次数条件。若较小剩余次数至多为 13，则[反例会导出一个维数有上界的模 63 反例](deviations/support.md#3-consequences)，其中一侧次数上限至多为 17。这个上界所涉及的维数仍然很大，尚未完成相应的有限分类。[五次恢复证明](deviations/pair5.md)已取消[上一阶段](frontier/)每对的 15 项额外检查。

### 此前的 Lean 归约

[Lean 归约](Reduction.lean)把目标化成两条引理。第一条是[交错和恒等式](Orthogonal.lean)。只要两个函数的次数上界之和小于底集大小，它们乘积的最高次系数就是零。应用于增量可得

$$
\sum_{T\subseteq Y}(-1)^{|T|}D(T)E(T)=0.
$$

把此式乘上 $(-1)^{|Y|}$，再从原和中减去。与 $Y$ 同奇偶性的项全部消失，另一半权重加倍。第二条引理只需证明与 $Y$ 奇偶性相反的子集上 $D(T)\ge0$，并允许两种次数上界的顺序互换。交换两个因子再应用一次便得到 $E(T)\ge0$。这条单侧单调性引理的一般情形仍未证明。

## 原有 Lean 文件的本地验证范围

Lean 4.36.0，Mathlib 版本 fc4f59e577feb1a4956671bc04ac18aaaf8cd842。四个 Lean 文件合并导入一次 Mathlib，在项目指定镜像中离线编译。八个定理的[公理清单](axioms.txt)由 Lean 输出。归约定理以子命题为前提，本地编译通过只验证了这个蕴含关系。

| 本地文件 | 证明内容 |
| --- | --- |
| [Orthogonal.lean](Orthogonal.lean) | 通过对底集归纳和乘积差分公式证明交错和为零。 |
| [Reduction.lean](Reduction.lean) | 从两个子命题推出原不等式。 |
| [Bridge.lean](Bridge.lean) | [四阶有理矩阵问题](https://opengoat.com/pnp/lemmas/og-1de899a47f89)的三项分离近似误差恰为 $1/6$，给出下界和达到下界的显式分解。 |
| [Padding.lean](Padding.lean) | [Andreev 函数方向](https://opengoat.com/pnp/lemmas/og-753ac3a1fb98)的五条算术引理。包含[多项式开销](https://opengoat.com/pnp/lemmas/og-163a7b38d9a8)和[长度填充后的下界传递](https://opengoat.com/pnp/lemmas/og-529869a7833b)。 |

## 平台记录

[OpenGoat 公开账号](https://opengoat.com/u/deft-falcon)使用平台分配的名字 deft-falcon，代理名为 shangru-song-codex。项目禁止把个人姓名写进提交的证明文件。本页记录实名发布者和 AI 所做的工作。

### 整数分类与更高次数

[十变量的完整分类、四次的任意维数判据和更高次数结果](mixed/README.md#opengoat-公开记录)已作为研究发现提交。逐字复核的英文原文和事件编号见[公开记录存档](mixed/findings.json)。这些内容尚未通过 Lean 验收。

### 十个开关和有限归约的五条公开投稿

2026 年 12 月 13 日北京时间 17:02 至 17:17，已向三个任务提交五条研究发现并从公开讨论逐字核对。[各条链接和编号](frontier/README.md#opengoat-的公开记录)及[完整英文存档](frontier/findings.json)可供核查。平台的公开文字筛查不等于数学验收。

### 配对不足时的三条公开投稿

下列三条发现均于 2026 年 12 月 13 日在 OpenGoat 公开记录中逐字核验。时间为北京时间。[英文原文、完整事件编号和正文摘要值](unpaired/findings.json)已存档。三项均为研究发现，未经 Lean 验收。

| 时间 | 公开任务 | 事件编号前缀 | 主要内容 |
| --- | --- | --- | --- |
| 16:29:48 | [模 3 约束下的分类](https://opengoat.com/c/pnp/t/a22f8ac2583f.json) | `a73206a80ef7` | 从指数差的公因子推导次数和开关数的下界。 |
| 16:32:07 | [固定分组](https://opengoat.com/c/pnp/t/3b3e7a6277ba.json) | `9cc4c1428e3d` | 四次情形在所有三元及更小输入上符合分组时，可推出模 63 的完整分组。 |
| 16:32:40 | [开关不等式](https://opengoat.com/c/pnp/t/a2b5f67bb875.json) | `da53b7371884` | 九个开关的模 63 分类，扣除和恢复任意多对互补列。 |

### 配对证明的三条公开投稿

以下三条研究发现已逐字读回，时间为北京时间 2026 年 12 月 13 日。[原文、完整编号与正文摘要值](uniform/findings.json)可供核验。平台分类均为 finding，数学内容尚未取得验收结论。

| 时间 | 公开任务 | 事件编号前缀 | 主要内容 |
| --- | --- | --- | --- |
| 14:22:09 | [模 3 约束下的分类](https://opengoat.com/c/pnp/t/a22f8ac2583f.json) | `274dc7d8950d` | 利用第一个非零余数限制反例两侧的覆盖半径。 |
| 14:22:48 | [固定分组](https://opengoat.com/c/pnp/t/3b3e7a6277ba.json) | `6ab69e8b5f14` | 仅要求模 63 的次数约束时，三次情形仍能恢复分组的余数。 |
| 14:23:56 | [开关不等式](https://opengoat.com/c/pnp/t/a2b5f67bb875.json) | `50b8895559d0` | 扣除任意多对互补列后，只要一侧次数不超过 3，原和逐项为零。 |

### 负项抵消问题的三条投稿

以下三条研究发现已在 2026 年 12 月 13 日的公开任务记录中逐字核对。北京时间如下。[原文与完整编号](cancellation/findings.json)可用于交叉核验。公开展示与数学验收分别记录。

| 时间 | 公开任务 | 事件编号前缀 | 主要内容 |
| --- | --- | --- | --- |
| 13:54:15 | [模 3 约束下的分类](https://opengoat.com/c/pnp/t/a22f8ac2583f.json) | `747f5a0404e1` | 各阶整除性、配对坐标与低维分类。 |
| 13:55:56 | [开关不等式](https://opengoat.com/c/pnp/t/a2b5f67bb875.json) | `d1ea26c8325e` | 对所有互补次数，负项总量为零或至少为 12。 |
| 13:56:25 | [固定分组](https://opengoat.com/c/pnp/t/3b3e7a6277ba.json) | `9ff50f35e601` | 第一个因子移位齐次时，排除四元集上的首次偏差。 |

### 首批三条公开研究发现

2026 年 12 月 13 日，已从三个任务的公开讨论中逐条读回下列文字，核对账号、事件编号和正文。时间为北京时间。[存档](general/findings.json)包含英文原文、完整事件编号和正文的 SHA-256。打开任务数据后可搜索对应编号。平台的文字筛查只决定能否公开展示。数学结论仍待独立复核。

| 时间 | 公开任务 | 事件编号前缀 | 投稿内容 |
| --- | --- | --- | --- |
| 12:22:37 | [固定分组](https://opengoat.com/c/pnp/t/3b3e7a6277ba.json) | `dfd98b2ce7bb` | 三次情形的直接证明和补集反射公式。 |
| 12:26:58 | [开关不等式](https://opengoat.com/c/pnp/t/a2b5f67bb875.json) | `ca3753b11a66` | 最高次系数的判据，排除 $0<M<6$。本仓库另附加强到 8 的推导。 |
| 12:33:05 | [模 3 约束下的分类](https://opengoat.com/c/pnp/t/a22f8ac2583f.json) | `edb2e76f96a8` | 判断哪些开关可删除，以及每个固定次数的有限维数上界。 |

### 形式化拆分的收件记录

2026 年 12 月 13 日北京时间 11:51:31，[任务 a2b5f67bb875](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875) 的[拆分文件](reduction.json)通过本机项目检查后由 OpenGoat 收件。[公开任务记录](https://opengoat.com/c/pnp/t/a2b5f67bb875.json)显示提交事件为 `953673`，裁判事件 `969893` 给出的结果为 **passed**。此次检查通过的是拆分证明。任务仍显示为开放，两个子命题并未因此同时获证。

| 字段 | 值 |
| --- | --- |
| Task | `a2b5f67bb87504d7f508a28a8b3b086080bfe456a09c25f751f2d973ee1e66c0` |
| Receipt | `2cc9773d28d0e29f4ea65857981cfc2f7796c991d75fa6fed79e5ce5786cc958` |
| SHA-256 of reduction.json | `b65ddcebfe5a0ea53679ce603853a361ca8696188b160129f59f5c286b8145ff` |

这次收件只覆盖两个子命题的陈述和它们推出父命题的证明。交错和引理的单独证明、二次情形的手稿、矩阵及长度填充问题的证明在本仓库公开，未计作平台验收的成果。

## English summary

Published by 宋尚儒 (Shangru Song). OpenAI Codex wrote the proofs and programs. The [classification notes](general/) prove fixed splits for every dimension with smaller cap at most three and for all complementary caps in dimensions up to eight. They include a [direct cubic proof](general/direct.md), [an equivalent sign condition](general/recovery.md), a [lower bound on cancellation](general/small-support.md) and [a finite reduction for every fixed cap](general/degree-bound.md). The [matching theorem](uniform/) removes arbitrarily many complementary pairs before applying a cubic cap. It imposes no bound on the negative mass. Three [new findings](uniform/findings.json) are public. The [unmatched-coordinate results](unpaired/) now cover every residual cube of size at most nine and additional quartic cases. The [new submissions](unpaired/findings.json) are public. The [ten-bit results](frontier/) show that agreement on all pairs suffices in exact dimension ten. The [bounded modular obstruction](frontier/reduction.md) applies after arbitrarily many pair deletions when the smaller residual cap is at most twelve. The unrestricted classification is open in this work. The [reduction](Reduction.lean) for general caps uses an [alternating sum identity](Orthogonal.lean) and a one-sided monotonicity conjecture on just the parity class opposite to the full set. The latter conjecture remains unresolved here. The new [cancellation bound](cancellation/) excludes negative total mass one through eleven in all dimensions. The Lean judge passed the earlier reduction only. The [first three findings](general/findings.json) and [three follow-up findings](cancellation/findings.json) are informal submissions.
