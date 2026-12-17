# Red divisions at a high blue pair

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the argument and the integer
certificates. This note has not undergone peer review or Lean verification.

Assume the [high blue pair setting](high34.md) with integer caps
five and six, two reds, exactly three incorrect pairs and a blue pair
of state $(2,7)$. For a triple $S$ the state is
$(h(S),h(X\setminus S))$. Count the triples containing exactly one
red separately at the two reds.

**Theorem.** With $W$ counting blue triples of odd first exponent,
the following possibilities cover every solution under these hypotheses.

| $W$ | Inventory | State | Counts at the two reds, in either order |
|---:|---:|---|---|
| 25 | 10 | $(3,0)$ | 1 and 1 |
| 40 | 23 | $(0,1)$ | 2 and 4 |

In particular, if the two eight-element inputs of exponent zero
occur, each red belongs to exactly one of them. The conclusion leaves
the existence of solutions in both rows open.

## Proof

The [two remaining inventories](high34.md) give the displayed values
of $W$. Use the [red division test](blueeven.md) with the inequalities
in the [original inventories](three2.md). For inventory 10 the two
resulting divisions each give one triple of state $(3,0)$ at each
red. Their complements give the claim about eight-element inputs.

For inventory 23 the test leaves three divisions. The vector of
counts on the lexicographically first red, in state order
$(0,1),(0,7),(1,4),(2,3),(3,0),(3,6)$, is one of
$$
 (0,0,22,12,0,2),\qquad
 (2,0,25,7,0,2),\qquad
 (2,0,15,16,0,3).
$$
Repeat the [three full graph tests for inventory 12](high34.md#three-graphs)
with the counts for 23. Prescribe the first red's vector in each test.
One integer inequality per graph excludes the first vector. The other
two each assign two of the six triples of state $(0,1)$ to this red.

Run `python -B division23.py` after the [earlier checks](high34.md#verification).
The [checker](division23.py) verifies the three [integer inequalities](division23.json)
by the same total-mass argument as in the preceding note.
