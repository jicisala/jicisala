# Height eight forces at least four incorrect pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the argument and integer certificates. This research note has not undergone peer review or formal verification.

Work in the [eleven-coordinate setting](ranks.md), with degree caps
five and six. A red coordinate has singleton exponent one. A pair is
incorrect if its exponent differs from its number of red coordinates.
Write $(x,y)$ for the exponents on a set and its complement.

**Theorem.** If at most three pairs are incorrect, every exponent is at
most seven. Consequently any value of eight forces at least four
incorrect pairs.

At most two incorrect pairs already imply a [fixed split](README.md),
with maximum five. For exactly three incorrect pairs the result is
known for [five reds](apex.md) and [eight reds](three8.md). It remains
to prove the two-red case. The statement leaves open the existence
of a nonsplit table of height at most seven.

## The marked pairs

By the [height bound](../higher/flowproof.md) we have $h\le8$,
$h(X)=5$ and $y=5-x$ at singletons. All pairs have ordinary parity
and complementary exponent at most seven by the [three-pair
inventories](three2.md). Thus an eight can only occur at an eight-set
$U$. Assume there is such a set and let $T=X\setminus U$.

By the [eight-set theorem](peak2.md) this $T$ is the unique triple of
state $(3,8)$, is all blue and contains the unique high pair $E$ of
state $(2,7)$. Denote the third vertex by $c$. The two other incorrect
pairs are blue pairs of state $(2,1)$, called low pairs here. They
are [disjoint from one another](lowmatch.md). Every other pair has
state $(a,5-a)$ with $a$ its red count.

Call $v\in U$ deficient if $y<7$ on $T\cup\{v\}$. The [seven-subset
result](rim2.md) says there is at most one such vertex. Every
extension of $T$ has even first exponent and at least one has state
$(4,7)$. The [vertex result](vertex2.md) leaves only indices
15, 16, 27 and 37 in the last list of [inventories](three2.json).
At least one low pair meets $T$. If a deficient vertex exists, at
least one low pair meets $E$.

## Six placements

In the following table $E=\{e,f\}$ and $p,q,r$ name distinct blue
vertices of $U$ as needed. Blocks separated by commas consist of
blue vertices, followed by the single block of both reds. In each row
$D$ denotes the block of all remaining blues.

| Case | Low pairs | Blocks | Inputs | Integer inequalities |
|---|---|---|---:|---:|
| 0 | $cp,qr$ | $ef,c,p,qr,D,A$ | 4 | 3 |
| 1 | $ec,pq$ | $e,f,c,pq,D,A$ | 16 | 3 |
| 2 | $ec,fp$ | $e,f,c,p,D,A$ | 16 | 7 |
| 3 | $ep,cq$ | $e,f,c,p,q,D,A$ | 20 | 10 |
| 4 | $ep,qr$ | $e,f,c,p,qr,D,A$ | 20 | 3 |
| 5 | $ep,fq$ | $e,f,c,p,q,D,A$ | 20 | 6 |

To see completeness, if neither low pair meets $E$, one contains $c$,
giving case 0. If a low pair lies in $T$ it is $ec$ after relabeling.
The other avoids $T$ or contains $f$, giving cases 1 and 2. Otherwise
one may take $ep$ as the first pair. The second contains $c$, avoids
$T$ or contains $f$, giving cases 3, 4 and 5.

## Counting extensions

Use the [population equations and inequalities](../higher/flowproof.md)
on each block system with height bound eight. Prescribe the pair states
above. A triple with $a$ reds has $a(3-a)$ odd predecessors, so use
this residue in reflection. Prescribe state $(3,8)$ exactly at $T$.
Impose the even first exponents and the two extension bounds above.

For each composition of size four or five containing $T$, strengthen
the predecessor bounds. At a set $S$ in that composition, put $k=|S|$,
$r=(x+5-y)/2$, and let $w$ be the least nonnegative residue modulo
three of $r$ for even $x$ or $k-r$ for odd $x$. Reflection requires
the number of immediate predecessors of odd first exponent to be $w$
modulo three. For $k=4$ it lies in $[1,4]$ because $T$ is odd. For
$k=5$ it lies in $[0,3]$ because the two predecessors containing
$T$ are even. Take the smallest and largest numbers in that interval
of the required residue. Sum both bounds over the composition. Count
the same incidences by extending each odd predecessor in the missing
block in all possible ways.

Finally, impose the eighteen entries of each inventory. Prescribe
either no deficient vertex or one in a specified block of $U$. Case
0 permits only the former since both low pairs avoid $E$. This gives
the 96 inputs in the table.

For a population vector $z$ satisfying these equalities and upper
bounds $Mz\le b$, its nonnegativity and total 1,024 force
$wb\ge1024\min_j(wM)_j$ for every $w$ nonnegative on upper bounds.
The [checker](peakfinal.py) verifies a strict violation for each
input using [32 integer weight vectors](peakfinal.json), ruling out
all six placements.

Run the prior checks in [vertex2.md](vertex2.md#verification) and
[lowmatch.md](lowmatch.md) and then `python -B peakfinal.py`.
Numerical optimization helped find the vectors. Verification uses
only Python integer arithmetic.
