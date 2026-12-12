# Exact sizes of binary non-overlapping codes of lengths 35 to 40

**宋尚儒** · 13 December 2026 (UTC+8) · Computer-assisted research note

[Upper-bound verifier](verify.cpp) · [Arithmetic check](bounds.py) · [Search counts](results.txt) · [Length 35 generator](generate.py) · [Leaps in Bounds submission](https://github.com/daniel-munro/leaps-in-bounds/pull/498)

## 结论

从所有等长的二进制串中选取尽可能多的码字，要求任何码字的非空真前缀都不能是任何码字的后缀，包括它自己。下表给出计算所得的六个精确最大值。构造保证可以达到这些数，程序通过有证明的上界排除所有更大的可能。

长度 35 的构造比[原表](https://leapsinbounds.org/constants/binary-nonoverlapping-code-35/)多 **537,442** 个码字。向该项目递交的证书仅申请验证这个下界。六项最优性证明均为本文的计算结果，尚未经同行评审或 Lean 形式化验证。

| Length $n$ | Maximum $S(n)$ | Extra left length $h$ | Interval nodes | Deepest split tested |
|---:|---:|---:|---:|---:|
| 35 | 201,599,427 | 7 | 1,534,441 | 13 |
| 36 | 390,756,098 | 7 | 3,565,437 | 14 |
| 37 | 757,394,656 | 7 | 9,680,244 | 14 |
| 38 | 1,470,237,509 | 6 | 38,527,054 | 15 |
| 39 | 2,863,863,696 | 6 | 112,895,730 | 15 |
| 40 | 5,578,496,817 | 6 | 304,484,795 | 16 |

## 1. Problem and earlier work

A code is a subset of the binary words of length $n$. No nonempty proper prefix of a codeword may equal a suffix of a codeword, including the same word. Write $S(n)$ for the largest cardinality. No restriction on the form of the code is imposed.

The [integer split theorem of Stanovnik, Moškon and Mraz](https://arxiv.org/abs/2307.12593) (Theorems 3 and 6 and Propositions 7 and 10) reduces this problem to counts. See also [Blackburn, Theorem 6](https://arxiv.org/abs/2611.21913) for the upper-bound direction. Stanovnik and coauthors reported binary optima through 29. [Govindest's release v1.3.0](https://github.com/Govindest/nonoverlap-30/releases/tag/v1.3.0) and the [project's search notes](https://github.com/daniel-munro/leaps-in-bounds/blob/23affb42e8931919f3fd8fb55c8f5c6eae10157e/notes/binary-nonoverlapping-code.md) document exact searches through 34. The earlier results are not used as assumptions in this computation.

At length 35 the baseline was [201,061,985](https://github.com/daniel-munro/leaps-in-bounds/blob/23affb42e8931919f3fd8fb55c8f5c6eae10157e/certificates/binary-nonoverlapping-code/binary-nonoverlapping-code-35-lower-201061985.yml) to [306,044,776](https://github.com/daniel-munro/leaps-in-bounds/blob/23affb42e8931919f3fd8fb55c8f5c6eae10157e/certificates/binary-nonoverlapping-code/binary-nonoverlapping-code-35-upper-306044776.yml). That table stopped at 35. The other five lengths are extensions of the computation. A search of public papers, code and problem records found no earlier exact values for these six lengths. Earlier or simultaneous work may exist.

## 2. Construction and counting

Begin with left class $\{0\}$ and right class $\{1\}$ at length one. At length $i$ form all concatenations of a left word of length $j$ with a right word of length $i-j$, for $1\le j<i$. Their union is disjoint by the split theorem. Partition this union into two classes at each level below $n$. The entire union at level $n$ is the code. If $\ell_i,r_i$ are the class sizes, the theorem gives precisely the optimization

$$
\ell_1=r_1=1,\qquad c_i=\sum_{j=1}^{i-1}\ell_j r_{i-j},\qquad
\ell_i+r_i=c_i\quad(2\le i<n),\qquad S(n)=\max c_n.
$$

Every nonnegative integer split is realizable, and a maximum code admits such a representation. Exchanging all left and right counts preserves every total. Since $c_2=1$, it suffices to take $\ell_2=1$.

For each row of the table take the only left words to be

~~~text
h = 7     0   01   011   0111   0001111
h = 6     0   01   011   0111   001111
~~~

Starting from 0, append a 1 at each of lengths 2, 3 and 4. At length 5 the word 01111 goes right. Prepending 0 yields 001111 at length 6. For $h=7$ it goes right so another 0 can be prepended at length 7. In that case 0101111 goes right. All later words go right up to the final code. Thus the lower bound is obtained by setting $\ell_i=1$ exactly for $i\in\{1,2,3,4,h\}$ and using the displayed convolution. The function `construction` evaluates it directly.

## 3. Bounding all completions of a prefix

Here and below all inequalities, maxima and ceilings of formal series are coefficientwise. Work through degree $n$. Let $L,R$ be the two count polynomials through degree $m<n$ with zero constant coefficients. We may replace their coefficients by larger values. Let $A$ be the part of $LR$ in degrees strictly above $m$. Write $U,V$ for the as yet undetermined left and right tails above degree $m$, putting the entire code in $V$ at degree $n$. The convolution implies

$$
T=U+V\ \le\ A+LV+RU+UV.
$$

Define $W$ with constant coefficient one by any one of the following rules, and let $B=AW$.

$$
\begin{aligned}
W &= 1+\max(LW, RW+AW^2),\\
W &= 1+\max(LW+AW^2, RW),\\
W &= 1+\max(LW, RW)+\lceil AW^2/2\rceil.
\end{aligned}
$$

These are triangular definitions since $L,R,A$ have zero constant coefficient. **Each gives $T\le B$.** For the first, multiply the tail inequality by $W$ and subtract $(W-1)T$. The coefficientwise bounds $W-1\ge LW$ and $W-1\ge RW+WB$ give

$$
T\le B+WU(V-B).
$$

Since $WU$ has zero constant coefficient and is nonnegative, the degree-$i$ error term uses only coefficients of $V-B$ below $i$. By induction these are nonpositive, as $V\le T$. This proves the assertion. The second rule exchanges the sides. The third gives

$$
T\le B+\tfrac12 W \big[U(V-B)+V(U-B)\big]
$$

and the same induction applies. In particular $[x^n]B$ bounds the size of every code extending the prefix. It suffices to compute $W$ through degree $n-m-1$ because $A$ has no lower terms than degree $m+1$.

## 4. Exhaustion and arithmetic

At level $m$ the earlier splits are fixed and the total $v=c_m$ is known. For an inclusive interval $a\le\ell_m\le b$, use the upper estimates $L_m=b$ and $R_m=v-a$ simultaneously. The inequality above still holds by nonnegativity, even though the two endpoints may come from different splits.

The verifier starts at $m=2$ with $a=b=v=1$. If any of the three bounds is at most the constructed size, the whole interval is closed. Otherwise a nonsingleton interval is divided into two disjoint integer intervals. For a surviving singleton we know the next total exactly as $A_{m+1}$ and visit every possible split by starting with $[0,A_{m+1}]$. **The program fails if any singleton remains unresolved at the midpoint.** All six runs terminate earlier. No terminal optimization, estimates from the literature or heuristic cutoffs are needed.

Every available word of length $i\ge2$ starts with 0 and ends with 1, so each class size and each interval endpoint is at most $2^{i-2}$. Replace both polynomials by $G$ with these coefficients and $G_1=1$. Use $A_{*}$ from $G^2$ above degree $m$ and $W_{*}=1+GW_{*}+A_{*}W_{*}^2$. This dominates all three rules, since the ceiling of half a nonnegative integer is at most that integer. Partial sums and products are nonnegative. The Python calculation in [bounds.py](bounds.py) finds a maximum majorant including rounding of 76,544,773,939,653,957, below $2^{64}$. The construction itself counts words of length at most 40. Diagnostic counters never determine a pruning decision.

## 5. Replay

Use Python 3 and a C++17 compiler. No external tables or packages are needed.

~~~sh
python bounds.py
c++ -std=c++17 -O3 verify.cpp -o verify
./verify 35 40
~~~

With MSVC use `cl /utf-8 /EHsc /std:c++17 /O2 verify.cpp` and `verify.exe 35 40`. The default run checks 35 alone. Define `CHECK_ARITHMETIC` at compile time to add explicit checks on the polynomial arithmetic. A failure exits nonzero. [results.txt](results.txt) contains node counts by depth for comparison.

For an additional check, [generate.py](generate.py) outputs the length-35 code, one word per line with LF endings. The stream is 7,257,579,372 bytes. Its SHA-256 is `a78bfeb4a3e069633fe58c49b50caecba9cb027567df21d4562ea865ab374bf4`. The numerical routines in the [Leaps in Bounds checker](https://github.com/daniel-munro/leaps-in-bounds/blob/23affb42e8931919f3fd8fb55c8f5c6eae10157e/scripts/certificates/families/nonoverlapping_code.py) found 201,599,427 distinct words and no common prefix and suffix at any length from 1 through 34 in a local check. The generator is optional for the proof.

**Disclosure** · Published at the initiative of 宋尚儒. OpenAI Codex (AI) selected the problem, developed the bound, ran the searches, wrote this note and code, and performed the checks. These are computer-assisted results, pending independent review.
