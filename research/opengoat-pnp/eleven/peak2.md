# Eight-set exponents with two reds and three exceptional pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [three-pair setting](three2.md) with two reds and nine blues.
Write $(x,y)$ for the exponents on a set and on its complement.

**Theorem.** If exactly three pairs have incorrect first exponents,
at most one eight-set has exponent eight. If there is one, its
complement is a blue triple of state $(3,8)$ containing the unique
blue pair of state $(2,7)$. The two reds form a pair of state
$(2,3)$, and the other two exceptional pairs are blue of state
$(2,1)$. In particular, if the red pair itself is exceptional, every
eight-set has exponent at most seven.

All pair parities are ordinary. The [triple state lists](ranks.md#theorem-2)
show that an eight-set of exponent eight must be the complement
of a monochrome triple of state $(3,8)$. With only two reds such
a triple is blue. The [63 inventories](three2.md) give at most one
blue pair of state $(2,7)$.

Apply the [population equations and inequalities](../higher/flowproof.md)
with height bound eight and the following blocks. The last block
is always the two reds. All other blocks are blue. Keep the
fixed red pair state and correct parity on every pair. A triple
with $r$ reds has exactly $r(3-r)$ odd predecessors, giving the
same reflection restriction as in the unmarked calculation. Fix
the eighteen counts of the inventory under consideration by
summing over all block compositions of each color count and size.

1. Given a triple of state $(3,8)$, mark it as the first block in
   sizes $(3,6,2)$. Require that it contain no pair of state
   $(2,7)$. Four inequalities over the different inventories exclude
   every such case.
2. If at least two triples have state $(3,8)$, both must contain
   the same pair of state $(2,7)$ by the first test. Mark this
   pair, then the two remaining vertices of the chosen triples,
   giving sizes $(2,2,5,2)$. Require the first pair state and two
   occurrences of $(3,8)$ at composition $(2,1,0,0)$. Three
   inequalities exclude all such cases.
3. For an additional reduction, whenever the inventory gives a triple
   containing both reds of state $(0,7)$, mark its blue vertex.
   The block sizes are $(1,8,2)$ and the triple has composition
   $(1,0,2)$. One inequality removes another inventory.

Each test uses a system $Az\le b$ with its equality rows first.
For a vector $w$ of integer weights nonnegative on the inequality
rows, nonnegative populations with total 1024 would require
$$
 w^\top b-1024\min_j (w^\top A)_j\ \ge\ 0.
$$
The [checker](peak2.py) verifies strict violations with the
[supplied weights](peak2.json). Run `python -B three2.py` followed
by `python -B peak2.py` using Python 3.10 or later. Only the
standard library is needed for verification.

| Red pair | Initial inventories | Remaining | Remaining with an eight-set of exponent eight |
|---|---:|---:|---:|
| $(0,1)$ | 8 | 8 | 0 |
| $(0,7)$ | 5 | 4 | 0 |
| $(2,3)$ | 50 | 34 | 8 |

These are necessary conditions. The calculation leaves 46 inventories
and does not determine whether any of them extends to an integer table.
