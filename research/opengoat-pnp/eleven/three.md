# Three incorrect pairs when five vertices are red

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [five-red hypotheses and notation](parity.md). Suppose exactly three pairs have $h(P)\ne|P\cap A|$. By the [parity graph argument](eight56.md#the-graph-of-parity-changes), every pair retains its parity. All three errors must therefore be monochromatic pairs, with complementary exponent $y=1$ or $7$.

**Necessary condition.** At least two of the three have $y=1$, so at least two nine-sets have $G=256$. If all three have $y=1$, there must be one blue error and two red errors.

To verify the claim, count the four error states in the order blue $(2,1),(2,7)$, red $(0,1),(0,7)$. Write $q$ for this count vector. Omit the cases with exactly one $y=7$ since these meet the stated conclusion. Enumerate the remaining $q$ of total three, and apply the [triple rank tests](ranks.md) without any change to their equations. There are 236 inventories. The [integer weights](three.json) use the [same population tests](parity.md) as for two errors. Twelve unmarked inequalities reduce the count to 27. Four more inequalities marking a required blue pair leave five. All have $q=(1,0,2,0)$.

For completeness the remaining five inventories have counts, in the order $L_0,L_2$ used in [the rank proof](ranks.md),
$$
(13+2j,3,1,0,0,13-2j,0),\qquad(25,0,80-7j,30+7j,0,0),\qquad 0\le j\le4.
$$
This does not assert that any of the five inventories extends to a valid table. Nor does it resolve the omitted cases.

Run `python -B three.py` with the [checker](three.py) in this directory.
