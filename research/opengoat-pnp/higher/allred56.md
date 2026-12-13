# Eleven doubled singletons at caps five and six

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the argument and checked the integer certificates.
This computational proof has not undergone peer review or formal verification.

Let $X$ have eleven elements. Take integers $0\le h(S)\le |S|$ and write
$F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$. Suppose the multilinear degrees
of $F,G$ are at most five and six respectively, and $h(\{u\})=1$ for
all $u\in X$.

**Theorem.** Necessarily $h(X)=5$, and there is exactly one vertex $v$
with $h(X\setminus\{v\})=10$. For all other vertices this exponent
is four. This is a restriction on a putative example.

The proof below uses [157 integer vectors](allred56.json). Run
`python -B allred56.py` with the [checker](allred56.py) and the JSON file
in the same directory. It uses only the Python 3.10+ standard library.

## Reflection and the graph of odd pairs

Set $k=|S|$, $x=h(S)$, $y=h(S^c)$, with $S^c=X\setminus S$.
Write $V^c(S)=V(S^c)$. If $j$ immediate predecessors of $S$ have
odd exponent, [reflection](../general/README.md) gives
$$
 y\equiv x+5-2r\pmod6,\qquad
 r=\begin{cases}j&x\text{ even},\\k-j&x\text{ odd}.\end{cases}
$$
In particular $x+y$ is odd. At the empty set $y=h(X)=H$ is five
or eleven, and at a singleton $y$ is four or ten.

Make a graph on $X$ whose edges are the pairs with odd exponent.
The number of parity-changing neighbors of every input is five
modulo three by the neighbor congruence in the reflection proof.
At a singleton this number equals eleven minus its graph degree.
Thus each graph degree is a multiple of three.

Call a triple even if its exponent is even. The number of even
triples through any pair is congruent modulo three to
$$
 \begin{cases}
 0&\text{off the graph},\\
 2&\text{on the graph}.
 \end{cases}                                                     \tag{1}
$$
Indeed, at an even pair the parity changes upon either deletion
and on addition to an odd triple. At an odd pair it changes exactly
on addition to an even triple.

## The population tests

Mark $m$ vertices, with $m=0,1$ or $4$. Retain the smaller member
of each complementary pair of sets. The states are $(k,i,x,y)$
where $k\le5$, $i$ is the number of marks in $S$, $0\le x\le k$
and $0\le y\le11-k$. Always require the singleton values, the full
exponent $H$, opposite parities and the reflection formula through
pairs. On pairs $j=2$. When the graph is fixed it is either empty
or complete on the four marks with no other edges. Impose the
corresponding pair parities and reflection on triples, where $j$
is zero or $\binom i2$ respectively.

The multiplicities at fixed $k,i$ sum to
$\binom mi\binom{11-m}{k-i}$ and have total mass $1024$.
Put $R=(F+F^c)/3$ and $T=(G-G^c)/3$, integer tables of degrees
at most four and five since the leading terms cancel. Use
$$
 V=F^rR^sG^uT^v,\quad d=5r+4s+6u+5v,\quad
 r,s,u,v\in\{0,1,2\},\quad0<d<11.
$$
For nonnegative $a,b$ with $a+b+d<11$ impose the row
$$
 (-1)^k\left[
 \binom ia\binom{k-i}b V(S)-
 \binom{m-i}a\binom{11-m-k+i}b V(S^c)\right]
$$
with right side zero. The binomial multiplier has degree at most
$a+b$ in membership bits, so its product with $V$ has zero full
coefficient. The row groups this alternating sum by complementary
pairs. Compositions and values determine all entries, without
assuming that the table is symmetric.

Write the system as $Mz=B$, moving any fixed columns to the right
with their prescribed counts. For integer weights $w$, cost $c$
and $Q=10^{14}$, nonnegativity and remaining mass at most $1024$
give
$$
 Qcz\le wB-1024\min\left(0,\min_j((wM)_j-Qc_j)\right).
$$
For a strict upper bound $cz<d$ the checker requires the right side
to be below $Qd$. To reject a candidate use $c=0$ and require a
negative bound. Several candidates sharing the same remaining
columns can be tested against a common list of vectors. The checker
retains every candidate not excluded by those vectors. Linear
programming was used only to find weights.

## Reducing to two graphs

For $H=11$ the count of singletons with $y=4$ is strictly below one.
For $H=5$ the count with $y=10$ is strictly below two. Unless the
conclusion holds, $y=H-1$ at every singleton. Assume this from now on.

The next two tests give fewer than nine odd pairs in either case.
A graph vertex of degree at least six would force at least seven
nonisolated vertices and degree sum at least $6+6\cdot3=24$.
Thus all positive degrees equal three. Fewer than nine edges allow
only four nonisolated vertices or none. The graph is empty or a
four-clique. The latter case at $H=11$ is excluded by one vector.

