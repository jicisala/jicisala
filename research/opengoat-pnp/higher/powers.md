# From small inputs to a fixed split

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ have $a+b$ elements. At each subset $S$ take an integer $0\le h(S)\le |S|$. Assume the multilinear degrees of $F=2^h$ and $G=2^{|S|-h}$ in membership indicators are at most $a$ and $b$ over the integers. Write $A$ for the red vertices where the singleton exponent is one, $B=X\setminus A$, $p=|A|$ and $i(S)=|S\cap A|$.

**Theorem.** For $5\le a\le15$ or $a=17$, and arbitrary $b$, it suffices to know
$$
 h(S)=i(S)\quad\text{for }|S|<a.
$$
Then $p=a$ and the equality holds everywhere. No additional hypothesis on complementary inputs is needed. Cap twelve uses a finite search with OR-Tools CP-SAT. The other cases use elementary arguments and small arithmetic tables. See also the [shorter quintic proof](fourpoint.md) and the [sparser quintic test](single.md).

## 1. Interpolation

By the [red vertex bound](fourpoint.md#a-bound-on-red-vertices), $p\le a+1$. We use the [reflection and adjacency laws](../general/README.md#1-proof-of-the-reflection-lemma). Write $S^c=X\setminus S$ and let $r(S)$ count deletions changing the parity of $h$. Then
$$
 h(S^c)\equiv h(S)+a-2r(S)\pmod6,\qquad p\equiv a\pmod3,
$$
and $t=(-1)^h$ modulo three has only Walsh level $a$. In particular $p\le a$. Put $\epsilon=(-1)^a$. The difference
$$
 D=F-2^i=\sum_{|K|=a} d_K x_K,\qquad d_K=2^{h(K)}-2^{i(K)}
$$
is homogeneous in membership variables since it vanishes below rank $a$. Also
$$
 F(S)-\epsilon F(S^c)\equiv 2^{i(S)}-\epsilon 2^{a-i(S)}\pmod{63}. \tag{1}
$$
Indeed both sides have degree at most $a-1$. On the left complementation cancels the top terms. On the right either $p<a$ or the same cancellation applies. For $|S|<a$ we have $r(S)=i(S)$, proving (1) there since $2^6\equiv1$ modulo 63. Interpolation gives (1) everywhere.

When $p<a$, it is impossible for all $d_K$ with $i(K)=0$ to vanish modulo 63. Otherwise on the blue cube $t=1$ modulo three. But setting all red bits to zero leaves only Walsh levels at least $a-p>0$.

## 2. The case of no red vertices

In our range only $a=6,9,12,15$ allow $p=0$. Call $K$ an edge if $d_K\ne0$. Then $d_K=2^{h(K)}-1$ is positive and odd. The edges intersect pairwise. Indeed $F$ is even on every superset of an edge $K$ by positivity of all contributions and the power condition. So the restriction with $K$ present has all coefficients even. At a disjoint edge $L$ its coefficient would be $d_L$ by degree, impossible. Consequently $F(K^c)=1$ for every edge.

For $a=6,12$, (1) gives $F(K)\equiv1$ modulo 63, already impossible by Section 1. For $a=9,15$, (1) gives $F(K)\equiv8$ modulo 63, so $h(K)\equiv3$ modulo six. Every set containing $q>0$ edges has value divisible by eight, and this value is $1-q$ modulo eight. Thus $q\equiv1\pmod8$. Also $F=1+7q$ modulo 63, so $q\equiv0,1\pmod9$ by the unordered-pair rule at the start of Section 3.

Every $(a-1)$-set belongs to a multiple of three edges. To see this, reduce $F$ modulo three, obtaining $t$. Each edge has coefficient one there. Substitution of $x_j=(1-\chi_j)/2$ with $\chi_j(S)=(-1)^{x_j(S)}$ gives the Walsh coefficient of an $(a-1)$-set as a fixed nonzero multiplier times the count of containing edges. This coefficient vanishes.

Choose an edge. Deleting one vertex gives an $(a-1)$-set with at least two other extensions. Together these three edges use $N=a+2$ vertices. On that set draw a graph whose edges are complements within the set of the contained $a$-edges. Each degree counts edges on an $(a+1)$-set, so it is zero, one or nine. At least two vertices have degree nine since two distinct $(a+1)$-sets contain the chosen edge and another edge. If $z$ vertices have degree nine, the number of edges to lower-degree vertices gives $z(10-z)\le N-z$, excluding $2\le z\le9$ for both $N=11,17$. The value $z=N$ is impossible by parity. Thus $45\le q\le(9(N-1)+1)/2\le72.5$. No integer in this interval is one modulo eight and zero or one modulo nine. This proves the exclusion.

## 3. Odd first cap

A sum of two powers with exponents from zero to five determines their unordered pair modulo 63. All sums are between 2 and 64, and the binary expansion determines the pair even in the equal case. Thus (1) says that $h(S)$ is congruent to $i(S)$ or $a-i(S)$ modulo six. The two have opposite parity. Call the second outcome a flip and put $c_i=2^{a-i}-2^i$.

For an $a$-set of flipped type $i<p$, adjoin one red vertex. In the resulting set with $r=i+1$ reds let $u,v$ count flipped red and blue deletions respectively. Homogeneity of $D$ requires
$$
 u c_i+v c_r\in\{0,c_r\}\pmod{63},\qquad
 1\le u\le r,\quad 0\le v\le a+1-r. \tag{2}
$$
If type $r$ has already been excluded then $v=0$. At $X$, (1) also requires $2^p+2^{a-p}\equiv1+2^a\pmod{63}$. The table gives all positive $p$ passing that test and the congruence modulo three, and the surviving types from (2) descending from $p$. Type $p$ is initially allowed. The [short arithmetic check](oddtypes.py) reproduces the table.

| $a$ | $p$ | Possible flipped types |
|---|---|---|
|5|5|5|
|7|1|0, 1|
|7|7|6, 7|
|9|3, 6, 9|only $p$ in each case|
|11|5|5|
|11|11|10, 11|
|13|1|0, 1|
|13|7|6, 7|
|13|13|8, 11, 12, 13|
|15|3, 6|only $p$ in each case|
|15|9|6, 7, 8, 9|
|15|12|6, 7, 8, 9, 12|
|15|15|6, 7, 8, 9, 12, 15|
|17|5|5|
|17|11|5, 6, 7, 8, 9, 10, 11|
|17|17|5, 6, 7, 8, 9, 10, 13, 16, 17|

When $p=a$ and $a<15$, every surviving type exceeds $a/2$. But then $D(S^c)\equiv-D(S)$ by (1), so a flipped $a$-set needs a disjoint flipped $a$-set. This is impossible. When $1<p<a$ type zero is absent, contradicting Section 1.

If $p=1$, a blue set contains zero or one flipped $a$-sets modulo 63 by (2)'s underlying sum formula for $D$, since $c_0\equiv1$. There is at most one such flipped set in total. Otherwise choose an inclusion-minimal union $W$ of two. The complements in $W$ of all $q$ flipped $a$-sets in $W$ are pairwise disjoint, so $2\le q\le |W|/(|W|-a)\le a+1<63$. This violates the count congruence. A unique flipped set $J$ would give $t=1+x_J$ modulo three on the blue cube. Its nonzero level-one coefficient is impossible because $a-p>1$.

### The extra incidence test at fifteen

Let $p=a=15$. At $r=9$ the only pairs $(u,v)$ in (2), now also allowing $u=0$, are $(0,0),(0,1),(7,7)$. At $r=10$ we must have $u=0$ or $9$. Suppose a flipped type-eight set exists. Add a red vertex. The resulting nine reds $R$ and seven blues $T$ have $(u,v)=(7,7)$. Add another red vertex to obtain a ten-set $U$ of reds. Form a zero-one array on the ten nine-subsets of $U$ and seven six-subsets of $T$, recording whether their union is flipped.

One row is all ones, so each column has nine ones by the $r=10$ test. The total is 63. Each row has zero, one or seven ones by the $r=9$ test. Consequently exactly nine rows have seven ones and the last has none. The sum of $u$ over these ten rows is therefore 63. But this counts every flipped type-eight set with blue part $T$ and red part in $U$ twice. This contradiction excludes type eight. The descending test then excludes types seven and six, leaving only types greater than half. Complementation finishes the odd case modulo 63.

### The extra incidence test at seventeen

Let $p=a=17$. If flips exist at rank 17, their least red count $i$ is at most eight by complementation. Thus $5\le i\le8$. Fix the red part $I$ of one such flip and put $m=17-i$. On that row homogeneity gives
$ D(I\cup T)\equiv c_i N(T)\pmod{63} $
where $N(T)$ counts the flipped blue $m$-sets inside $T$ at $I$. For $i=5,6,8$ the coefficient $c_i$ is a unit modulo 63. Thus $N(T)\equiv0,1\pmod{63}$. The same minimal-union argument as for $p=1$ gives a unique flipped $J$. Then modulo 63
$ G(I\cup T)-2^{|T|}\equiv 2^{|T|}(2^{2i-17}-1){\bf1}_{J\subseteq T}. $
Its full blue coefficient is nonzero, whereas the row at the empty red input is standard modulo 63. This contradicts $\deg G\le b$.

It remains to consider $i=7$. Fix the blue part $J$ of such a flip. For $R\subseteq A$ let $M(R)$ count red seven-sets in $R$ flipped at $J$. The coefficient of $x_J$ in $D(R\cup T)$ as a polynomial in blue is $c_7 M(R)$ modulo 63. No higher blue degree survives modulo 63 by minimality. Comparing this coefficient on both sides of $D(S)\equiv-D(S^c)$, with $|J|=10$ and $\gcd(c_7,63)=7$, gives
$ M(R)\equiv-M(A\setminus R)\pmod9. $
For any red eight-set, (2) with $r=8$ allows $u=0,7$ only, so $M$ is zero or seven there. On a red nine-set form the graph whose edges are complements of the counted seven-sets. Its degrees are zero or seven. If it is nonempty the number of nonisolated vertices is at least eight and even, so it is eight and there are 28 edges. Hence on any red ten-set $R$, summing over its nine-subsets gives $3M(R)=28q$, $0\le q\le10$. Thus $M(R)$ is one of $0,28,56,84$. Only zero meets the congruence $M(R)\equiv0,-1\pmod9$ from the complementary seven-set. This contradicts the existence of the chosen flip.

## 4. Even first cap

A nonzero difference of two powers of two with exponents zero through five determines the ordered pair modulo 63. Indeed the difference lies in $[-31,31]$ and its sign and exact two-adic valuation recover the smaller exponent and the order. Hence $D(S)$ vanishes modulo 63 unless $a-2i(S)\equiv0\pmod6$. Call the latter red counts ambiguous.

If $0<p<a$, Section 1 requires zero to be ambiguous. Adjoin a red vertex to any blue $a$-set. The larger set and every blue deletion have nonambiguous count one. Homogeneity forces the original coefficient to vanish modulo 63 too. Thus $p=a$ and $D(S^c)\equiv D(S)$.

For an ambiguous $i<a/2$, fix a blue $(a-i)$-set $J$. Write $z_I=2^{-i}d_{I\cup J}$ modulo 63 for red $i$-sets $I$. These residues are in $\{0,1,3,7,15,31\}$. For every red $(i+1)$-set $U$,
$$
 \sum_{I\subset U,\ |I|=i}z_I=0\pmod{63}. \tag{3}
$$
Indeed $U\cup J$ and all its blue deletions are nonambiguous. Here $0\le i\le4$, since the largest ambiguous count strictly below $a/2$ is $a/2-3$. Modulo seven the equations force all $z_I$ to vanish. To verify this, restrict to any $2i+1$ red vertices. The sum over $i$-sets disjoint from a specified $i$-set is zero. Descend to smaller specified sets by summing over their one-element extensions, dividing at size $s$ by $i+1-s$. Inclusion-exclusion now gives the sum over $i$-sets containing any fixed $i$-set, as claimed. Thus the residues are zero or seven. Since $7(i+1)<63$, (3) gives only zero.

All lower types now vanish modulo 63. So do all higher types since their complements have fewer than $a/2$ red vertices. Write $m=a/2$. For a red $m$-set $I$, the polynomial $D(I\cup T)$ in the blue bits is homogeneous of degree $m$ modulo 63. Comparing the coefficient of a blue $m$-set $J$ on both sides of $D(I\cup T)\equiv D((A\setminus I)\cup(B\setminus T))$ gives
$$
 d_{I\cup J}\equiv(-1)^m d_{(A\setminus I)\cup J}\pmod{63}.
$$
When $m$ is odd only zero is possible. Two normalized residues from the list above sum to at most 62. This finishes caps six, ten and fourteen modulo 63. The central cases $m=4,6$ use [an additional argument](central.md).

## 5. Recovering the integer values

Apply the [integer recovery lemma](lift.md) to all the red counts in increasing order. Sections 1–4 have established its hypotheses for all the listed caps except eight and twelve. For these two, the same lemma first handles counts below $a/2$, as used in the [central proof](central.md). This completes the theorem.
