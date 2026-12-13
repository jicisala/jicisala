# Quadratic divisors of the Boolean weight table

Published by 宋尚儒 (Shangru Song). The argument and checks were developed by OpenAI Codex for [the switch task](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875). This is an unreviewed mathematical note. See the [submission record](../README.md) for its scope.

**Theorem.** Let $X$ be a set of $n\ge 2$ elements. Suppose that $F,G$
take positive integer values on subsets of $X$ and satisfy

$$
F(S)G(S)=2^{|S|},\qquad \deg F\le 2,\qquad \deg G\le n-2.
$$

Degree refers to the multilinear polynomial in membership indicators.
There is a two-element set $A\subseteq X$ such that

$$
F(S)=2^{|S\cap A|},\qquad G(S)=2^{|S\setminus A|}.
$$

For the edge formulation, adjoin a new coordinate $u$ to $Y$ and
take $F=U+x_uD,\ G=V+x_uE$. The four degree caps for $a=2$
give the two caps above. Positivity and the product identity hold on both
faces. The theorem gives $E=0$ if $u\in A$ and $D=0$ otherwise.
In particular every summand $D(T)E(T)$ vanishes.

The proof below is elementary. The accompanying program checks the finite
reduction independently. The argument concerns the quadratic case only.

## 1. Two congruences

Write $A=\{i:F(\{i\})=2\}$, $B=X\setminus A$, and $p=|A|$.
Since $F(\varnothing)=1$ and $F$ has degree at most two,

$$
F(S)=1+|S\cap A|+\sum_{\{i,j\}\subseteq S} c_{ij}.
$$

Each pair value lies in $\{1,2,4\}$, so the coefficient options are

| pair | possible coefficients |
|---|---|
| $AA$ | $-2,-1,1$ |
| $AB$ | $-1,0,2$ |
| $BB$ | $0,1,3$ |

For every $Z\subseteq X$ of size $n$ or $n-1$ the cap on $G$
gives $\sum_{S\subseteq Z}(-1)^{|S|}G(S)=0$ by Möbius inversion.
Modulo 3 each power of two equals its inverse, hence
$(-1)^{|S|}G(S)\equiv F(S)$. It follows that the average of $F$
on each of those subcubes vanishes modulo 3. The average is the
multilinear polynomial evaluated at $x_i=1/2\equiv-1$ on $Z$
and zero elsewhere. Comparing $X$ with $X\setminus\{i\}$ yields

$$
\sum_{j\ne i}c_{ij}\equiv {\mathbf 1}_{i\in A}\pmod 3,\qquad
1-p+\sum_{i<j}c_{ij}\equiv0\pmod3.
$$

Summing the row equations gives $2\sum_{i<j}c_{ij}\equiv p$, so
$p\equiv2\pmod3$.

## 2. At most nine relevant variables

An $AAA$ triple has value $4+\sum c_{ij}$. The only possible
coefficient multisets are

$$
(-1,-1,-1),\quad(-2,-2,1),\quad(-2,-1,1),\quad(-2,1,1).
$$

Suppose there is an edge of weight $-1$ inside $A$. If it lies
in an all-$-1$ triangle, a fourth vertex must either meet the
triangle entirely in $-1$ edges or meet its three vertices in
pairwise distinct weights from $\{-2,1\}$. The first option yields
$F=5-6<0$ and the second is impossible. Otherwise each outside
vertex meets the original edge in weights $-2,1$ in some order.
If there are at least three outside vertices, two have the same order.
Their joining edge must have weight $-1$, since either other weight
would form a forbidden monochromatic triangle. A fifth vertex meets
each of these two disjoint $-1$ edges in opposite weights, as an
all-$-1$ triangle has already been excluded when $p\ge4$.
The five vertices give $F=6-2-2-1-1=0$, a contradiction.
Thus any $-1$ edge implies $p\le4$.

Without such an edge each vertex has at most two neighbors of each
weight. Three neighbors of one weight would form a triangle of the
other weight. Thus $p\le5$ in all cases.

Inside $B$, join two vertices when the coefficient is nonzero.
Exactly two edges on a triple would give $F\in\{3,5,7\}$.
Consequently the components are cliques. Two nontrivial components
give the same obstruction on the endpoints of one edge from each.
A clique of size four has six odd coefficients and $F$ odd and
greater than one. Thus all nonzero $BB$ pairs lie in a single clique
of size at most three.

Each $i\in A$ meets at most one isolated vertex of this $B$-graph
in a nonzero coefficient. Two would give $F\in\{0,3,6\}$ on the
triple. At each isolated vertex of $B$ the row congruence requires
the number of nonzero incident $AB$ coefficients to be divisible by
three, since both possible nonzero weights are $-1$ modulo 3.
At most $\lfloor p/3\rfloor$ isolated vertices therefore affect $F$.

Delete all variables on which $F$ does not depend. For each deleted
variable $i$, the polynomial $G$ factors as $(1+x_i)G_0$, where
$G_0$ is the restriction to $x_i=0$. Its degree drops by exactly
one on deletion, so the hypotheses persist. The reduced dimension is
at least two, since $p\equiv2\pmod3$, and at most

$$
p+3+\lfloor p/3\rfloor\le9.
$$

This bound suffices for the exhaustive check. We finish the proof
directly by using $p\in\{2,5\}$.

