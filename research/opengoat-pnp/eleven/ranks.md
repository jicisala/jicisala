# Tests on eight and nine coordinates, and counting triple states

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ have eleven elements. Suppose $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$, with integer $0\le h(S)\le |S|$ and multilinear degrees at most five and six, respectively. A singleton of exponent one is red. Write $p$ for the number of reds, $i(S)$ for the number in $S$, and $(x,y)=(h(S),h(X\setminus S))$. Write $V^c(S)=V(X\setminus S)$.

**Theorem 1.** Suppose $3\le h(S)\le5$ for every nine-set and $2\le h(S)\le5$ for every eight-set. Then $p=5$ and $h(S)=i(S)$ for all $S$. In particular the conclusion holds under the two global bounds $F\le32$, $G\le64$.

**Theorem 2.** With five red singletons, exactly one incorrect pair is impossible, even without the bounds in Theorem 1. If exactly two pairs are incorrect, only the five types in the table below pass the first counting test. A [second test](parity.md) reduces them to three.

Both use the [previous height reduction](../higher/flowproof.md), the [all-red exclusion](../higher/score.md) and the [last height-ten exclusion](triangle8.md). Thus $p\in\{2,5,8\}$, $h\le8$, $h(X)=5$, and every singleton has $y=5-x$. By [reflection](../general/README.md), if $k=|S|$ and $j$ immediate predecessors have odd exponent, put $r=j$ for even $x$ and $r=k-j$ for odd $x$. Then $y\equiv x+5-2r\bmod 6$.

## Rank sums

For $V$ of degree at most $d$, the sum of $V$ over the $k$-sets divided by $\binom{11}k$ is a polynomial of degree at most $d$ in $k$. For a monomial on $j$ coordinates the average is $\binom{k}j/\binom{11}j$. Apply this to $F,F^c,T=(G-G^c)/3$ of degrees at most five. The top degree cancels in $T$, and $T$ is integral by reflection. From ranks $0,1,2,9,10,11$, interpolation gives the rank-three **sum** with respective weights
$$
56,-21,6,1,-6,21.
$$

We also use the sum of $G$ modulo seven. Its generating polynomial $\sum_S G(S)z^{|S|}$ is divisible by $(1+z)^5$ by expanding in monomials. Modulo seven it equals $\sum_S F(S)^2(2z)^{|S|}$ since $2^3=1$ in this field. As $F^2$ has degree at most ten, this gives a further factor $1+2z$. The quotient by $(1+z)^5(1+2z)$ has degree at most five. The three lowest and three highest coefficients of the original polynomial determine it by triangular elimination at both ends. This is the calculation in `targets` in [ranks.py](ranks.py).

## Theorem 1

