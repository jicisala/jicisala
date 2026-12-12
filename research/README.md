# 宋尚儒 · 研究笔记

**Research notes published by 宋尚儒** · 2026-12-13

下列笔记均附原始问题出处与核验程序。以下结果为公开研究笔记，未经同行评审。欢迎提供更早的文献或指出错误。

| 问题 | 结果 | 研究笔记 |
| --- | --- | --- |
| [1994 年的 32 字母谜题](https://rec-puzzles.org/challenges/#rp-category) | 用三个普通名词可解。若以姓氏为类别，两套名单共给出 765 种组合。 | [解答与穷举程序](https://github.com/jicisala/jicisala/tree/main/research/surname-anagram) |
| [2⁴²⁷ + 35](https://factordb.com/index.php?id=1100000000628288920) 的完整分解 | 把最后一个 89 位合数分成两个素数。 | [完整分解及证书](https://github.com/jicisala/jicisala/tree/main/research/factorizations-3) |
| 质数倒数幂和 G(13,12) 与互异分拆数 D(21571) | 分解剩余的 87 位和 88 位合数，并为每个素因子给出证书。 | [两个数列的分解](https://github.com/jicisala/jicisala/tree/main/research/factorizations-2) |
| [FactorDB 数列分解表](https://factordb.com/tables.php) 中的三个合数 | 补齐 14 步卢卡斯数、广义对偶卡伦数及对偶威廉斯数各一项的全部素因子。 | [计算记录与素性证书](https://github.com/jicisala/jicisala/tree/main/research/factorizations) |
| [OEIS A137644](https://oeis.org/A137644) 的四阶递推是否成立？ | 成立。多项式系数线性递推的最低阶数为 **3**。 | [摘要及程序](https://github.com/jicisala/jicisala/tree/main/research/recurrences) · [PDF](https://github.com/jicisala/jicisala/blob/main/research/recurrences/output/pdf/recurrences.pdf) |
| [OEIS A137637](https://oeis.org/A137637) 的五阶递推是否成立？ | 成立。最低阶数为 **4**，并证明了整个 [A137634](https://oeis.org/A137634) 数表各行的最低阶数。 | [摘要及程序](https://github.com/jicisala/jicisala/tree/main/research/recurrences) · [PDF](https://github.com/jicisala/jicisala/blob/main/research/recurrences/output/pdf/recurrences.pdf) |
| [双重换位词方阵](https://rec-puzzles.org/challenges/#rp-transposal)能否超过 20 阶？ | **23×23** 构造，附 46 个行列词的核验链接。最大阶数待定。 | [方阵及程序](https://github.com/jicisala/jicisala/tree/main/research/transposal) · [PDF 第 1–2 页](https://github.com/jicisala/jicisala/blob/main/research/transposal/output/pdf/transposal.pdf) |
| [Chris Long 提出的局部条件](https://rec-puzzles.org/challenges/#rp-transposal)能否保证对称方阵存在？ | **不能**。给出三阶最小反例和通过额外奇偶检验的五阶反例。 | [反例及程序](https://github.com/jicisala/jicisala/tree/main/research/transposal) · [PDF 第 3 页](https://github.com/jicisala/jicisala/blob/main/research/transposal/output/pdf/transposal.pdf) |
| [MathOverflow 413703](https://mathoverflow.net/questions/413703/a-generalization-of-the-difference-of-squares-identity) 的系数公式如何证明？ | 证明四变量情形的猜想公式，给出五变量及一般情形的公式。 | [摘要及程序](https://github.com/jicisala/jicisala/tree/main/research/signed-products) · [PDF](https://github.com/jicisala/jicisala/blob/main/research/signed-products/output/pdf/signed-products.pdf) |

上表两条短递推已有 Georg Fischer 的实现，见 [A137644](https://github.com/archmageirvine/joeis/blob/c755e55be77837a322de6409756cbfa4df734678/src/irvine/oeis/a137/A137644.java#L14) 和 [A137637](https://github.com/archmageirvine/joeis/blob/dc04ec50c975f35c16f88ec7d2964bc069b326a0/src/irvine/oeis/a137/A137637.java#L12)。笔记给出最优性证明。

## English editions

- [A surname solution to Presson’s anagram](https://github.com/jicisala/jicisala/tree/main/research/surname-anagram) gives three examples and counts the solutions over two lists of surnames.
- [Complete factorization of 2⁴²⁷ + 35](https://github.com/jicisala/jicisala/tree/main/research/factorizations-3) supplies the two missing prime factors.
- [Two more factorizations](https://github.com/jicisala/jicisala/tree/main/research/factorizations-2) covers a prime reciprocal sum and an entry of OEIS A000009.
- [Three complete factorizations](https://github.com/jicisala/jicisala/tree/main/research/factorizations) includes the earlier factors, the six additional primes, and recursive primality certificates.

- [Minimal recurrence widths for two binomial sums](https://github.com/jicisala/jicisala/tree/main/research/recurrences) covers two conjectures by R. J. Mathar, with a minimum-width theorem for a family of algebraic generating functions.
- [A 23 × 23 double transposal square](https://github.com/jicisala/jicisala/tree/main/research/transposal) gives a construction for the rec.puzzles challenge and two counterexamples to a proposed criterion for symmetric squares.
- [Coefficients of powers of a product of signed linear forms](https://github.com/jicisala/jicisala/tree/main/research/signed-products) derives the conjectured four-variable sum and extends it to every positive integer power of the product.

**贡献说明 / Disclosure** · 宋尚儒发起并发布上述研究。OpenAI Codex（AI）完成选题、推导、构造、写作、编程及核验。各笔记列出原提问者与相关先例，不主张全球首创。

These notes were initiated and published by 宋尚儒. OpenAI Codex (AI) selected the problems, developed the arguments and constructions, drafted the manuscripts and programs, and ran the checks. The notes have not been peer reviewed.
