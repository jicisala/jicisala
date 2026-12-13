# Eight red singletons and a complementary exponent of ten

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

For the eleven-coordinate problem with caps five and six, assume
$h(X)=5$ and eight singletons are red. Suppose $h$ attains ten.
By the [height reduction](../higher/flowproof.md) there is just one such
input, $X\setminus\{c\}$ for a red coordinate $c$. Every pair
containing $c$ has even first exponent and complementary exponent nine.

**Theorem.** On $Y=X\setminus\{c\}$, the graph $Q$ joining $i,j$
when $h(\{c,i,j\})$ is even must be the triangle on the three blue
vertices, with the other seven vertices isolated.

## The two alternatives to a triangle

The height reduction gives degree two at each blue vertex. If all
red vertices in $Y$ are isolated the claim follows. Otherwise two
red vertices have degree three. Denote their set by $A$ and the
other five red vertices of $Y$ by $O$.

* Case 0. The two vertices of $A$ are nonadjacent. Each must be
  joined to all three blues. There are no further edges.
* Case 1. The two vertices of $A$ are adjacent. There are four
  red-blue edges, hence one blue-blue edge. Write $B$ for its two
  endpoints and $e$ for the remaining blue vertex. Both vertices
  of $A$ are joined to $e$. The edges between $A$ and $B$ form
  a perfect matching.

Use blocks $\{c\},O,A$ and the three blues in Case 0. In Case 1
split the blues into $B,\{e\}$. Use the populations, degree identities
and odd-neighbor incidence inequalities of the height reduction.
Keep the equality recovering the parity of each pair in $Y$ from
the predecessor residue at the corresponding triple containing $c$.

## Extra equations through rank four

At any fixed block composition of pairs in $Y$ the number extending
with $c$ to an even triple is the number of $Q$ edges there.
For $T\subset Y$ of size three let $q(T)$ count its $Q$ edges.
Write $w(T)$ for the odd-predecessor count modulo three at
$T\cup\{c\}$, as given by reflection. The three predecessors
containing $c$ have $3-q(T)$ odd exponents. Consequently
$$
 w(T)\equiv(h(T)\bmod 2)-q(T)\pmod3.
$$

If the triple composition determines $q(T)$, use this equation
to equate the three residue counts on the two sides. In Case 0
the edge count is the product of the selected counts from $A$
and from the blues. In Case 1 write $a,b,d$ for the selected
counts from $A,B,\{e\}$. Except when $a=b=1$, the edge count is
$$
 q=\binom a2+\binom b2+ad+\max(0,a+b-2).
$$
When $a=b=1$, the same expression gives the smaller edge count.
In a stratum of size $N$, half of the triples have $q$ edges and
half have $q+1$, by the matching. Denote by $N_+$ and $N_-$ the
numbers with $w(T)\equiv1-q$ and $w(T)\equiv-1-q$ respectively.
The first counts odd triples among those with $q$ edges. The second
counts even triples among those with $q+1$ edges. Both counts are
at most $N/2$, and the total number of odd triples is
$N/2+N_+-N_-$.

## Certificate and final contradictions

Let $J$ count the pairs in $Y$ giving complementary exponent
below eight upon adjoining $c$, and $J_B$ count only the pairs
with two blue vertices. The first four inequalities in each case
give $J=8$ and $J_B$ equal to the case number. Insert these as
equalities. Apply the [integer certificates](hot8.json) using the
same rule at every step. For nonnegative integer population vector
$z$ of mass 1024, system $Mz\le b$ including equality rows, integer
objective $g$ and weights $w$ nonnegative on the inequality rows,
$$
 10^{15}gz\le wb-1024\min_j\big((wM)_j-10^{15}g_j\big).
$$
To append $gz\le u$ the checker verifies a strict upper bound below
$10^{15}(u+1)$. It also records the states excluded by a nonnegative
objective with upper bound zero.

Let $H$ join pairs in $Y$ with odd first exponent. Since the pairs
with $c$ have even first exponent, the neighbor congruence at
singletons gives $H$ degrees divisible by three for red vertices
and congruent to two modulo three for blue vertices.
Write $D(U)$ for the sum of $H$ degrees in $U$.

* In Case 0, after 13 rounded inequalities the certificate gives
  $1\le D(A)\le5$ and $D(O)\ge31$. Thus $D(A)=3$, and one of
  its two vertices has degree zero. Each vertex of $O$ therefore
  has degree at most eight, hence at most six by divisibility.
  This gives $D(O)\le30$.
* In Case 1, after 14 rounded inequalities the certificate gives
  $D(B)\ge13$. It also excludes complementary exponent below seven
  at triples consisting of $c$ and either an $A$-$B$ or a $B$-$B$
  pair. For any $Q$ edge among these pairs the triple exponent
  is even, so the complementary exponent must be seven. Reflection
  gives first exponent two and odd-predecessor residue zero. Thus
  the pair is absent from $H$. Each vertex of $B$ misses both of
  its $Q$ neighbors in $H$. Its degree is at most seven, hence at
  most five by the blue congruence. This gives $D(B)\le10$.

Both cases are impossible. The triangle itself remains a necessary
condition for height ten. The argument does not assert its realizability.

Run `python -B hot8.py` with Python 3.10 or later in this directory with [the checker](hot8.py), its data and the shared [flowproof.py](../higher/flowproof.py) in their repository locations.
