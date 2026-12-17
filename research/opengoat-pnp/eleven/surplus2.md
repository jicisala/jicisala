# A strict excess on blue pairs with two red vertices

Published by 宋尚儒 (Shangru Song)

OpenAI Codex developed and checked the argument and the integer
certificates. This research note has not undergone peer review or
formal verification.

Use the [eleven-coordinate problem](three2.md) with degree caps five
and six, two red vertices and exactly three pairs whose exponent
differs from their red count. Write $(x,y)=(h(S),h(X\setminus S))$.
Call an incorrect pair high when $y=7$. Let $W$ count all-blue triples
with odd $x$, and let $V$ count one-red triples with even $x$.

**Theorem.** We have $3W-V\ge6$. A high pair improves this to $39$.
A high blue pair improves it to $45$. The 63 earlier inventories
reduce to the following 28 necessary possibilities. Existence remains
open in each row.

| Red pair | High blue pairs | Inventories | Lower bound on $W$ | Lower bound on $3W-V$ |
|---|---:|---:|---:|---:|
| $(0,1)$ | 0 | 7 | 13 | 6 |
| $(0,7)$ | 0 | 4 | 22 | 39 |
| $(2,3)$ | 0 | 9 | 13 | 18 |
| $(2,3)$ | 1 | 8 | 25 | 45 |

For a blue pair $P$ let $w_P,v_P$ count triples of the respective
types containing $P$. By the [neighbor equations](few.md#marking-one-blue-vertex)
$w_P-v_P$ is divisible by three. It is nonnegative since $v_P\le2$.
Thus $3W-V=\sum_P(w_P-v_P)$, giving a direct interpretation of the
bounds. In particular, some blue pair belongs to at least three
odd all-blue triples.

## The high blue pair

Use zero-based indices separately in the three lists in
[the inventory data](three2.json). The [height result](peakfinal.md)
gives $h\le7$, so omit every inventory whose entry of index 7,
counting blue triples of state $(3,8)$, is positive. This leaves 39
inventories. In the last list 16 have a high blue pair $E$. The red
pair has state $(2,3)$ and the other two incorrect pairs $P,Q$ are
blue of state $(2,1)$ and [disjoint](lowmatch.md).

Let $b=|E\cap(P\cup Q)|$. Up to permutation, the three cases below
exhaust the possibilities. For $b=2$ the endpoints of $E$ lie on
different low pairs because $E$ differs from both. In the table
letters represent distinct blue vertices, $D$ denotes all remaining
blues and $A$ is the block of both reds.

| $b$ | $E$ | $P,Q$ | Blocks | Inequalities | Remaining indices |
|---:|---|---|---|---:|---|
| 0 | $ef$ | $ab,cd$ | $ab,cd,ef,D,A$ | 9 | 10, 12, 23, 34 |
| 1 | $ac$ | $ab,de$ | $a,b,c,de,D,A$ | 6 | 10, 12, 23, 30, 32, 34, 35, 38 |
| 2 | $bc$ | $ab,cd$ | $a,b,c,d,D,A$ | 8 | 10, 12, 23, 34, 38 |

Apply the [population system](../higher/flowproof.md) with these
blocks. Start with height bound eight and omit states with $y>7$.
Fix the pair states above and $(a,5-a)$ for every other pair with
$a$ reds. A triple with $a$ reds has $a(3-a)$ odd predecessors,
so impose that residue in reflection. Prepend the eighteen inventory
counts as equalities, summing all block compositions of the given
size and red count. The [graph checker](graph2.py) uses
[integer inequalities](graph2.json) to give the three rows.

## Three further exclusions

For red-pair state $(0,1)$ test inventory 7. For state $(2,3)$
test inventories 44 and 46. There is no high blue pair in these
three inventories. Write $p$ for the number of incorrect blue
pairs. They all have state $(2,1)$.

Repeat the [one-vertex calculation](few.md#marking-one-blue-vertex)
for a marked blue vertex $i$, now allowing $0\le d\le p$ incident
incorrect pairs. With $R=(2^x+2^y)/3$ and $L,H$ its total on
singletons and pairs respectively, its pair sum at $i$ is
$100-9d$. Its triple sum at $i$ is consequently
$$
 H+5(100-9d)-6L+66 .
$$
A star consists of $d$ and the counts of each triple state through
$i$, by red count. Use the three totals $28,16,1$ and bound each
entry by the corresponding global count. Let $w_i,v_i$ count
triples of the two types in the theorem at $i$, and let $u_i$
be the parity of $x$ on $A\cup\{i\}$. Impose the same conditions
as in that calculation,
$$
 v_i\equiv2u_i,\quad w_i\equiv u_i\pmod3,\qquad
 0\le 2w_i-v_i\le3W-V.
$$
In particular, the inequality follows by summing $w_P-v_P$
over just those blue pairs containing $i$.

Apply the population test on blocks $\{i\},A,B\setminus\{i\}$,
where $B$ denotes all nine blues. Use height bound eight, fix the
red pair, require ordinary pair parity and impose the same triple
reflection condition. The checker omits high blue pair states
for $(0,1)$ and fixes their counts at zero for $(2,3)$. Prescribe
all counts through rank three as equalities. For triples through
$i$ use the star and away from $i$ subtract it from the inventory.
For blue pairs through $i$ the counts of incorrect and correct
states are $d,8-d$ respectively. All other counts are immediate.

| Red pair | Index | Stars | Inequalities | Stars left |
|---|---:|---:|---:|---:|
| $(0,1)$ | 7 | 456 | 35 | 226 |
| $(2,3)$ | 44 | 114 | 5 | 53 |
| $(2,3)$ | 46 | 88 | 3 | 59 |

The nine stars must sum to a vector $t$ with first entry $2p$
and entry $(3-a)n$ for each triple state of count $n$ with $a$
reds. The [star checker](excess2.py) verifies a final weight vector
$c$ for each row satisfying $c\cdot t<9\min_v c\cdot v$ over surviving
stars $v$. Thus all three inventories are impossible.

## Verification

For either population test write the constraints as $Mz\le b$
with an initial block of equalities. The weights $w$ are
nonnegative on upper bounds. Nonnegativity and total mass 1,024
require $wb\ge1024\min_j(wM)_j$. The checkers discard cases only
on strict violations, using the graph data above and the
[star data](excess2.json). Numerical optimization helped find
the weights. Verification uses standard-library integer arithmetic.

Run the earlier checks for [height](peakfinal.md) and
[disjointness](lowmatch.md), including the [inventories](three2.md).
Then run the three commands below in this directory. The
[final check](surplus2.py) computes the counts and lower bounds
from the surviving inventories.

~~~sh
python -B graph2.py
python -B excess2.py
python -B surplus2.py
~~~
