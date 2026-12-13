# Three changed pairs with eight red vertices

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the argument and checked the integer certificates.
This research note has not undergone peer review or formal verification.

Use the [eleven-coordinate setting](eight56.md) with caps five and six,
eight reds and three blues. A pair is changed when its exponent differs
from the number of reds in the pair.

**Theorem.** If exactly three pairs are changed, all three are red.
Two have state $(0,1)$ and one has state $(0,7)$, where the second
entry is the exponent at the complement. Moreover $h\le7$ on the entire
cube. The proof leaves six possible triple inventories, listed below.
Existence remains open in these cases.

By the [height bound](triangle8.md) we have $h\le8$.
Any [change in pair parity](eight56.md#the-graph-of-parity-changes)
requires at least four changed pairs. Consequently the
[two exceptional red state theorem](red8.md) applies. Use its
notation, with $q=(a,b,r,s)$ counting changes in the order
blue $(2,1),(2,7)$ then red $(0,1),(0,7)$.
Since $rs>0$, we start with just
$(0,0,2,1),(0,0,1,2),(1,0,1,1),(0,1,1,1)$.

## Counts from triples

Use the [inventory, division and allocation tests](red8.md).
An inventory records the counts of the seven monochromatic states
and six mixed states. A division also specifies the all-blue triple
and the counts on triples with one red. Write $A,C,H$ for the lists
of state counts on triples containing respectively three, two and one
reds. Use $R=(F+F^c)/3$ and write $R(u)$ for its sum on a count list
$u$. Let $L_j(u)$ and $U_j(u)$ be the sums of the $j$ smallest and
$j$ largest $R$ values there, with multiplicity. The letter $D$ denotes
the sum of $R$ over pairs as in the previous calculation.

For $s=2$ use the blue allocation test. In the only division passing
that test, exactly two all-red triples have state $(3,8)$. For each
intersection size $d=0,1,2$ put the two differences, the intersection,
the remaining reds and the blues into separate blocks of sizes
$(3-d,3-d,d,2+d,3)$, omitting a zero block. Require both triples
to have complementary exponent eight. Each intersection size is
excluded by one integer inequality.

For $s=1$ distinguish the unique red pair $E$ in state $(0,7)$.
Record the number $t\in\{0,\ldots,r\}$ of red changes of type $(0,1)$
meeting $E$. The two ends of $E$ form one block. In the cases with
a changed blue pair, first use the three individual blue labels and
then mark the changed blue pair as a block alongside $E$. For $b=1$
also require a blue allocation.

If there is an all-red triple with complementary exponent eight,
choose a vertex in it outside $E$. The sum on its incident triples
is at most $D-115$ by the [vertex formula](red8.md#splitting-the-counts-by-color).
These triples consist of 21 from $A$, 21 from $C$ and three from $H$.
Removing the chosen triple from $A$ to obtain $A'$ gives
$$
 88+L_{20}(A')+L_{21}(C)+L_3(H)\le D-115.
$$

Finally choose sublists $u\le A$ and $v\le C$ of sizes six and three
for the triples containing both ends of $E$. Their combined number
of odd exponents must be divisible by three, by the neighbor law
at $E$. Sum the vertex formula at both ends. The common triples
occur twice. Another 30 triples in $A$, 36 in $C$ and six in $H$
contain just one end. This gives
$$
 2(D-115)+390-15t
 \le 2R(u)+2R(v)+U_{30}(A-u)+U_{36}(C-v)+U_6(H).
$$
Use the surviving lists as additional equalities in the model
with $E$ distinguished.

## Reproduction

The [checker](three8.py) uses the same
[integer inequality test](red8.md#integer-inequalities)
with [193 weight vectors](three8.json). Each projection keeps any
candidate satisfying all the recorded inequalities.

| Projection | Weights | Input | Kept |
|---|---:|---:|---:|
| Inventory | 13 | 625 | 132 |
| Division | 59 | 4,608 | 1,243 |
| Two specified red triples, three intersection sizes | 3 | 3 | 0 |
| Mark $E$ and record $t$ | 88 | 2,879 | 377 |
| Individual blue labels, distinct divisions with a blue change | 3 | 83 | 51 |
| Mark both changed pairs of different colors | 13 | 91 | 61 |
| Triples containing $E$ | 14 | 817 | 154 |

For $s=1$, after the blue tests 278 cases remain. The lower bound
leaves 69. The upper bound and odd-count condition give the 817 inputs
of the final row. The surviving 154 cases have 24 distinct divisions.
All have $q=(0,0,2,1)$. In [state order](ranks.md#theorem-2), their
monochromatic and mixed inventories are as follows.

~~~
1 0 7 10 0 39 0 | 10 2 27 66 1 2
1 1 6  9 1 39 0 | 11 1 27 66 0 3
1 1 6 10 0 39 0 | 10 2 27 66 0 3
2 0 2 13 2 38 0 |  9 0 39 54 1 5
6 6 2  1 1 41 0 |  4 3 26 74 1 0
6 7 1  0 2 41 0 |  5 2 26 74 0 1
~~~

The seventh count is zero throughout, so no triple has complementary
exponent eight. On larger sets the complementary exponents at ranks
zero through two are already bounded by seven. Ranks below eight
satisfy $h(S)\le |S|$, proving the height claim.

Run with standard Python 3.10 or later from this directory.

~~~sh
python -B three8.py
~~~