On even pairs the possible $(x,y)$ are
$(0,1),(0,7),(2,3),(2,9)$ in that order. On odd pairs they are
$(1,0),(1,6)$. The next tests give the following bounds and
candidate counts. Bounds supplied by the number of available
pairs do not require a vector.

| $H$ | Graph | Pair class | Upper bounds in state order |
|---:|---|---|---|
|11|empty| all | 5, 7, 2, 48 |
|5|empty| all | 2, 3, 55, 0 |
|5|clique| zero marks | 2, 0, 21, 0 |
|5|clique| one mark | 2, 0, 28, 0 |
|5|clique| two marks | 0, 6 |

At $H=11$ the count in the last even-pair state is also at least
47, using the negative cost. Enumerate the counts under these
bounds and the fixed totals. This gives 35, 12 and 9 candidates in
the three cases respectively. Fix the pair columns and apply the
exclusion vectors. Five candidates remain in each case.

## Triple arithmetic

For a monomial of size $l$, the rank-$k$ mean on $n$ variables is
$\binom kl/\binom nl$. Hence rank means have degree at most the
degree of the table. At each pair population the sums at ranks
$0,1,2,9,10,11$ are known for $F,F^c,G-G^c$. All three have degree
at most five, so interpolation fixes their sums on triples.

Also the sum of $G$ on triples is fixed modulo seven. As
$F^3\equiv1$, one has $G\equiv2^k F^2$ modulo seven. A monomial of
size $l$ contributes $z^l(1+z)^{11-l}$ to a rank polynomial. Thus
$\sum_S G(S)z^{|S|}$ is divisible modulo seven by $(1+z)^5$
because $\deg G\le6$, and by $1+2z$ because $\deg F^2\le10$.
The roots are distinct. The quotient by $(1+z)^5(1+2z)$ has
degree at most five. The three low and three high known rank sums
determine it by triangular substitution at both ends.

There are only two lists of triple states. According to reflection
the list for $j=0,3$ is
$$
 L_0=((0,5),(1,0),(1,6),(2,1),(2,7),(3,2),(3,8)).
$$
The list for $j=1$ is
$$
 L_1=((0,3),(1,2),(1,8),(2,5),(3,4)).
$$
In the clique case exactly the triples with two marks use $L_1$.

