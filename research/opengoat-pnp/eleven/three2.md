# Three exceptional pairs with two red vertices

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume the [eleven-coordinate setting](parity2.md) with caps five
and six, two red vertices $A$ and nine blue vertices $B$. Put
$x=h(S)$ and $y=h(X\setminus S)$.

**Theorem.** If all pairs have the expected parity, there are at least
two distinct blue pairs of state $(2,1)$. Thus $G$ takes the value
$256$ at two or more nine-element inputs.

If exactly three pairs have incorrect first exponents, the following
list covers all possibilities, without assuming correct pair parity.
Here $p$ counts blue pairs of state $(2,1)$ and $q$ counts blue pairs
of state $(2,7)$. The last column counts surviving inventories through
size three, without asserting they extend.

| State of $A$ | $p$ | $q$ | Inventories |
|---|---:|---:|---:|
| $(0,1)$ | 2 | 0 | 8 |
| $(0,7)$ | 2 | 0 | 5 |
| $(2,3)$ | 2 | 1 | 39 |
| $(2,3)$ | 3 | 0 | 11 |

## Reduction

Three exceptional pairs force ordinary parity by the
[neighbor equations](parity2.md). An odd red pair would require at
least one wrong mixed pair at each red vertex and at least one odd
blue pair. With the red pair even, the numbers of wrong mixed pairs
at each red vertex and of odd blue pairs are divisible by three. If
the blue pairs are even then all mixed pairs have ordinary parity.
Three odd blue pairs and no wrong mixed pairs would give a graph in
which every positive degree is at least three, impossible with three
edges.

Use the [even blue pair populations](blueeven.md) for each of the
three red-pair states. All mixed pairs have exponent one. Define
$c=3-\mathbf1_{h(A)=0}$. Exactly three exceptional pairs means
$p+q=c$. Impose $p+q\le c$ in the 18 coordinate bounds. Apply the
same four rank-three equations and enumeration with the automatic
bound $N_3<221$. Keep $p+q=c$ and apply the [modulo-seven projection](few.md),
the global integer inequalities and the red division tests, including
the inequalities for the two separate red vertices. The remaining
inventories, written in the 18-coordinate order of the even blue pair
analysis, are checked explicitly against the lists stored with the
weights.

Finally suppose only that all pairs have ordinary parity and $p\le1$.
The first certificate in each block appends $p\le1$ to the population
inequalities and bounds $p+q$ by $c$. There are therefore at most
three exceptional pairs. The [previous bound](few.md) excludes fewer
than three, and every row of the table has $p\ge2$. This contradiction
proves the first assertion. On the complement of a blue pair with
$y=1$, the exponent of $G$ is $9-1=8$.

## Verification

Run `python -B three2.py` with Python 3.10 or later. The
[checker](three2.py) uses [integer weights and lists](three2.json)
and the existing modules in this directory. Linear programming
and rational row reduction helped find the certificates. The
checks use only standard library integer arithmetic.

| State | Enumerated | Modulo seven | Global | Divisions tested | Remaining inventories |
|---|---:|---:|---:|---:|---:|
| $(0,1)$ | 1759 | 227 | 8 | 56 | 8 |
| $(0,7)$ | 228 | 16 | 6 | 20 | 5 |
| $(2,3)$ | 1882 | 282 | 76 | 180 | 50 |
