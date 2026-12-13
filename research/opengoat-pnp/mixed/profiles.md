# Triple populations at caps five and seven

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the proof and checked the integer certificates.
The result has not undergone peer review or formal verification.

Assume the [twelve-coordinate hypotheses](twelve.md) for $(a,b)=(5,7)$
and agreement on all pairs. The [singleton-count theorem](more12.md)
gives five red vertices and seven blue ones. For a set $S$ put
$i=|S\cap A|$, $k=|S|$, $x=h(S)$ and $y=h(S^c)$. On triples call
$(i,5-i)$ standard and $(3-i,2+i)$ swapped.

**Theorem.** Unless the table splits, between 17 and 110 triples
disagree with $x=i$. Between 7 and 21 triples are neither standard
nor swapped, including at least one with $y\ge6$. The counts of
the various nonstandard states must lie in a list of 301 vectors
in 14 groups. These are necessary tests. Existence of any extension
of a surviving vector remains open here.

## Initial values and interpolation

Use the [population equations](twelve.md) with $L=2$.
The [checker](profiles.py) and [integer weights](profiles.json)
give a strict upper bound of one on the number of exceptions to $x+y=5$ at $k=0$, and then
at $k=1$ given equality at $k=0$. At $k=2$ reflection gives
$x+y\equiv5\pmod6$, so an exception would require $x+y=11$
and at least one red vertex. Mark a single such pair by distinguishing
its red and blue vertices as groups. For each possible red count
$1,2$ the equations with that exception imposed are infeasible.
All these checks use the same integer inequality as the
twelve-coordinate note, with scale $10^{13}$ and mass $2048$.

Let $f=F-2^i$, $g=G-2^{k-i}$ and $R=(f+f^c)/3$, where a superscript
$c$ means evaluation on the complement. The degree caps are $5,7,4$
respectively. All three vanish at ranks $0,1,2,10,11,12$. A degree-$d$
table on $m$ bits has rank averages polynomial of degree at most $d$,
since a monomial of size $j$ averages to $\binom{k}{j}/\binom{m}{j}$.
Thus $f$ sums to zero on every rank. For any fixed vertex present,
$R$ on the remaining eleven bits has zero rank averages at
$0,1,9,10,11$. All its rank sums vanish too. In particular, summing
over triples,
$$
 \sum f=\sum f^c=\sum R=\sum iR=0,\qquad
 \sum_{S\ni v}R(S)=0\quad\text{for every vertex }v.
$$

## Two divisibilities modulo seven

The rank polynomial $U(z)=\sum_{S\subseteq X} g(S)z^{|S|}$ satisfies
$$
 U(z)=z^3(1+z)^5(u+vz),\qquad u=\sum_{|S|=3}g(S),\qquad
 v=\sum_{|S|=3}g^c(S).
$$
Indeed a monomial of size $j$ contributes $z^j(1+z)^{12-j}$, and
$g$ vanishes outside ranks three through nine. In the field of seven
elements, $F^3=1$ pointwise. As $FG=2^k$ we have
$F^2-(2^i)^2\equiv2^{-k}g$. The left side has degree at most ten,
so its rank polynomial is divisible by $(1+z)^2$. Therefore
$U(z/2)$ has a double root at $-1$. At that point neither $z/2$
nor $1+z/2$ vanishes, forcing
$$
 u\equiv v\equiv0\pmod7.
$$

## The first enumeration

Order the 24 nonstandard states by $(i,x,y)$ starting at index zero.
The following are the pairs $(x,y)$ permitted by reflection in that
order and the certified upper bounds on their multiplicities.
The bound ten at index 21 follows from the number of all-red triples.
For each other bound $m$ the checker verifies a strict upper bound
$m+1$ on the count. All remaining population tests use $x+y=5$
through pairs.

| $i$ | $(x,y)$ | Upper bounds |
|---:|---|---|
|0| $(1,0),(1,6),(2,1),(2,7),(3,2),(3,8)$ | 5, 7, 9, 2, 12, 1 |
|1| $(0,1),(0,7),(2,3),(2,9),(3,0),(3,6)$ | 12, 2, 87, 0, 5, 3 |
|2| $(0,1),(0,7),(1,4),(2,9),(3,0),(3,6)$ | 12, 1, 64, 0, 5, 3 |
|3| $(0,5),(1,0),(1,6),(2,1),(2,7),(3,8)$ | 7, 5, 2, 10, 1, 0 |

In particular each remaining nonstandard state has $x\ne i$.
Use three statistics on triples,
$$
 D=\frac{f^c+4f}{9},\qquad H=\frac{g+f}{3},\qquad
 P=\frac{g+g^c+5(f+f^c)}{9}.
$$
They vanish on standard and swapped triples. If those were the only
states, every swap would have $R=-f$ and $(3-2i)f>0$. This contradicts
$\sum f=\sum iR=0$ unless there are no swaps, in which case the
[three-point criterion](twelve.md) gives a split.