For any collection using $L_0$ let $n$ be its size and
$f,f',t$ the sums of $F,F^c,G-G^c$. Write its counts as
$(a,b,c,d,e,v,w)$. Direct substitution gives
$$
 \frac{32f-f'}{63}=b+2d+4v,\qquad
 -\frac{t}{63}=4b+2d+v,\qquad
 f-n=b+c+3d+3e+7v+7w .
$$
Enumerate $v$ and solve for $b,d$. Enumerate $e,w$, solve for
$c,a$ and check nonnegativity and the prescribed sum of $G$
modulo seven. This is the routine called `ordinary`.

For vertex incidences, let $S_2$ denote the total of $R$ on
pairs and $s_u$ its sum on pairs containing $u$. In the remaining
case $H=5$ the sum of $R$ on triples through $u$ is
$$
 -255+S_2+5s_u.                                                 \tag{2}
$$
Indeed, fix $u$ present. On the other ten bits interpolate the
rank sums of $R$ at rank two from ranks $0,1,8,9,10$.
The weights on sums are $-21,6,1,-6,21$, obtained by dividing by
rank sizes, interpolating the means and multiplying by $\binom{10}2$.
The five sums are $6,s_u,S_2-s_u,60,11$ by $R=R^c$.

## Empty graph

The triple arithmetic leaves no population at $H=11$. At $H=5$
there are 15 possibilities and the exclusion test leaves seven.
All have the same pair vector $(2,2,51,0)$. Write $t$ for a
surviving triple vector in $L_0$ order.

At each vertex $u$ let $a,b$ count incident pairs of the first
and second types. Its incident pair vector is $(a,b,10-a-b,0)$.
Let $q$ count its incident triples, with $0\le q\le t$ and
$\sum q_j=45$. Since $S_2=292$ and $s_u=40-3a+39b$, equation (2)
requires the $R$ total on these triples to be $237-15a+195b$.
Form the link graph whose edges are the pairs completing $u$ to
an even triple. Its vertex degrees are divisible by three by (1).
Thus its number of edges is a multiple of three and cannot equal
three, since a nonempty link has minimum positive degree three
and hence at least six edges.

Enumerate all $(a,b,q)$ passing these tests. Mark $u$ and impose
the pair and triple populations through $u$ and away from $u$.
The exclusion vectors leave the counts below. All remaining
vectors have $b\le1$. Since $\sum b=4$, exactly four vertices
have $b=1$. Try multisets of four such vectors and seven with
$b=0$. Their totals must be $(4,4,3t)$ by double counting.

For each of the seven triple types and also for the union of the
even types, test the following inequality. For any $l$ vertices,
the sum of their incidences in $m$ distinct triples is maximized
by taking triples with three of these vertices first, then two,
then one, then zero. For $j$ inside vertices there are at most
$\binom lj\binom{11-l}{3-j}$ such triples. Compare this maximum
to the sum of the $l$ largest incidence counts.

| Triple vector $t$ | Surviving vertex vectors | Distinct remaining degree lists for even triples |
|---|---:|---:|
|0, 1, 18, 18, 2, 125, 1|5|0|
|6, 1, 11, 18, 2, 125, 2|25|0|
|8, 1, 4, 18, 9, 125, 0|21|19|
|4, 3, 16, 13, 0, 127, 2|11|0|
|6, 3, 9, 13, 7, 127, 0|38|4|
|4, 5, 14, 8, 5, 129, 0|35|0|
|2, 7, 19, 3, 3, 131, 0|4|0|

### Vertices of degree six

In the hypergraph of even triples a vertex of degree six has a
four-clique as its link. Thus all its triples are obtained from a
fixed five-set containing it. Two degree-six vertices sharing a
triple must have the same five-set. Indeed, in the first link the
second vertex is adjacent to the other three, determining all
four neighbors of the second vertex.

Partition the degree-six vertices by these five-sets. For a class
of size $c$ choose $5-c$ remaining vertices to complete its set.
All triples meeting this class are exactly those in its five-set
meeting the class. They number $10-\binom{5-c}3$. A chosen remaining
vertex belongs to $6-\binom{4-c}2$ of these triples, and a pair of
chosen remaining vertices occurs $c$ times.

Enumerate the class sizes and the completions. Equal-size classes
may have their chosen subsets in lexicographic order. Among remaining
vertices of equal degree, put their membership vectors in the
chosen subsets in decreasing lexicographic order. Both reductions
are simultaneous. In the binary incidence matrix take a
lexicographically largest row-by-row encoding under both kinds of
permutations. It has decreasing binary rows within equal-size
classes, which means increasing lists of chosen indices, and
decreasing columns within equal-degree groups.

Subtract the forced contributions. Check that remaining degrees
are nonnegative and fit the number of available triples. If a pair
has already appeared $p$ times, at least $(-p)\bmod3$ more triples
must be available at both endpoints by (1). To complete the search,
process the remaining vertices in order. At each vertex select
exactly its residual degree in triples having it as their smallest
vertex. Check final multiplicities modulo three for every pair
with that smallest vertex, subtract contributions and recurse.
All 23 degree lists fail, excluding the empty graph.

## Four-clique

Let $m_i$ be the vector of triple counts with $i$ marks. The vectors
have totals $35,84,42,4$. Write $a,b,c,d$ for their respective
numbers of even triples. Summing (1) over the six marked pairs gives
$c+3d\equiv0\pmod3$. The mixed pairs give $2b+2c\equiv0$, so $b,c$
are multiples of three.

The five entries of $m_2$ have upper bounds $8,12,6,22,42$ and
the third and fifth have lower bounds two and eighteen by the
certificates and the total. Enumerate these vectors with the
congruence on $c$. Subtract their moment contributions from the
triple totals and apply the two divisibilities by 63 for $L_0$.
This leaves 271 combinations with the pair counts, of which 31
survive the exclusion test. Try every $m_3$ of total four and
apply the next test. Of 6510 combinations, 57 remain.

Use the $L_0$ enumeration for $m_0+m_1+m_3$ and subtract $m_3$.
Split the remaining vector into $m_0,m_1$ in all ways having the
given totals. Check the congruence on $b$ and sum (2) over the
four marks. If $z_0,z_1$ count pairs of type $(0,1)$ with zero
and one mark, respectively, then
$S_2=220+108-3(z_0+z_1)$ and
$\sum_{u\text{ marked}}s_u=4(3\cdot22+7\cdot4)-3z_1$.
The left side counts the $R$ values on triples with multiplicity
equal to their number of marks. This gives 20 candidates, seven
of which pass the last exclusion test.

In all seven we have $c=3$. The following tests exhaust them.

* Each marked pair needs at least two even triples, so $3d+c\ge12$.
* If $d=4$, each marked pair already has two even triples in the
  clique. All three exterior even extensions must therefore use
  the same marked pair by (1). They use six different mixed pairs
  once each. These pairs require at least twelve further incidences,
  so $b\ge6$.
* If $d=3$ and $b=0$, fix an unmarked vertex and consider the graph
  of marked pairs completing it to an even triple. By (1) at mixed
  pairs, every degree is a multiple of three. A nonempty graph
  would require six edges, impossible since $c=3$.
* Every remaining candidate has $a=2$ and $3a+b<15$. The two even
  triples off the clique cover at least five unmarked pairs.
  Each such pair needs at least three even triples by (1), requiring
  $3a+b\ge15$.

This excludes the four-clique and proves the theorem.