## 3. The remaining possibilities

For $i,k\in A$ and $j\in B$, the change from $F(\{i,k\})$
to $F(\{i,k,j\})$ is $c_{ij}+c_{kj}$. Requiring both values
to be powers of two gives the following table, up to exchanging
$i,k$. The pair $(0,0)$ is always allowed.

| $c_{ik}$ | other possible pairs $(c_{ij},c_{kj})$ |
|---|---|
| $-2$ | $(-1,2)$ |
| $-1$ | $(0,-1),(0,2)$ |
| $1$ | $(-1,-1),(2,2)$ |

Whenever all $AB$ coefficients vanish, a nonzero $BB$ coefficient
would give $F=2+1$ or $2+3$ on a triple with one vertex in $A$.
Thus in that case no $B$ vertices remain after deletion.

**Five vertices in $A$.** All edges there have weight $-2$ or $1$.
Each vertex has two of each, so the $-2$ edges form a pentagon.
By the table, a vertex in $B$ meeting any vertex of $A$ in a
nonzero weight must meet all five in nonzero weights. Three of these
weights coincide, forcing a triangle of weight $1$ inside $A$.
This is impossible. Only the pentagon remains.

**Two vertices in $A$.** There are no relevant isolated vertices in
$B$, so $B$ has at most three vertices. Write $\alpha$ for the
single $AA$ coefficient. At each vertex of $A$ the number of
nonzero incident $AB$ coefficients is congruent to
$\alpha-1$ modulo 3 by the row equations.

* If $\alpha=-1$, each vertex of $A$ has one such neighbor.
  The table makes the two neighbors distinct. At either neighbor
  the sum of the $BB$ coefficients is $1$ modulo 3. At a possible
  third vertex it is $0$ modulo 3. Thus the edge between the two
  neighbors has weight $1$, and both edges to a third vertex would
  have weight $3$. On each triple consisting of one vertex of $A$
  and the two neighbors, a nonzero $AB$ weight of $2$ would give
  $F=5$. Both nonzero weights are therefore $-1$. A third vertex
  of $B$ would give $F(X)=2-2+1+3+3=7$. This leaves the four-vertex
  matching pattern.
* If $\alpha=-2$ or $1$, each vertex of $A$ has zero or three
  such neighbors. In the zero case the table forces all $AB$
  coefficients to vanish. We have $n=2$, so $G$ is constant
  and $F(S)=2^{|S|}$, as required.
  Otherwise all six $AB$ coefficients are nonzero, and the row
  congruences on $B$ force all three $BB$ coefficients to be $1$.
  A row of $AB$ coefficients cannot contain two entries equal to
  $2$, since that would give $F=7$ on a triple. If $\alpha=-2$,
  each column contains a $2$, which is impossible across two rows.
  For $\alpha=1$ the two entries of each column coincide.
  Two different columns of weights $2,-1$ give $F=4+4-2+1=7$
  on their union with $A$. All six coefficients must be $-1$.
  This leaves the five-vertex complete bipartite pattern.

In each exceptional pattern the top alternating sum of $G$ must
vanish. The entries below are $g_j=\sum_{|S|=j}2^j/F(S)$, grouped
by subset size, followed by their alternating sum.

| pattern | $g_0,g_1,\ldots,g_n$ | $\sum_j(-1)^jg_j$ |
|---|---|---:|
| pentagon | 1, 5, 25, 50, 40, 32 | −21 |
| matching | 1, 6, 16, 24, 16 | 3 |
| complete bipartite | 1, 8, 31, 62, 64, 32 | −6 |

For the pentagon, five pairs of each weight give the two pair values
$1,4$ equally often. Five triples contain one pentagon edge and
five contain two. Every four-set contains three such edges.
For the matching, the four pair types $AA,BB$, matched $AB$
and unmatched $AB$ have values $2,2,1,2$ respectively.
The $AAB,ABB$ triples have values $1,2$.
For the complete bipartite pattern a set with $r$ vertices in $A$
and $s$ vertices in $B$ has value
$1+r+\binom r2+\binom s2-rs$ with multiplicity
$\binom2r\binom3s$.

All three alternating sums are nonzero. The sole surviving case has
$F(S)=2^{|S\cap A|}$ with $|A|=2$. Restoring deleted variables
preserves this identity and gives the asserted formula for $G$.

## 4. Reproduction

Run `python check.py` with Python 3.10 or later in this directory.
The script uses only the standard library. A recorded run appears in
[results.txt](results.txt).

The enumeration fixes the doubled singletons first by relabeling and
tries every possible value $1,2,4$ on each pair. When a variable is
added, its first difference is affine and is determined by its
singleton and those new pairs. The program rejects a branch only if
some already determined value fails to be a positive divisor of the
corresponding power of two. Every extension preserves that violation.
The quotient degree is checked both by Möbius inversion and by directly
summing the $n+1$ alternating sums on sets of size $n,n-1$.

The run checks every singleton count for $2\le n\le9$, including
counts outside the bounds in Section 2. Of the 2,865 quadratic tables
with the required divisibility, 414 fall inside those bounds. At each
dimension exactly one table passes the quotient check with the fixed
singleton order. A separate routine reconstructs the exceptional
patterns from their edges and checks every number in the final table.