On pairs, reflection and $3\le y\le5$ give $(2,3)$ for red pairs and $(0,5)$ for blue pairs. A mixed pair has $(1,4)$ or one of $(0,3),(2,5)$. Draw the latter two as edges of a bipartite graph with $m$ edges. By the [singleton neighbor law](eight56.md#the-graph-of-parity-changes), each degree is a multiple of three. Thus on the larger side choose neighborhoods of size zero or three. Use a multiset because vertices on this side are interchangeable, and check degrees on the smaller side.

The odd pairs are the edges of the bipartite complement. Write $n_j$ for the number of triples containing $j$ odd pairs. The odd graph has degrees $d_v$ and no triangle, so
$$
 n_2=\sum_v\binom{d_v}{2},\quad n_1=9(p(11-p)-m)-2n_2,\quad n_0=165-n_1-n_2.
$$
The following are all distinct count patterns. The final column counts solutions of just the rank tests.

| $p$ | $m$ | $n_0$ | $n_1$ | $n_2$ | Surviving counts |
|---:|---:|---:|---:|---:|---:|
|2|0|84|0|81|0|
|5|0|30|0|135|14|
|5|9|48|45|72|0|
|5|12|54|60|51|0|
|5|15|60|75|30|0|
|5|18|75|72|18|0|
|5|18|84|54|27|0|
|5|18|93|36|36|0|
|8|0|57|0|108|0|
|8|9|75|45|45|0|
|8|18|120|36|9|0|

For the count $a=0,\ldots,m$ of errors $(0,3)$, compute the rank sums above. Reflection with $2\le y\le5$ on triples gives these states and multiplicities.

| $j$ | States | Counts |
|---:|---|---|
|0|$(0,5),(3,2)$|$n_0-r,r$|
|1|$(0,3),(1,2),(2,5),(3,4)$|$z_0,z_1,z_2,z_3$|
|2|$(1,4),(2,3)$|$n_2-v,v$|

Loop over $r$ and $z_2$. Let $A,D,E$ denote the three exact target sums after subtracting the chosen row for $j=0$ and assigning all $n_1,n_2$ to the first states in their rows. Then
$$
 A=z_1+3z_2+7z_3+2v,\quad D+4A=36(z_2+z_3),\quad E+3A=-9z_1+15z_2+24z_3.
$$
This determines $z_3,z_1,v,z_0$ in that order. Test nonnegative integrality and the sum of $G$ modulo seven. The fourteen remaining inventories all have correct pairs, so the [pair theorem](../mixed/pairs11.md) forces a split. No uniqueness of the inventory is needed.

## Theorem 2

For any $p$, fewer than four incorrect pairs implies agreement of parity at every pair by the [parity graph argument](eight56.md#the-graph-of-parity-changes). Mixed pairs are correct. A changed blue pair has $(2,1)$ or $(2,7)$, and a changed red pair has $(0,1)$ or $(0,7)$. Count these four kinds in this order by $q$. Here $p=5$.

A monochromatic triple has zero odd predecessors. A mixed triple has two. Reflection and height at most eight give the following ordered lists.
$$
 L_0=((0,5),(1,0),(1,6),(2,1),(2,7),(3,2),(3,8)),
$$
$$
 L_2=((0,1),(0,7),(1,4),(2,3),(3,0),(3,6)).
$$
There are 30 triples of the first kind and 135 of the second. The total number of odd triples is 85 modulo three. Indeed $(-1)^h$ modulo three is supported on Walsh level five, so its sum over triples is the same as for a fixed five-set. Each Walsh character on that level has the same sum there, and the coefficients sum to one by the empty input.

| $q$ | Inventories |
|---|---:|
|$(0,0,0,0)$|14|
|Any one change|0|
|$(1,1,0,0)$|296|
|$(1,0,0,1)$|298|
|$(0,1,1,0)$|298|
|$(0,0,2,0)$|10|
|$(0,0,1,1)$|147|
|All other choices with two changes|0|

Here are details of the enumeration for independent reproduction. On the pure triples loop over the counts $z,b,d,v$ by first exponent zero through three, with sum 30. Write $f_p=z+2b+4d+8v$. Let $F',G'$ be the residual sums for the mixed triples, with $G'$ taken modulo seven. Denote the full rank-three sums of $F^c,T$ by $c,t$. On the mixed triples the counts by first exponent are $X,Y,B,V$, summing to $n=135$. Then
$$
 X=2n+2B+6V-F',\qquad B\equiv12n-4F'-G'\pmod7.
$$
In particular $3B+7V\le F'-n$. Write the two state inventories as
$$
 (z,i,b-i,j,d-j,k,v-k),\qquad (X-l,l,Y,B,V-h,h).
$$
Direct sums of $F^c,T$ give
$$
 u=(32f_p+16n-14X-8B-15V-c)/63=i+2j+4k-2l-h,
$$
$$
 r=(-4n-36X-6B-81V-t)/21=4i+2j+k-2l-4h.
$$
Substitution for $X$ in the first numerator gives $e-36B-99V$, where $e=32f_p-12n+14F'-c$. Thus $9\mid e$ and $V\equiv2(e/9)-B\bmod7$. Loop over $B,V$ in their residue classes, then $i,k,j$. Compute $h=i-k-(r-u)/3$ and $2l=i+2j+4k-h-u$. Reject negative or nonintegral counts and enforce the odd total modulo three. The checker recomputes all four sums for every emitted vector. Run `python -B ranks.py` with Python 3.10 or later.
