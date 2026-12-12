# Minimal recurrence widths for two binomial sums

**宋尚儒** · 2026-12-13 · Research note v2 · 未经同行评审

[四页证明 / Full proof](output/pdf/recurrences.pdf) · [可编辑源稿 / Typst](note.typ) · [符号验证 / Python](verify.py)

## 两条猜想及其最短递推

R. J. Mathar 于 2026 年 12 月 11 日在整数数列数据库 OEIS 中提出两条递推猜想。这份笔记从数列定义出发证明两式，并进一步研究一个问题。若允许递推系数为下标的任意多项式，至少要回看多少项？

| 数列 | 开头六项 | 猜想中的最大滞后 | 证明可达的最小滞后 | 在最小滞后下的最低系数次数 |
| --- | --- | ---: | ---: | ---: |
| [A137644](https://oeis.org/A137644) | 1, 3, 16, 95, 591, 3780 | 4 | **3** | 3 |
| [A137637](https://oeis.org/A137637) | 1, 6, 32, 170, 899, 4764 | 5 | **4** | 4 |

这里的最小性针对从某一项起成立的齐次线性递推，系数可以是复系数多项式。减少滞后需要提高系数次数。**先例说明**　第一页浅绿色区域中的两个短递推已见于 Georg Fischer 的 jOEIS 代码，[A137644（2025）](https://github.com/archmageirvine/joeis/blob/c755e55be77837a322de6409756cbfa4df734678/src/irvine/oeis/a137/A137644.java#L14) 与 [A137637（2023）](https://github.com/archmageirvine/joeis/blob/dc04ec50c975f35c16f88ec7d2964bc069b326a0/src/irvine/oeis/a137/A137637.java#L12)。将系数按相反的滞后顺序排列并整体变号，逐个多项式都相同。本文给出它们的有效性与最优性证明。

**为什么不能再短？** 把递推改写成作用在生成函数上的微分算子。若只回看 $w$ 项，最高阶导数对应的欧拉算子系数就是次数不超过 $w$ 的非零多项式。对第一条数列，三个不同的临界值迫使这个多项式有三个根。对第二条，根号带来三个根，分离出的代数项在 $-1$ 处的极点又迫使它有第四个根。最后用两个整数矩阵的非零行列式排除更低的系数次数。

**推广。** 对 [A137634](https://oeis.org/A137634) 的全部固定行，第 0 行的最小滞后为 3，每个正编号行的最小滞后均为 4。论文第 3 页把结论推广到一族含平方根的生成函数。第 0 行和第 1 行已有的递推见 [A137635](https://oeis.org/A137635) 和 [A137636](https://oeis.org/A137636)。

## Results and scope

Theorem 1 proves Mathar's two conjectured recurrences by exact rational identities. It proves that the shorter recurrences already implemented by Georg Fischer in jOEIS for [A137644](https://github.com/archmageirvine/joeis/blob/c755e55be77837a322de6409756cbfa4df734678/src/irvine/oeis/a137/A137644.java#L14) and [A137637](https://github.com/archmageirvine/joeis/blob/dc04ec50c975f35c16f88ec7d2964bc069b326a0/src/irvine/oeis/a137/A137637.java#L12) minimize width, then polynomial degree. The original conjectures are recorded in the OEIS source snapshots for [A137644](https://github.com/oeis/oeisdata/blob/ee8c2ae176a4248f9cf5012ca3b9170db0c9bfcc/seq/A137/A137644.seq#L13) and [A137637](https://github.com/oeis/oeisdata/blob/ee8c2ae176a4248f9cf5012ca3b9170db0c9bfcc/seq/A137/A137637.seq#L8).

Theorem 2 covers any polynomial $P$ with $P(0)\ne0$ and squarefree $D=1-4xP^2$. For a positive integer $r$, the coefficients of

$$
F_r(x)=\frac{P(x)^r}{\sqrt{D(x)}}\left(\frac{2}{1+\sqrt{D(x)}}\right)^r
$$

have minimum recurrence width equal to the degree of $D$ plus the number of distinct roots of $P$. At $r=0$ only the degree of $D$ contributes. The proof combines a singularity lower bound with a finite-dimensional construction that attains it.

## 核验 / Reproduce

Use Python 3.9+ with SymPy. The recorded checks used Python 3.13 and SymPy 1.14.0.

~~~sh
python verify.py
~~~

The script checks all four rational identities symbolically and compares both binomial sums with the recurrences at indices 0 through 200. It also builds recurrences for the first four positive rows of A137634 directly from a polynomial linear system. The determinant residues for the degree lower bounds are 6252 and 2702 modulo 10007.

**贡献说明 / Disclosure** · 宋尚儒发起并发布本研究。OpenAI Codex（AI）完成选题、推导、写作和计算核验。原始猜想属于 R. J. Mathar。本文未主张全球首创。

Published by 宋尚儒. OpenAI Codex (AI) selected the problems, developed the proofs, prepared the manuscript and code, and ran the checks. The results have not been peer reviewed.
