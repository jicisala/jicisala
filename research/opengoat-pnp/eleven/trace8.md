# Counting the triples through the selected red

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed the argument and checked the integer certificates.
This research note has not undergone peer review or formal verification.

Use the [eight-red case with three changed pairs](fork8.md) and its
notation $E,u,b_0,b_1,b_2$. Thus the two triples with complementary
exponent seven are $E\cup\{u\}$ and $E\cup\{b_0\}$. Write $d$
for the number of red pairs in state $(0,1)$ containing $u$.

**Theorem.** Both $E\cup\{b_1\}$ and $E\cup\{b_2\}$ have state
$(3,6)$. Exactly three triples containing $b_1,b_2$ have state
$(1,4)$. No triple through $u$ has complementary exponent six.

Of the eleven mixed triples in state $(0,1)$ write $x$ for the number
containing $u$. If $d=1$, then $6\le x\le9$. If $d=2$, then $x=10$
and $u$ belongs to the unique all-red triple in state $(1,0)$.
These restrictions leave five possible allocations to blue vertices.
Existence remains undecided.

## The triples at one red vertex

Use the [state orders](ranks.md#theorem-2), denoting the lists by
$L_0$ for monochromatic triples and $L_2$ for mixed triples. Start
with the 33 records of the preceding test. Each specifies the
102 entries of a [blue allocation](crown8.md) and gives $d$.

For each $j=0,1,2$ let $C_j$ count triples on $b_j$ and two reds,
$H_j$ triples on one red and the other two blues, and $V_j$ the
single triple $E\cup\{b_j\}$. Use $o$ for odd count, meaning odd
first exponent. Choose a state $h_j$ from $H_j$ for the triple on
$u$ and those two blues. The preceding theorem excludes $(3,6)$
from these choices. Write $O_j$ for the parity of its first exponent
and $n=\sum_j O_j$.

Write $L_j'$ for the number of odd triples on $u,b_j$ and a second
red. Counting odd extensions at this mixed pair gives
$$
 L_j'=2-n+O_j+3k_j,\qquad 0\le k_j\le 2.
$$
Indeed the pair has nine possible extensions, with odd count congruent
to two modulo three. Summing the corresponding equations at all
eight red vertices paired with $b_j$ gives
$$
 3k_j\le 2o(C_j)+\sum_{i\ne j}o(H_i)-16.
$$
Also $L_j'\le\min(7,o(C_j)-o(V_j))$ since $u$ lies outside $E$.

Let $a$ count the twenty all-red triples at $u$ other than
$E\cup\{u\}$. Take this sublist from the all-red inventory after
removing every extension of $E$. Summing the neighbor law over
red pairs at $u$ gives $2o(a)+\sum_j L_j'\equiv0\pmod3$, since
$E\cup\{u\}$ is even. Thus $o(a)\equiv n\pmod3$.

There are two triples of state $(3,6)$ with two reds. Let $p$ count
those containing $u$. Its upper bound is two minus the number
already on $E$. Use $R=(F+F^c)/3$ as before and sum it over lists
with multiplicity. The [vertex formula](red8.md#splitting-the-counts-by-color)
gives
$$
 207-15d=44+R(a)+\sum_j R(h_j)+84+2\sum_j L_j'+18p-3x.
$$
The first 44 is from $E\cup\{u\}$. For the 21 triples at $u$
with one additional red the baseline is four each. The only
$(0,7)$ triple in this color class lies on $E$, giving the displayed
corrections for odd triples and states $(3,6),(0,1)$.
Keep integer $x$ from zero to $\sum_j\min(C_j(0,1),7-L_j')$.

## Projections

The full record adds $d$, the three unit vectors for $h_j$, the
seven counts $a$, then $x$, the three $L_j'$ and $p$ to the 102 entries.
First combine $b_1,b_2$ in a single block. Retain the preceding
47-entry record, the distinguished red extension and the column for
$b_0$, and the new data with $h_1,h_2$ and $L_1',L_2'$ counted
jointly. The columns for the other blues can be dropped.

Use the same [integer inequality test](red8.md#integer-inequalities).
The first model has blocks $(2,1,5,1,2)$ with $E$ first and $u$
second. Because $d>0$, distinguish a red paired with $u$ in state
$(0,1)$. It either belongs to the other five reds or lies in $E$.
In the latter case at least one changed pair of state $(0,1)$ must
meet $E$. Use the union of the surviving combined records, then
separate all three blues.

| Test | Blocks | Input | Kept |
|---|---|---:|---:|
| Combined | $(2,1,5,1,2)$ | 542 | 66 |
| Mark outside $E$ | $(2,1,1,4,1,2)$ | 66 | 44 |
| Mark inside $E$ | $(1,1,1,5,1,2)$ | 25 | 14 |
| Full record | $(2,1,5,1,1,1)$ | 57 | 44 |

The 44 rows give the conclusions about $u,d,x$ by direct inspection.

## Two remaining exclusions

To prove the conclusions about $b_1,b_2$, consider records where
only one of $E\cup\{b_1\},E\cup\{b_2\}$ has state $(3,6)$,
or $H_0$ contains no $(1,4)$. In this calculation there are no
other cases violating those conclusions.

First take the previous 47 entries and mark both selected extensions
with blocks $(2,1,5,1,2)$. Require a specified state on
$Q=E\cup\{u,b_0\}$. Of 40 inputs seven pass. Choose the sublist $P$
of two states for the triples on $u,b_0$ and one end of $E$ from
$C_0-V_0$. The two other predecessors of $Q$ are even, so
$o(P)$ must match the predecessor residue for $Q$. Use the 102
allocation entries, the three $h_j$, $P$ and the state on $Q$,
with all blues distinct. Four of 21 inputs pass.

Restore the full record and distribute $x$ as $x_j$ by the blue
vertex $b_j$. Require $0\le x_j\le \min(C_j(0,1),7-L_j')$.
Furthermore $L_0'\ge o(P)$ and
$$
 0\le x_0-P(0,1)\le 5-L_0'+o(P),
$$
by the five remaining possible red vertices. All six inputs fail.
This leaves 39 full records.

## Reproduction

After the preceding tests, run `python -B trace8.py` from this
directory. The [checker](trace8.py) uses [81 integer weight
vectors](trace8.json) found by numerical optimization. Verification
uses integer arithmetic. The final line is `Remaining allocations 5`.
