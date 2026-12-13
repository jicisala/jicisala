# Excluding two exceptional blue pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

**Theorem.** In the eleven-coordinate problem with caps $(5,6)$ and five
red singletons, if exactly two pairs have incorrect first exponents then they
are disjoint red pairs, both in state $(0,1)$.

The [same-color reduction](same.md) leaves just one alternative. There
would be a blue pair $D$ of state $(2,7)$, another blue pair of state
$(2,1)$, and a blue triple $H$ containing $D$ of state $(3,8)$.
Here a state on $S$ is $(h(S),h(X\setminus S))$.

Use the [population equations](../higher/flowproof.md) with height at
most eight. Form the four blocks $D$, $H\setminus D$, the three
remaining blues and the five reds. Their sizes are $(2,1,3,5)$.
Every pair has ordinary parity, so the [parity restrictions](parity.md)
apply. Fix the counts of incorrect blue pairs of second exponent one
and seven to one each, and the corresponding counts of incorrect red
pairs to zero. This leaves the location of the second blue pair free.

Let $z$ be the nonnegative state counts, and let $c^t z$ count the
events that $D$ has state $(2,7)$ and that $H$ has state $(3,8)$.
Each event contributes either zero or one because its block composition
specifies a unique subset. For the population rows $Az\le b$ we
allow either sign of weight on equalities and only nonnegative weights
on inequalities. With $S=10^{15}$, the [integer weights](bluepair.json)
give

$$
 S c^t z \le w^t b-1024\min_j(w^t A-S c^t)_j
 = 1999494681312891 < 2S .
$$

This follows by expanding the weighted inequalities and using
$\sum_j z_j=1024$. Thus the two events cannot both hold, eliminating
the blue alternative.

Run `python -B bluepair.py` for the [new inequality](bluepair.py).
The prior reduction has its own [checker](same.py). Both use only
the Python standard library.
