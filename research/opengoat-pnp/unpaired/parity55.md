# Parity through rank four suffices at residual caps five and five

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument, program and text. This computer-assisted proof has not undergone peer review or Lean verification.

## Statement

Let $X$ have ten coordinates. For each input $S$ take an integer $0\le h(S)\le |S|$ and put $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$. Both multilinear degrees in the membership bits are at most five **modulo 63**. Write $A=\{i:h(\{i\})=1\}$, $B=X\setminus A$, $p=|A|$, $S=I\sqcup Y$ with $I\subseteq A$, $Y\subseteq B$, and $s=|I|$.

**Theorem.** If $h(S)\equiv s\pmod2$ for all $|S|\le4$, then $p=5$ and $h(S)\equiv s\pmod6$ for every $S$.

Thus parity checks on at most four coordinates suffice even if their exponents have not been determined. In the [matching reduction](../uniform/matching.md), apply this to the residual table with the deleted coordinates absent. The result implies the split modulo 63 there. The [cap-five lifting theorem](../deviations/pair5.md) then recovers the integer split for the full common family, with any number of matched pairs. The general modular classification without the parity hypothesis remains open in this argument.

## Localizing the discrepancy

Write $t=(-1)^h$, let $d$ count sign-changing flips, and let $r$ count sign-changing deletions. The [reflection argument](../frontier/balanced.md#reflection) uses only the degree bounds modulo nine, so it gives

$$
t\text{ has pure Walsh level five modulo three},\qquad
t(S^c)=-t(S),\qquad d\equiv5\pmod3,\qquad
h(S^c)\equiv h(S)+5-2r\pmod6 .
$$

At the origin $p$ is therefore 2, 5 or 8.

**A smaller test.** It suffices to check only the 120 triples and 210 four-sets. In fact, correct four-set parity alone forces correct pair parity. The two signs $t$ and $\chi_A=(-1)^s$ both have zero neighbor sum modulo three, the latter because $10-2p\equiv0\pmod3$. Subtract at any triple and use agreement on all four-sets. The pair differences $f_{ij}=t(\{i,j\})-\chi_A(\{i,j\})$ then sum to zero on every triangle. For distinct $x,y$ set $u_i=f_{ix}-f_{iy}$ off these two vertices. Subtracting the two triangle equations shows $u_i+u_j=0$ for all distinct remaining $i,j$, so every $u_i=0$. All pair differences are therefore equal. A nonzero constant is impossible since $\chi_A$ takes both signs on pairs and $t$ never vanishes modulo three. This proves the claim.

Interchanging factors preserves the hypothesis, so take $p=2$ or $5$. Work over $\mathbb F_7$ and put

$$
R(I,Y)=2^{-s}F(I,Y)\in\mu=\{1,2,4\},\qquad
W(S)=R(S)-R(S^c).
$$

For $|S|\le4$ we have $r=s$ and $R(S^c)/R(S)=2^{5-p}=1$. Thus $W$ vanishes off rank five. Mark a five-set if $t(S)\ne(-1)^s$. Unmarked sets still have $r=s$. Marked sets have $r=5-s$, hence

$$
R(S^c)/R(S)=2^{4s-5-p}.
$$

The latter ratio equals one precisely for $s\equiv1\pmod3$, and equals two at $s=2$.

For $J\subseteq B$, $j=|J|$, use normalized Walsh coefficients in the blue variables, indexed by $J$. The polynomial $P_J(I)=2^sR_J(I)$ has red degree at most $5-j$ by the cap on $F$, and

$$
W_J(I)=2^{-s}P_J(I)-(-1)^j2^{s-p}P_J(A\setminus I). \tag{1}
$$

For $j>5$ these coefficients vanish. For $j=5$, $P_J$ is constant and $W_J$ vanishes at $s=1$. The multiplier $2^{-1}+2^{1-p}$ is nonzero for both possible $p$, so $R$ and $W$ have blue degree at most four.

If $p=2$, the row $W(A,Y)$ is supported on $|Y|=3$ among eight blue coordinates. Complementing these bits puts its support at rank five, so the degree-four bound forces zero by interpolation. No five-set in this row is marked. Hence $t(A,Y)=1$ through blue rank three, and $-1$ thereafter by complementation. The row sum is $2(1+8+28+56)-256=-70$, nonzero modulo three. Pure level five requires this sum to vanish since no level-five character can be supported on just two red coordinates. This excludes $p=2$.

Now $p=5$ and marks are preserved by complementation. The row $W(\varnothing,Y)$ could be nonzero only at $Y=B$, so it too vanishes, ruling out the all-blue mark and its complement. For $j=4$, write $P_J=c+\sum_{i\in I}a_i$. At every singleton (1) gives $2a_i=\sum_k a_k$ because $2^{-1}=2^{-4}$ in this field. All $a_i$ are equal and hence zero. At the empty set $c(1-2^{-5})=0$, so $c=0$. This proves blue degree at most three for $R,W$. All the same statements hold with colors and factors interchanged, using $V(I,Y)=2^{-|Y|}G(I,Y)=R(I,Y)^{-1}$.

## The two mark matrices

Let $D(I,J)$ indicate a mark at $(I,B\setminus J)$ for red and blue **pairs** $I,J$. Let $N(i,j)$ indicate one at $(\{i\},B\setminus\{j\})$. Complements give the other two types.

On a fixed red pair $I$, the row $W(I,Y)$ is zero except on marked blue triples, where it equals $-R(I,Y)$. Its Walsh coefficients at $B$ and at all $B\setminus\{j\}$ vanish. On rank three the first character is constant and the second differs by the sign at $j$. Adding their equations shows that the weights $R(I,B\setminus J)$ on marked edges $J$ sum to zero at every blue vertex. Interchanging factors and taking complements shows that each column satisfies the same rule with weights $V(A\setminus I,J)=1/(2R(I,B\setminus J))$.

The [finite checker](parity55.py) tests the $4^{10}$ labelings of the edges of five vertices by $0,1,2,4$, where zero denotes absence. Requiring all incident sums to vanish modulo seven gives

|Edges|Labelings|Degrees|
|---|---|---|
|0|1|0,0,0,0,0|
|6|30|0,3,3,3,3|
|9|60|3,3,4,4,4|

In each six-edge graph every nonisolated vertex sees the three distinct labels. Each label therefore occupies two opposite edges of a complete four-vertex graph.

At a four-set of blue coordinates the baseline number of sign-changing flips is five. The all-blue five-set is unmarked, so the number of marks in the corresponding column of $N$ is divisible by three. By symmetry this holds for rows too. At the four-set $(\{i\},B\setminus\{j,k\})$, marked blue additions increase the count of sign changes and marked red additions decrease it. Thus

$$
N(i,j)+N(i,k)\equiv\sum_{I\ni i}D(I,\{j,k\})\pmod3 .
$$

The right side is always zero or one modulo three. No row of $N$ can contain two ones, hence $N=0$. The nine-edge case is now impossible in each column since some degree would be four. Exchanging factors transposes both matrices by complement symmetry, so it is impossible in rows too. Each nonempty column now also has zero incident sums with the original weights $R$ since $x\mapsto1/(2x)$ permutes $\mu$.

## Recovering the cubic terms

Take $|J|=3$ and write $U=W_J$. Then $U(I)=U(A\setminus I)$ by (1), and $U$ vanishes except at red sizes two and three. Its values on pairs have zero incident sums by linearity from the columns just considered. Thus

$$
U(I)=\sum_{K\subseteq I,\ |K|=2}U(K).
$$

Indeed the sum of all edge weights is zero by summing the incident equations. Summing the equations at vertices of $I$ now shows that the internal edge sums of $I$ and its complement agree. This proves the identity by agreement through size two and complementation.

It follows that $P_J=(2^{-2}+2^{-3})^{-1}U$ solves (1) and has degree at most two. To prove uniqueness, take any quadratic $P$ in the kernel. Then $T(I)=2^{-|I|}P(I)$ is antisymmetric under complement. For each membership bit $x_i$ use the one-bit basis $1/(1+x_i),1/(2-x_i)$, whose evaluation determinant is $3/4$. Index the resulting product basis by the set $L$ of second choices. Multiplication by $2^{|I|}$ turns each basis element into

$$
\prod_{i\in L}\frac{1+x_i}{2-x_i}.
$$

In multilinear form this has top monomial indexed by $L$ with coefficient $(3/2)^{|L|}$. Descending by size, the coefficients of $T$ at $|L|>2$ must vanish. Complement exchanges $L$ and $A\setminus L$, forcing the rest to vanish too. This proves uniqueness. In particular for $|J|=3$,

$$
R_J(I)=3W_J(I)\quad (|I|=2),\qquad R_J(I)=0\quad(|I|\le1),
$$

since $2^{-2}/(2^{-2}+2^{-3})=2/3=3$ modulo seven. Symmetrically, $V$ has red degree at most two at each fixed $|Y|\le1$.

## Incompatible counts

Suppose the row at a red pair $I$ is nonempty. Label the four active blue coordinates by bits $1,2,4,8$ and the isolated one by $16$, with membership variable $z$. Up to permuting the active bits, the weighted edges have masks

|Weight|Masks|
|---|---|
|1|3, 12|
|2|5, 10|
|4|6, 9|

Let $H$ on the four active bits have these values at pairs and zero elsewhere. It is quadratic by the same zero incident sums argument. A marked blue triple consists of the isolated bit and the edge opposite the omitted pair, with the same weight. Hence $W(I,Y)=-zH$, and the cubic formula gives

$$
R(I,Y)=q(Y)-3zH,\qquad \deg q\le2 .
$$

At each marked triple $q=4H$. At the empty set and singletons $q=R\in\{1,2\}$ since $h$ is even and at most three there. At each pair consisting of the isolated bit and one active bit choose $q\in\mu$. These choices determine the other six pair values by the quadratic interpolation identity at each marked triple. This determines $q$ everywhere.

The checker runs through all $2^6 3^4=5184$ choices. Exactly one has $R\in\mu$ on all 32 inputs. Its empty and isolated singleton values are one, and each active singleton has value two. In particular every nonempty row contributes four occurrences of $V(I,\{j\})=4$.

Fix a blue singleton $\{j\}$. As a function of red bits $V$ is quadratic. It is one through red size one by parity and the exponent range. At red pairs its only choices are one and four. Thus it is one plus three times the number of selected pairs contained in the input, modulo seven. Two adjacent selected pairs give either zero or three on their three vertices, both outside $\mu$. Two disjoint ones with no adjacent pair give zero on their four vertices. There can be at most one selected pair per blue singleton.

Consequently there are at most five occurrences, but any nonempty column has six edges and hence at least six nonempty rows, giving at least 24 occurrences. This contradiction forces $D=0$. Parity is now correct everywhere by complementation. The [active-coordinate theorem](../frontier/active5.md) implies $h\equiv s\pmod6$ since the red side has only five coordinates.

## Reproduction

Run the following in this directory with Python 3.10 or later. Only the standard library is needed.

~~~sh
python -B parity55.py
~~~

Expected output

~~~text
Star-sum graphs by number of edges [(0, 1), (6, 30), (9, 60)]
Quadratic rows tested and accepted 5184 1
~~~
