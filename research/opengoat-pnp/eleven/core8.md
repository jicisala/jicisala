# The exceptional red pair lies in exactly two triples of complementary exponent seven

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the calculation. This note has not undergone peer review or formal verification.

Use the [eight-red case with three changed pairs](three8.md). Let $E$ be
the unique red pair of state $(0,7)$, and let $B$ be the three blue
vertices. The other two changed pairs have state $(0,1)$.

**Theorem.** At least one of those two pairs is disjoint from $E$.
Exactly two triples have complementary exponent seven and both contain
$E$. The state on $B$ is $(0,5)$ or $(1,6)$. Only the first four
inventories in the previous table remain possible. These restrictions
leave existence undecided.

## Seven even red triples

For each red pair $P$ write $d_P$ for its number of even all-red
extensions. Its number of odd extensions by blue vertices is congruent
to $d_P$ modulo three by the neighbor law, since there are six other
reds. When exactly seven all-red triples are even, the 154 cases of the
previous test give just six odd triples with two reds. Consequently
$$
  6\ge\sum_P(d_P-3\lfloor d_P/3\rfloor)
    =21-3\sum_P\lfloor d_P/3\rfloor.
$$
If $d_P=6$, any other pair occurs in at most one of those six triples
and in at most one further even red triple. The floor sum would be two.
Thus there must be five distinct pairs each in at least three of the
seven triples.

No five edges have fifteen incidences in seven distinct triples.
Without a triangle each contributes at most two edges. With two
triangles the five edges form two triangles sharing an edge. Only four
triples on their four vertices can contribute more than one edge, so
the total is at most $3+3+2+2+3=13$. With just one triangle there are
at most eight unordered pairs of incident edges. Start with its three
and add the remaining two edges in order. The first adds at most two
such pairs. The next adds at most three since its endpoints are
nonadjacent in the current graph. At most one
endpoint is a triangle vertex, accounting for two incident edges,
and the fourth edge can meet the new edge only once. Of the eight
pairs at most five are outside the triangle. Hence at most five further
triples can contain two edges, giving at most $3+2\cdot5+1=14$.
This excludes 36 cases.

## Counting at the ends of $E$

Of the remaining cases, 33 either have one of the last two inventories,
have both other changes meeting $E$, or have $B$ outside the two
stated options. For the other 85 cases the triple conclusion follows
directly from the two counts of complementary exponent seven in the
inventory and in the extensions of $E$.

Use $A,C,H,u,v,t$ from [the preceding test](three8.md).
Count triples avoiding $E$ entirely by sublists
$a\le A-u$, $c\le C-v$, $h\le H$ of sizes $20,45,18$.
These are the counts of each color type containing respectively
three, two and one reds among the other six reds and three blues.
Summing the vertex formula at the two ends gives
$$
 R(A)+R(C)+R(H)-R(a)-R(c)-R(h)+R(u)+R(v)=804-15t.
$$
Indeed each end contributes $322-115+195=402$ before subtracting
15 per incident change of state $(0,1)$.

At a red vertex let $l,m,n$ count incident odd triples with three,
two and one reds. Summing the neighbor law over the seven incident
red pairs gives $2l+m\equiv0\pmod3$. Summing over the three mixed
pairs gives $m+2n\equiv0\pmod3$. Thus all three counts agree modulo
three. At the two ends combined, require equal odd counts modulo
three in $A+u-a,C+v-c,H-h$.

These tests give 10,998 rows. Add the three new lists as equalities to
the preceding model on blocks of sizes $(2,6,3)$. The same
[integer certificate test](red8.md#integer-inequalities) with
24 weight vectors leaves 56 rows. For each state occurring in $u$,
mark a red vertex outside $E$ extending it to that state. Use blocks
of sizes $(2,1,5,3)$ and prescribe that one triple. Of the 224 resulting
tests a single further weight vector excludes 56, at least one
required extension in each row.

Run `python -B core8.py` from this directory with Python 3.10 or later.
The [checker](core8.py) verifies the previous reduction and the
[25 integer inequalities](core8.json). Numerical optimization was
used to find the weights. Verification uses integer arithmetic.