On the remaining states of positive upper bound, direct substitution
gives the following nine groups and values. The last column records
additional upper bounds certified on the combined counts.

| Indices | $D$ | $H$ | $P$ | Bound |
|---|---:|---:|---:|---:|
|0,19|−3|−1|38|6|
|1,20|4|−1|17|7|
|2,21|−2|−1|11|16|
|3,22|12|−1|53|2|
|5|28|0|126|1|
|6,12|−2|1|17|12|
|7,13|12|1|59|2|
|10,16|1|1|48|5|
|11,17|8|1|27|3|

Four final certificates bound the number of positive-$P$ triples
by 22, the number with $y\ge6$ by 7, the number with $y\le1$ by
16 and $\sum P$ by 297. The checker enumerates the nine combined
counts, using these bounds, $\sum D=0$, $\sum H\equiv\sum P\equiv0$
modulo seven and at least one positive-$P$ triple. The two congruences
follow from the preceding divisibilities since $3,9$ are units.

Expand each combined count into individual state counts. For the
swapped states at indices $4,8,14,18$ write the counts as $a,b,c,d$.
If $U,V$ are the contributions of the other states to $\sum f$
and $\sum iR$, the two equations give
$$
 2b=-V-2U-14a-7d,\qquad 2c=-V-U-7a-14d.
$$
Enumerate $a,d$ and check these formulas, the count bounds, and the
available numbers $35,105,70,10$ of triples of each color composition.

Call a triple flipped when $x-i$ is odd and let $O_i$ count flips
with $i$ reds. At each pair the sum of $(-1)^i$ over incident flipped
triples is zero modulo three by the
[neighbor congruence](../general/README.md), subtracting the standard
table and using agreement through pairs. Summing over blue pairs and
over red pairs gives $3O_0-O_1\equiv O_2-3O_3\equiv0$. Also
$f\equiv(-1)^i$ on flipped triples and $f\equiv0$ elsewhere modulo
three. Thus $\sum f=0$ forces $O_0\equiv O_3$. These tests leave
448 population vectors.

## The individual vertices

The [second checker](links5.py) uses the graph at a vertex $v$ with
edges the pairs completing $v$ to a flipped triple. For each vertex
in this graph its degree within its color and its degree across
colors agree modulo three, by the pair congruence. There are $n,m$
remaining vertices of the two colors, with $(n,m)=(4,7)$ for a red
$v$ and $(5,6)$ for a blue one.

For each color enumerate nonincreasing internal degree lists $d$
of even total on its $n$ vertices, with entries from zero to $n-1$.
For each $l$, require
$$
 \sum_{j=1}^l d_j\le l(l-1)+\sum_{j>l}\min(l,d_j).
$$
Indeed the first $l$ vertices receive at most $l(l-1)$ incidences
among themselves and the indicated contributions from outside.
Enumerate cross degrees from zero to $m$ congruent to the corresponding
internal degrees and then sort. For sorted cross lists $s,t$ on
the two sides require equal totals and
$\sum_{j=1}^l s_j\le\sum_j\min(l,t_j)$, by counting edges from the
first $l$ vertices. Only necessity of these tests is used.
They leave 402 and 451 possible edge-count triples respectively,
ordered by red-red, mixed and blue-blue edges.

For a global vector $z$ enumerate the incident count vector $q$
at one vertex. The total numbers of incident triples of each color
composition are $(0,21,28,6)$ at a red vertex and $(15,30,10,0)$
at a blue one. Require $0\le q\le z$ and that the remaining standard
triples fit these totals both at the vertex and away from it.
Choose the nonswapped counts, the possible outer swap count
($i=3$ for red, $i=0$ for blue) and the $i=1$ swap count. Solve
for the $i=2$ swap count using $\sum_{S\ni v}R(S)=0$, since $R=2$
on that state. Keep only vectors whose flipped triples give one
of the permitted graph edge counts.

The sum of $q$ across the five red vertices must equal $z$ weighted
entrywise by $i$. Across the seven blue vertices it must equal $z$
weighted by $3-i$. Search these two decompositions separately, allowing
repetition. At each step keep only vectors no larger than the residual
target. For each component the target must lie between the number of
remaining terms times the minimum and maximum available entries.
Choose a positive component and branch over vectors positive there,
since one such summand can always be taken first. A zero target needs
either no terms or an available zero vector.

These tests leave 301 vectors in 14 groups. The total number of
nonstandard triples ranges from 17 to 110. The positive-$P$ counts
range from 7 to 21 and every group has a positive count with $y\ge6$.
The checks use no assumption of symmetry of the underlying table.

Run `python -B profiles.py` and `python -B links5.py` alongside
`profiles.json`, `more12.py` and `twelve.py` with Python 3.10 or later.
Both programs use only the standard library.
