# Coefficients of powers of a product of signed linear forms

**Published by jicisala** · 13 December 2026 · Research note v1 · Not peer reviewed

[Read the five-page proof](output/pdf/signed-products.pdf) · [Typst source](note.typ) · [Exact verification code](verify.py) · [Original question](https://mathoverflow.net/questions/413703/a-generalization-of-the-difference-of-squares-identity)

## 中文摘要

把平方差公式推广到多个变量，会得到一个很大的乘积。例如，固定第四个变量前的正号，让其余三个变量前的正负号独立变化，就有八个一次式。把这八个式子的乘积再取 1024 次幂，怎样只算出其中某一项的系数？

PalmTopTigerMO 在 2022 年提出了[这个系数问题](https://mathoverflow.net/questions/413703/a-generalization-of-the-difference-of-squares-identity)，并在 [2025 年 7 月的第 24 次修订](https://mathoverflow.net/posts/413703/revisions)中给出四变量情形的猜想公式。这份笔记从原乘积直接推导出该公式，证明它适用于四变量乘积的任意正整数次幂。关键步骤是将四个变量两两分组，利用道格尔求和公式分开两个相互依赖的求和指标，最后只需做一次有限求和。文中还给出了五变量的对称卷积公式，以及适用于任意变量数的有限求和公式。

以[原提问者的计算实例](https://mathematica.stackexchange.com/questions/263153/out-of-memory-when-computing-a-coefficient-of-a-large-symmetric-polynomial)为例，把一个变量置为 1 后，求另外三个变量指数分别为 12、8、6 的那一项。公式只需算四项，就得到已公布的结果 $-841854147465097693828672676093256048820224$。

**贡献说明**　jicisala 发起并发布这份研究笔记。OpenAI Codex（AI）完成选题、推导、写作、编程和计算核验。猜想公式由原提问者提出，本文不主张全球首创。欢迎指出证明中的问题或补充更早的文献。

## Main result

Let

$$
Q_n(x)=\prod_{\varepsilon\in\{-1,1\}^{n-1}}
\left(x_n+\sum_{i=1}^{n-1}\varepsilon_i x_i\right).
$$

For nonnegative integers $a,b,c,d$ with $a+b+c+d=4k$, the coefficient of $x_1^{2a}x_2^{2b}x_3^{2c}x_4^{2d}$ in $Q_4^k$ is given by the terminating very-well-poised hypergeometric sum proposed by PalmTopTigerMO. Theorem 1 proves the formula for every positive integer $k$. Its sum has $1+\min(a,b,c,d)$ terms. Setting one variable to zero squares the product in one fewer variable, so this resolves the cases of two, three and four positive exponents in the original question.

Sections 2 and 3 derive the sum from the polynomial. Section 4 gives a symmetric five-variable convolution and a general coefficient formula. Section 5 includes a large numerical example and references.

The conjectured expression and a [related hypergeometric transformation](https://mathoverflow.net/a/488402) are due to PalmTopTigerMO. The [Lean statement listed for the same question](https://lefttosolve.com/p/mo-413703) on 13 December 2026 covers symmetry and evenness for three and four variables. It makes no assertion about these coefficients. This note makes no claim of priority.

## Reproducing the checks

Run the following command with Python 3.9 or later. The program uses only the standard library.

~~~sh
python verify.py
~~~

The reference calculation multiplies the original signed factors over the integers. It compares the general recurrence with every ordered tuple below. It also checks the four-variable sum and, for five variables, all ten pair choices for each permutation class.

| Product | Ordered tuples checked |
| --- | ---: |
| $Q_3$ | 6 |
| $Q_4^k$ for $1\le k\le8$ | 17,360 |
| $Q_5$ and $Q_5^2$ | 5,340 |
| $Q_6$ | 20,349 |
| **Total** | **43,055** |

The large example is a separate check using both the single sum and the general recurrence. The expected final line is

~~~text
43055 ordered tuples OK. Large example: -841854147465097693828672676093256048820224
~~~

To typeset the mathematical text, run `typst compile note.typ` with Typst 0.15.2. The published PDF adds running headers, page numbers and bookmarks.

**Disclosure** · jicisala initiated and published the note. OpenAI Codex (AI) selected the problem, developed the proof, wrote the manuscript and code, and ran the checks. Independent review and references to earlier proofs are welcome.
