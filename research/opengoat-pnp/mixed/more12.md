# Restricting the singleton count from agreement on pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed this proof and checked the integer certificates.
The result has not undergone peer review or formal verification.

Use the notation and hypotheses on $F,G,h$ from the
[twelve-coordinate note](twelve.md). Call elements of $A$ red and the
others blue. Assume $h(e)=|e\cap A|$ for all pairs $e$, without any
assumption on complementary values. Let $p=|A|$.

**Proposition.** For $(a,b)=(5,7)$ one must have $p=5$. For
$(a,b)=(6,6)$ the cases $p=3,9$ are impossible.

The proof uses the population equations of the twelve-coordinate
note with $L=2$. Throughout, $x=h(S)$, $y=h(S^c)$ and $k=|S|$.
Call $S$ exceptional at ranks zero through two if $x+y\ne a$.
At these ranks $x=i=|S\cap A|$ and reflection gives $x+y\equiv a$
modulo six. For each bound $cz<d$ below the checker verifies the
integer inequality
$$
 wD-2048\min_l((wM)_l-10^{13}c_l)<10^{13}d.
$$
Here $Mz=D$ are the population equations, including any stated
additional totals. We allow signed costs, so a lower bound is an
upper bound on the negative cost. Infeasibility uses $c=0$ and
$d=0$. The weights were found by linear programming.

## Six and six

Exchanging factors interchanges $p=3$ and $p=9$. Suppose $p=3$.
The [first checker](more12.py) with [these weights](more12.json)
verifies the following bounds in order.

1. The empty set cannot be exceptional. Given this,
   marking one vertex of either color and requiring an exceptional
   singleton gives infeasibility for both colors.
2. Given agreement through singletons on the complementary side, the
   number of exceptional pairs is less than three. The only possibilities
   are two red elements with $y=10$ or two blue elements with $y=0$.
   Marking two red elements and requiring $y=10$ on that pair gives
   infeasibility.
3. With no exceptional pairs the equations are infeasible. For one
   exceptional blue pair, mark its two vertices. For two exceptional
   blue pairs sharing a vertex, mark their three vertices. In each
   case require all exceptions to lie inside the marked set and
   impose their total, one or two respectively. Both tests give
   infeasibility.
4. For two disjoint exceptional pairs, mark the vertices of the first,
   force it to be exceptional and allow the other only on unmarked
   blue vertices. Impose two exceptions in total. This too is infeasible.

This exhausts the cases for $p=3$.

## Five and seven with eight or eleven red vertices

The same checker excludes both counts. First, imposing $h(X)=11$
gives infeasibility. Thus $h(X)=5$. Given this, fewer than two
singletons are exceptional. Marking a blue singleton and requiring
it exceptional gives infeasibility. If there is exactly one, it
must therefore be red. Mark that vertex $u$ and require it to be
the unique exceptional singleton.

* For $p=8$ let $m$ count pairs containing $u$ and one blue vertex
  with $y=10$. The bound is $-m<-2$, so $m\ge3$. Mark also the blue
  endpoint of one of these pairs and require $y=10$ on that pair.
  The bound is now $m<3$, a contradiction.
* For $p=11$ let $s$ and $t$ count exceptional pairs containing
  and omitting $u$ respectively. The bounds are $-s<-10$,
  $-t<-1$ and $t<3$. Since $s\le11$ this forces $(s,t)=(11,2)$.
  Imposing these two totals gives infeasibility.

Thus there is no exceptional singleton. The next bound gives fewer
than one exceptional pair. With all complementary values fixed
through pairs, the equations are infeasible for both $p$.

## Five and seven with two red vertices

Use the [second checker](twored.py) with [its weights](twored.json).
At each rank $k=0,1,2$ in turn, given the complementary values at
lower ranks, it bounds the number of exceptional sets by a quantity
strictly below one. Hence $y=5-i$ through pairs.

### Forced triple sums

Write $R=(F+F^c)/3$, of degree at most four. For a degree-$d$
polynomial on $m$ bits its average on rank $k$ is polynomial in
$k$ of degree at most $d$, since a monomial of size $j$ has average
$\binom{k}{j}/\binom{m}{j}$. To interpolate a sum at a new rank,
divide each known rank sum by its rank size, interpolate the averages,
then multiply by the new rank size.

