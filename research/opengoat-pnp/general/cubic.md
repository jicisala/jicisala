# A second proof of the cubic case by a finite check

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed the argument and finite checker. This note uses the [reflection lemma and eight-dimensional theorem](README.md). It has not undergone peer review or formal verification.

See also the [direct proof](direct.md), which uses no enumeration.

**Theorem.** Suppose $F,G$ are positive integer functions on subsets of an $n$-element set $X$, with $n\ge3$, $FG=2^{|S|}$ pointwise, $\deg F\le3$ and $\deg G\le n-3$. There is a three-element set $A$ such that $F(S)=2^{|S\cap A|}$ for every $S$.

## 1. A uniform bound

Write $h=\log_2 F$. We claim $h\le6$. Otherwise choose an inclusion-minimal $T$ with $h(T)\ge7$. Then $m=|T|\ge7$. Let $P(j)$ be the average of $F$ on the $j$-subsets of $T$. This is a polynomial of degree at most three, since a monomial on $d$ coordinates of $T$ averages to $\binom jd/\binom md$. We have $P(0)=1$, $P(1)\le2$ and $1\le P(j)\le64$ for $j<m$.

Put $l=\lfloor(m-1)/2\rfloor$. Interpolate $P-1$ at $0,1,l,m-1$ and evaluate at $m$. The term at zero vanishes and the coefficient at $l$ is negative. The other two coefficients, in order, are

$$
\frac{m(m-l)}{(l-1)(m-2)}\le\frac72,\qquad
\frac{m(m-l)}{(m-2)(m-1-l)}\le\frac{28}{15}.
$$

Indeed $m/(m-2)\le7/5$, $(m-l)/(l-1)\le5/2$ and $m-1-l\ge3$. It follows that $P(m)\le1+7/2+(28/15)63<128$, a contradiction. The reflection lemma at the empty set now gives $h(X)=3$.

## 2. A local test

Assume $n>8$ and fix any eight-element $Y\subset X$. On subsets of $Y$ consider

$$
F(S)=2^{h(S)},\qquad R(S)=2^{h(S)}+2^{h(X\setminus S)}.
$$

The complement is taken in the entire original cube. The first table has degree at most three and the second at most two, since the cubic level cancels. At the empty set these values are 1 and 9.

The portable [checker](cubic.cpp) enumerates a superset of all possible pairs of local tables. It relabels the doubled singletons first and tries their number $p=0,\ldots,8$. At each nonempty mask $S$ in increasing order it chooses every $x=h(S)$ in $0,\ldots,\min(6,|S|)$ consistent with those singletons. The parity changes along edges to the immediate submasks give $r(S)$. The reflection lemma allows only

$$
y=h(X\setminus S)\in\{0,\ldots,6\},\qquad y\equiv x+3-2r(S)\pmod6 .
$$

It tries every such $y$. The coefficients of $F$ and $R$ at $S$ equal $2^x$ and $2^x+2^y$, respectively, minus the sums of their own already determined proper-submask coefficients. A nonzero coefficient above the respective cap rejects the branch. At each leaf the program counts the union of all masks with nonzero coefficients of $F$. The [recorded output](cubic-results.txt) gives the following maxima.

| Doubled singletons | Leaves | Maximum relevant variables |
|---:|---:|---:|
| 0 | 477 | 3 |
| 1 | 2955 | 4 |
| 2 | 2478 | 5 |
| 3 | 113 | 4 |
| 4 through 8 | 0 | — |

Compile with a C++17 compiler using 32-bit or wider integers, for instance with `g++ -O2 -std=c++17 cubic.cpp -o cubic`, then run the resulting program. The coefficient recursion uses at most 255 terms, each bounded by $2^8\cdot128$. The program exits unsuccessfully on a violation of the bounds used below.

## 3. Returning to the whole cube

Every restriction just examined has at most five relevant variables. If $F$ globally had at least six, take nonzero monomials successively until their union first reaches size six or more. Each has at most three variables, so the union has size at most eight. Extend it to an eight-element set $Y$. Restricting all outside variables to zero preserves those monomials, giving at least six relevant variables on $Y$, which contradicts the check.

In particular some coordinate is irrelevant to $F$. For such a coordinate $i$, the product identity forces $G=(1+x_i)G_0$ where $G_0$ is the restriction at zero. Its degree drops by exactly one on deletion. Thus the complementary caps persist. Repeat until the dimension is eight and apply the [finite theorem](README.md). Restoring the deleted variables leaves $F$ unchanged. This proves the claim.
