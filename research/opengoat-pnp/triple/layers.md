# Recovering the lower layers from quintets when $3\mid b-5$

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [quintet hypotheses](quintets.md), including $|A|=5$, and assume $b\equiv2\pmod3$. We assume only that $h(S)$ and the red count $i(S)$ agree in parity on every five-set.

**Theorem.** Pair and triple parities agree everywhere. In addition, the full integer split follows for $b\ge23$. For $b\ge14$ it is enough to check, in addition to the quintets, only the four-sets with exactly one red. For $b\ge8$ it suffices to add only the four-sets with at most one red.

The case $b=5$ is already covered by the [ten-coordinate classification](../mixed/). Take $b\ge8$ below.

**Follow-up.** The [all-blue exclusion](blue4.md) and [single-red exclusion](oneblue.md) settle every case above eight. For [eight blues](eightblue.md), only [61 of the 70 all-blue four-sets](smallblue.md) still need checking in addition to quintets.

## The pair graph

Put $m=b-5$ and $e=(-1)^h-\chi_A$ as in [the preceding proof](quintets.md). Its coefficient identity for triples gives $e(T)=0$ because $\binom m2-2\equiv1\bmod3$ and $m\equiv0$. Its pair identity gives $e(P)=0$ unless $9\mid m$, by comparing the coefficient of $z^3$ in $(1+z)^m=(1+z^3)^{m/3}$ over the field of three elements. In the exceptional case $b\ge14$.

Write $E_j(S)=\sum_{J\subseteq S,\ |J|=j}e(J)$. Interpolation through size five gives, for $k=|S|\ge2$,
$$
 e(S)=\left(1-(k-2)+\binom{k-2}2-\binom{k-2}3\right)E_2(S)+(5-k)E_4(S).
$$
Indeed each term is a sum over fixed subsets multiplied by polynomials of degree at most five minus the subset size in the other bits. The formula agrees at sizes two through five and extends by zero below two. In particular
$$
 e(S)=-E_2(S)\quad(k=8),\qquad e(S)=E_2(S)\quad(k=11).
$$

Draw a graph on the blue vertices with edges where $e(P)\ne0$. Each such edge contributes one. Since $e(S)$ on blue sets is zero or one, **no eight vertices induce one edge modulo three, and no eleven vertices induce two edges modulo three**.

### A graph lemma

These two restrictions force the empty graph on any number of vertices at least thirteen. To prove it, consider any eleven vertices, let $M$ be their edge count and write $d_i$ for their internal degrees. Suppose $M\equiv1\bmod3$. Deleting three vertices $i,j,k$ removes $d_i+d_j+d_k-t$ edges where $t$ counts edges within that triple. Thus
$$
 t\not\equiv d_i+d_j+d_k\pmod3.
$$
In any single degree residue class triangles and independent triples are both forbidden. Each class has at most five members, since among six vertices one vertex has three neighbors or three nonneighbors and either gives a forbidden triple.

Consider classes $U,V$ of residues $r,r+1\bmod3$, both of size at least three. A triple of two from $U$ and one from $V$ cannot have exactly one edge. A triple of one from $U$ and two from $V$ cannot have exactly two. There is a cross edge since otherwise $U$ would be independent. There is a cross nonedge since otherwise $V$ would be complete.

* Choose $v\in V$ having a nonneighbor in $U$. Its nonneighbors there are independent and joined to all its neighbors in $U$, by the first triple restriction. Its neighbors there are independent too, since $U$ has no triangle. Thus $U$ is complete bipartite, with both parts of size at most two.
* Choose $u\in U$ having a neighbor in $V$. Its neighbors there are a clique with no edges to its nonneighbors there, by the second restriction. Those nonneighbors are a clique as well, since $V$ has no independent triple. Thus $V$ is the disjoint union of two cliques of size at most two each.

A size-five class would coexist with another of size at least three, impossible in either position. This leaves class sizes $4,4,3$. A class of size four would have to be both a four-cycle and two disjoint edges by using each of the other two classes in turn. This contradiction proves $M\equiv0$ on every eleven-set.

For two vertices $u,v$, subtract counts on adjoining each of them to an arbitrary ten-set avoiding both. The differences $a_{uj}-a_{vj}$ of adjacency entries sum to zero over every such ten-set. There are at least eleven available vertices. Swap one vertex at a time to see that all differences agree. Since ten is invertible modulo three they all vanish. Symmetry now leaves only the complete and empty graphs. The complete graph has $55\equiv1$ edges on eleven vertices, which was excluded. This proves the lemma.

### Mixed and red pairs

With no exceptional blue edges, a red vertex and seven blues give $e(S)$ equal modulo three to the number of exceptional mixed pairs in this set. This count cannot be one modulo three because $\chi_A(S)=-1$. If the red vertex has at least seven exceptional neighbors, take seven of them. If it has one to six, take one and six ordinary neighbors. Both choices are impossible. Finally any exceptional red pair together with six blues gives $e(S)=-1$ on an input of positive reference sign. Hence there are no exceptional pairs.

## The remaining layers

We now have $e(S)=(5-k)E_4(S)$. At a triple the cube adjacency equation for the level-five function $e$ gives zero sum of its values on extending by a point, since every pair and triple has zero error. Thus both hypotheses of [the obstruction modulo seven](sign.md) hold. With no active four-set having zero or one red, that argument proves $e=0$. The [integer lifting step](quintets.md#returning-to-integers) applies.

Here are details of the smaller thresholds that can be obtained in the first two steps of that obstruction. For fixed reds use $s$ to denote the number of blues, $D$ and $P$ as in the linked proof. On zero reds $D$ has degree at most five and vanishes on $s\equiv0\bmod3$ and $s\le3$. Its vanishing everywhere eliminates all active blue four-sets. Once they are eliminated, $F$ has blue degree at most four modulo seven. On one red the polynomial $P=(F^c-F)(F^c-2F)$ has degree at most eight and vanishes on $s\equiv2\bmod3$ and $s\le2$. Its vanishing everywhere eliminates all active four-sets with one red.

For each of the two rows below consider the indicated number $N$ of blues. For larger $b$, set the excess blue bits to zero in every possible choice of $N$ coordinates. Every monomial of the indicated degree survives on at least one such restriction.

| Polynomial | $N$ | Degree $d$ | Sizes $L$ where it vanishes | Ranks at successive depths |
|---|---:|---:|---|---|
| $D$ | 14 | 5 | $0,1,2,3,6,9,12$ | $6,5,4,3,2,1$ |
| $P$ | 23 | 8 | $0,1,2,5,8,11,14,17,20,23$ | $9,8,7,6,5,4,3,2,1$ |

For depth $j=0,\ldots,d$, compute the rank modulo seven of the matrix
$$
 \left(\binom{s-j}{i}\right)_{s\in L,\ j\le s\le N-j,\quad 0\le i\le d-j}.
$$
The [elementary elimination check](layers.py) gives full column ranks. To see sufficiency, take the difference on swapping two bits with one selected. It has two fewer variables, degree one less and vanishes on the corresponding sizes shifted by one. At depth $d$ a constant vanishes. Working back up, all swap differences vanish, so each polynomial is symmetric and expands in the binomial basis on its remaining variables. The displayed rank forces it to be zero. This proves the stated thresholds.

Consequently the quintet test alone, combining [both residue cases](quintets.md), has only $b=8,11,14,17,20$ left to examine in this argument. This entire discussion assumes exactly five red singletons.