The resulting calculations are listed below. For the last two rows
fix one specified vertex present and use the remaining eleven bits.
All input ranks are determined by the values through pairs and their
complements.

| Table | Known ranks | Corresponding sums | New rank | Sum |
|---|---|---|---:|---:|
| $F$ | 0, 1, 2, 10, 11, 12 | 1, 14, 89, 1768, 352, 32 | 3 | 515 |
| $R$, red vertex present | 0, 1, 9, 10, 11 | 6, 64, 555, 116, 11 | 2 | 331 |
| $R$, blue vertex present | 0, 1, 9, 10, 11 | 11, 111, 508, 111, 11 | 2 | 508 |

Consequently on triples $\sum F=515$, $\sum iR=662$ and
$\sum R=(2\cdot331+10\cdot508)/3=1914$.

### Parity constraints

Call a triple flipped if $x-i$ is odd. For a fixed pair $e$, the
sum of $(-1)^i$ over flipped triples containing $e$ is zero modulo
three. Indeed the [neighbor congruence](../general/README.md)
gives eigenvalue $12-2a$ modulo three for $(-1)^h$. The reference
sign $(-1)^i$ has eigenvalue $12-2p$, congruent to the same number.
Subtract at $e$. The two functions agree at $e$ and its singleton
neighbors, so only flipped triples contribute, each with difference
$-2(-1)^i$.

Let $O_i$ count flipped triples with $i$ red vertices. The red
pair gives $O_2\equiv0\pmod3$. Summing the mixed-pair equations
gives $2O_2-2O_1\equiv0\pmod3$, hence $O_1\equiv0\pmod3$. At any
blue pair the number of flipped triples completed by a red vertex
is at most two and congruent to the number completed by a blue
vertex. Thus the former is at most the latter, giving $O_1\le3O_0$.

### Checking the populations

For $i=0,1,2$ in order, list all triples' states $(x,y)$ in
lexicographic order subject to the reflection congruence. There
are seven choices for each $i$. Write $z$ for the resulting
21 counts. The total in each block is $120,90,10$ respectively.
The checker certifies the following componentwise upper bounds
where they are smaller than the block totals.

| $i$ | Upper bounds |
|---:|---|
|0|120, 1, 16, 4, 5, 25, 2|
|1|3, 5, 90, 89, 0, 2, 9|
|2|3, 1, 10, 10, 0, 2, 4|

It also certifies $1114<\sum G<1203$ and
$7294<\sum G^c<8222$ on triples. Enumerate the three blocks
under these bounds, the three forced sums and the parity constraints.
The code groups the first block by $(\sum F,\sum R)$ and enumerates
the third block directly. In the middle block, once the other five
counts are chosen, the third and fourth counts are determined by
the total and the $\sum iR$ equation since their $R$ values are
six and four. The first block is then retrieved using the required
remaining sums. This leaves 29 candidate vectors.

For 24 vectors, imposing all 21 counts on the population equations
gives certified infeasibility. For each remaining vector, consider
a blue vertex $v$. Its incident triple counts form a vector $q$
bounded componentwise by $z$ with block sizes $36,18,1$. Its sum
of $R$ values is $508$. Let $o_i$ count its incident flipped
triples of each type. Summing the mixed-pair congruences at $v$
gives $o_1\equiv2o_2\pmod3$. Summing the blue-pair inequalities
there gives $o_1\le2o_0$. The checker enumerates all $q$ satisfying
these constraints. For each of the five candidates it verifies an
integer weight vector nonnegative on every such $q$ and strictly
negative on the vector with entries $(3-i)z_{i,x,y}$. This is
impossible since the latter is the sum of $q$ over all ten blue
vertices.

Thus $p=2$ is excluded. The congruence $p\equiv5\pmod3$ leaves
only $p=5$ in the five and seven case, proving the proposition.

Run `python -B more12.py` and `python -B twored.py` alongside
their JSON files and `twelve.py` with Python 3.10 or later.
Only the standard library is used.
