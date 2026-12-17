# At least three high blue triples when a high blue pair occurs

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the arguments and the integer
certificates. This note has not been peer reviewed or verified in Lean.

Use the [eleven-coordinate setting](three2.md) with integer degree caps
five and six, two red vertices forming $A$, nine blue vertices forming
$B$ and exactly three pairs with first exponent different from their red
count. A state is $(x,y)=(h(S),h(X\setminus S))$.

**Theorem.** Suppose a blue pair has state $(2,7)$. Then the number
of blue triples of state $(2,7)$ is three, six or eight. Thus at least
three eight-element inputs have exponent seven. The number $W$ of blue
triples of odd first exponent is 25, 31 or 40.

The [previous 25 inventories](quiet2.md) reduce to 23 necessary
possibilities. We do not establish existence in any of them.

## The high pair and its extensions

By the [high-pair calculation](surplus2.md#the-high-blue-pair)
and [inventory 38 exclusion](orbit38.md), the possible indices in
the final list of [the data](three2.json) are
$10,12,23,30,32,34,35$. The high pair $E$ is unique. The other two
incorrect pairs are disjoint blue pairs of state $(2,1)$, called low.
For both 30 and 32 the high-pair calculation gives exactly one
endpoint of $E$ lying in a low pair. Write $E=\{u,v\}$, and the low
pairs as $\{u,c\}$ and $\{d,e\}$, with five distinct blue vertices.

For each of 30 and 32 enumerate the counts by state for the seven
blue triples containing $E$, the two one-red triples containing $E$
and the two triples $A\cup\{w\}$ for $w\in E$. Each group uses a
submultiset of the prescribed global inventory. The number of odd
first exponents in the first two groups together must be two modulo
three, by the [neighbor rule](few.md) at $E$. Indeed the two
predecessors and $E$ itself have even exponent. We apply the first
population test below to these records.

## The four-set through the high pair and both reds

For a surviving record divide the global one-red triple counts between
the two reds $r,s$ using the [red division test](blueeven.md), including
the inequalities from the [original inventories](three2.md).
Order the two vectors lexicographically in the state order of
[the earlier division checker](quiet2.py). Enumerate which of the two
triples through $E$ with one red uses $r$. Require that the assignment
respects both vectors. Also assign the two triples through $A$ above
to $u,v$ in every possible order.

There are now four known predecessor states of $A\cup E$. Let $z$
count their odd first exponents. Enumerate states $(x,y)$ at $A\cup E$
with $0\le x\le4$, $0\le y\le7$ and $x+y$ odd. Reflection requires
$z\equiv (x+5-y)/2$ modulo three when $x$ is even and
$z\equiv 4-(x+5-y)/2$ when $x$ is odd.

## Three population tests

Use the [population equations and inequalities](../higher/flowproof.md)
with [height at most seven](peakfinal.md). In every test prescribe
the inventory through triples, the high pair, the number of low pairs
and that exactly one low pair meets $E$. Fix the three groups of triple
counts on the high pair described above. In the second and third tests
also impose the divided counts, the assigned states at $E\cup\{r\}$
and $A\cup\{u\}$, and the state at $A\cup E$. For each of the first
two assigned states we use its index in the corresponding list as a
single prescribed statistic. Its composition occurs once.

1. Use blocks $E,B\setminus E,A$.
2. Split $E$ into $u,v$ and $A$ into $r,s$. Forbid a low pair at $v$.
3. Split $B\setminus E$ into $\{c\},\{d,e\}$ and the four other
   vertices. Prescribe every blue pair by the specified graph.

| Inventory | Test | Inputs | Integer inequalities | Remaining |
|---|---:|---:|---:|---:|
| 30 | 1 | 2,985 | 5 | 7 |
| 30 | 2 | 79 | 14 | 15 |
| 30 | 3 | 15 | 5 | 0 |
| 32 | 1 | 3,835 | 5 | 19 |
| 32 | 2 | 104 | 12 | 0 |

In the surviving inventories the ordered pairs of counts
$(\#\text{ blue triples of state }(2,7), W)$ are respectively
$(8,25),(8,31),(3,40),(8,25),(6,31)$ at indices $10,12,23,34,35$.
This proves the theorem.

## Verification

After the [preceding checks](quiet2.md#population-checks), run
`python -B high30.py` with Python 3.10 or newer in this directory.
The [checker](high30.py) verifies [integer weights](high30.json)
using only the standard library. For $Mz\le b$ with an initial
block of equalities, nonnegative populations $z$ of total mass
1,024 require $wb\ge1024\min_j(wM)_j$ when the weights $w$ on
inequality rows are nonnegative. The checker discards records only
on strict violations. Numerical optimization helped find weights.
