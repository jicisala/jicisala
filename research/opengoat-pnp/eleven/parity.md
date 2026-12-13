# Consequences of retaining pair parity

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [eleven-vertex notation](ranks.md). Say that a pair retains parity if $x\equiv i(S)\bmod2$, even when $x\ne i(S)$. No such assumption is made for triples.

**Theorem.** Suppose all pairs retain parity. If $G<256$ on every nine-set, then the split is fixed. With five red vertices there are at most ten wrong pairs, and at most five if none has $y=7$. In particular if there are at most three wrong pairs, a nonsplit example must have $G=256$ on a nine-set.

To see the equivalence of the height tests, reflection and the [height theorem](triangle8.md) with the [earlier reductions](../higher/flowproof.md) give the following states under pair parity.

| Pair | Correct | Incorrect |
|---|---|---|
| Red | $(2,3)$ | $(0,1),(0,7)$ |
| Mixed | $(1,4)$ | none |
| Blue | $(0,5)$ | $(2,1),(2,7)$ |

In particular every nine-set has $G\le256$, and equality holds exactly at $y=1$. At most three incorrect pairs implies parity agreement by the [graph argument](eight56.md#the-graph-of-parity-changes).

## Population inequalities

Use the [degree and neighbor inequalities](../higher/flowproof.md) with $h\le8$ and color blocks. For a marked same-color pair, put its endpoints together in a separate block. Retain only the pair states above. On triples the number of odd predecessors is $i(3-i)$, so use the corresponding reflection residue. The variables count states of complementary pairs, represented by their smaller set of size at most five. Their total is 1024.

For $Mz\le b$, permitting equality on specified rows, use integer weights $w$ nonnegative on inequality rows. For a cost vector $c$ and $L=10^{15}$,
$$
 Lcz\le wb-1024\min_j\big((wM)_j-Lc_j\big).
$$
The first five vectors in [parity.json](parity.json) give these strict bounds. For the first row use zero cost to certify impossibility. For the other four count incorrect pairs.

| $p$ | Additional exclusion | Upper bound strictly below |
|---:|---|---:|
|2|$y=1$ on pairs|0|
|5|$y=1$ on pairs|1|
|8|$y=1$ on pairs|3|
|5|none|11|
|5|$y=7$ on pairs|6|

Eight reds require [at least three wrong pairs](two56.md), so with $y=1$ excluded only five reds remain. Their pairs are all correct, giving the split by the [pair theorem](../mixed/pairs11.md).

## Five reds, at most two incorrect pairs

Record $q=(b,c,d,e)$ counting respectively the wrong blue pairs with $y=1,7$, followed by the wrong red pairs with $y=1,7$. Concatenate the two inventories of triples in the order $L_0,L_2$ of the [rank computation](ranks.md). Add each of these 17 specified counts as an equality. For each color with a nonzero entry in $q$, mark a pair of that color and require that particular error state. If both errors of this color occur, test both markings separately. Only the right sides of these systems change, so one vector of weights can exclude many proposed inventories.

The 1,063 initial rows reduce to 234 without marks, 98 after testing blue marks and 71 after red marks. There is one ordinary row. Among the rest, 4 have $q=(0,0,2,0)$, 40 have $q=(1,0,0,1)$, and 26 have $q=(1,1,0,0)$. The next calculations separate the triples by color.

## Red incidences

Let $R=(F+F^c)/3$. It is complement-symmetric of degree at most four. Let $R_j$ denote its rank sums, $s_v$ the sum on pairs through vertex $v$, and $R_{3,v}$ the sum on triples containing $v$. On the other ten coordinates $D(U)=R(U\cup\{v\})-R(U)$ is antisymmetric of degree at most three. Cubic interpolation at ranks $0,1,9,10$ gives the rank-two sum as minus 21 times the empty value plus six times the singleton sum. Consequently
$$
 R_{3,v}=R_2-s_v-21(R(v)-11)+6(s_v-R_1+R(v))
        =5s_v+R_2-345-15R(v)
$$
since $R_1=96$. Here $R(v)$ abbreviates $R(\{v\})$. Directly,
$$
 R_2=385-9b+33c-3d+39e,\qquad
 \sum_{v\text{ red}}s_v=260-6d+78e.
$$
Therefore the sum of $R$ over all triples weighted by red multiplicity is fixed.

Also, the number of odd triples containing exactly two reds is divisible by three. Each red pair has two odd predecessors and an even exponent, so the number of odd extensions is zero modulo three. Summing over red pairs counts all-red triples three times. On blue pairs the number of odd extensions is two modulo three. There are 15 blue pairs, giving the same divisibility for triples with one red vertex.

Select a subinventory of size 10 from $L_0$ for the all-red triples, and one of size 60 from $L_2$ for the triples with two reds. Check the weighted sum and both congruences. The 18,066 divisions obtained this way are tested with the two extra subinventories appended as equality rows. The 270 vectors in [split.json](split.json) leave 6,087 divisions, respectively 1 ordinary and 10, 5,852, 224 in the three nonstandard cases above. These are candidates under necessary tests. They need not be realizable.

Run `python -B parity.py` with the [checker](parity.py), [ranks.py](ranks.py) and the adjacent data in the repository layout. The shared [matrix builder](../higher/flowproof.py) accepts an explicit partition into color blocks. The verification uses only standard Python integer arithmetic. Numerical optimization was used to find the weights.
