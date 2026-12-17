# Two possible inventories at a high blue pair

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the argument and integer certificates.
This research note has not undergone peer review or Lean verification.

Take the [eleven-coordinate setting](three2.md) with integer degree caps
five and six, two red vertices forming $A$, nine blue vertices forming
$B$ and exactly three pairs whose first exponents differ from their red
counts. A state is $(x,y)=(h(S),h(X\setminus S))$. Let $W$ count the
blue triples with odd first exponent.

**Theorem.** Between 37 and 67 triples have first exponent of parity
different from the parity of their red count. Suppose a blue pair
has state $(2,7)$. Then the possibilities are contained in two rows.

| Inventory | $W$ | Blue triples of state $(2,7)$ | Eight-sets of exponent seven | Eight-sets of exponent zero |
|---|---:|---:|---:|---:|
| 10 | 25 | 8 | 9 | 2 |
| 23 | 40 | 3 | 3 | 0 |

Under this extra hypothesis, no eight-set containing both reds has
exponent zero. Every eight-set of exponent zero contains exactly one
red. None of exponent seven contains exactly one red.

We exclude inventories 12, 34 and 35 of the last list in
[the data](three2.json), reducing the [previous 23 inventories](high30.md)
to 20. The remaining possibilities have not been shown to exist.

## Three graphs

By the [high-pair calculation](surplus2.md#the-high-blue-pair), the
pair $E$ of state $(2,7)$ is unique and the two remaining incorrect
pairs are disjoint blue pairs of state $(2,1)$, called low. Write
$E=\{u,v\}$ and let $k$ count its vertices incident to a low pair.
The following table gives all possibilities up to relabeling. A
string of letters denotes one block and $D$ denotes the remaining blues.
The red vertices $r,s$ form separate singleton blocks after the blue
blocks in each full graph test.

| $k$ | Low pairs | Blue blocks |
|---:|---|---|
| 0 | $cd,ef$ | $uv,cd,ef,D$ |
| 1 | $uc,de$ | $u,v,c,de,D$ |
| 2 | $uc,vd$ | $u,v,c,d,D$ |

We use the [population equations and inequalities](../higher/flowproof.md)
with [height at most seven](peakfinal.md). In a full graph test,
prescribe each pair according to the graph, taking $(a,5-a)$ for any
other pair with $a$ red vertices. Fix all counts through triples by
color and state. Further data for each test are specified below.

## Inventory 12

By the [division into reds](blueeven.md), including the inequalities
in [the inventory analysis](three2.md), the counts for triples containing
exactly one red are forced up to exchanging $r,s$. The checker repeats
the division using the previous [enumerator](quiet2.py).

| Red | $(0,1)$ | $(0,7)$ | $(1,4)$ | $(2,3)$ | $(3,0)$ | $(3,6)$ |
|---|---:|---:|---:|---:|---:|---:|
| $r$ | 0 | 0 | 30 | 3 | 1 | 2 |
| $s$ | 0 | 1 | 30 | 5 | 0 | 0 |

Impose these counts in the three full graph tests. One inequality
for each graph suffices to exclude this inventory.

## Inventory 34

Use the [four-set calculation](orbit38.md) including the separation of
the two reds. It gives 207 records. The unique blue vertex $u$ for which
$A\cup\{u\}$ has state $(3,6)$ lies in both $E$ and a low pair.
Thus only $k=1,2$ need be considered.

Prescribe the data of each record. These include the triple counts
through $u$, both exponent histograms on the 36 four-sets containing
both reds, and the state histogram on the eight such sets through $u$.
Use only the four-set states allowed by the seven pairs of histograms
in that calculation. Also prescribe the one-red counts for $r$ both
globally and through $u$.

First take blue blocks $u,v,c,B\setminus\{u,v,c\}$ with separate
reds. Fix $uv$ high and $uc$ low. There are two low pairs in total.
Forbid any other low pair at $u$ or $c$, and prescribe $k-1$ low
pairs at $v$. Then apply the full graph test to the surviving records.

| $k$ | Test | Inputs | Integer inequalities | Remaining |
|---:|---|---:|---:|---:|
| 1 | Before marking the second low pair | 207 | 8 | 130 |
| 1 | Full graph | 130 | 11 | 0 |
| 2 | Before marking the second low pair | 207 | 4 | 135 |
| 2 | Full graph | 135 | 13 | 0 |

## Inventory 35

The high-pair calculation gives $k=1$. Apply the [three population
tests](high30.md#three-population-tests) already used for 30 and 32.
The first fixes the state counts on triples containing $E$ and those
containing $A$ and one endpoint of $E$. The second divides the reds
and orders the endpoint assignments, prescribing also the state on
$A\cup E$. The third imposes the full graph.

| Test | Inputs | Integer inequalities | Remaining |
|---|---:|---:|---:|
| 1 | 1,754 | 23 | 169 |
| 2 | 2,450 | 106 | 121 |
| 3 | 121 | 6 | 0 |

## Verification

After the [preceding checks](high30.md#verification), run
`python -B high34.py` in this directory using Python 3.10 or newer.
The [checker](high34.py) verifies [integer weights](high34.json)
using the standard library. For $Mz\le b$, with equality rows first,
nonnegative weights on inequality rows and unrestricted weights on
equalities, each nonnegative solution of total mass 1,024 requires
$wb\ge1024\min_j(wM)_j$. The tests discard records only on strict
violations. Numerical optimization helped find the weights.

The final counts follow by reading the remaining inventories.
Specifically, add odd blue, even one-red and odd two-red triple counts
to obtain the parity changes. For the eight-sets, count the second
exponents on complementary triples and interchange zero and two red
vertices.
