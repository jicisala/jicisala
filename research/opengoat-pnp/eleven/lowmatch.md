# Two disjoint blue pairs when a complementary exponent is seven

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the argument and integer certificates. This research note has not undergone peer review or formal verification.

Assume eleven coordinates with caps five and six, exactly two red
singletons and exactly three pairs whose exponents differ from their
red counts. A state means $(h(S),h(X\setminus S))$.

**Theorem.** If an incorrect pair has complementary exponent seven,
the other two incorrect pairs are disjoint. Each is blue of state
$(2,1)$. In particular the two nine-sets where $G=256$ coming from
these pairs have intersection of size seven. This applies whenever
an eight-set has exponent eight by the [eight-set theorem](peak2.md).

Use the [three-pair inventories](three2.md). All pairs have ordinary
parity. Either the red pair has state $(0,7)$ and there are two
incorrect blue pairs, both of state $(2,1)$, or the red pair has
state $(2,3)$ and the three incorrect blue pairs have states
$(2,1),(2,1),(2,7)$.

Suppose the two pairs of state $(2,1)$ share an endpoint. Partition
the coordinates into that endpoint, their two other endpoints, the
remaining six blue coordinates and the two reds. Use the
[population system](../higher/flowproof.md) on those blocks with
height at most eight. Impose the given red pair state and ordinary
pair parity. A pair has state $(2,1)$ exactly at composition
$(1,1,0,0)$. A triple with $a$ reds has $a(3-a)$ odd predecessors,
so impose the corresponding reflection residue.

Prescribe all eighteen inventory counts by summing over block
compositions with the same size and red count. For red pair state
$(0,7)$ forbid any blue pair of state $(2,7)$. In the other case
choose the composition of the unique blue pair of state $(2,7)$
from $(0,2,0,0),(1,0,1,0),(0,1,1,0),(0,0,2,0)$ and prescribe its
count as one and the other three counts as zero. This exhausts all
blue pairs outside the two already specified.

For the resulting equations and upper bounds $Mz\le b$ the
nonnegative population vector has total 1,024. Thus weights $w$
nonnegative on upper bounds, arbitrary on equalities, must satisfy
$wb\ge1024\min_j(wM)_j$. The [checker](lowmatch.py) uses [integer
weights](lowmatch.json) to show strict violations for every case.

| Red pair | Inventories | Inputs | Inequalities | Remaining |
|---|---:|---:|---:|---:|
| $(0,7)$ | 5 | 5 | 3 | 0 |
| $(2,3)$ | 39 | 156 | 20 | 0 |

Numerical optimization supplied the weights. Run `python -B three2.py`
and then `python -B lowmatch.py` in this directory. Verification uses
standard Python integer arithmetic. The test does not decide whether
the disjoint placements extend.
