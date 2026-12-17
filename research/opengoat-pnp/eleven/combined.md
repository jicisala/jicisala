# The 21-triple bound without specifying a color count

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Take the [eleven-coordinate setting](ranks.md) with degree caps five and six. A pair is wrong if its exponent is different from its red count. A triple changes parity if the exponent and red count have different parity.

**Theorem.** With exactly three wrong pairs at least 21 triples change parity. As a consequence, agreement at 52 of the 55 pairs and parity agreement at 145 of the 165 triples imply a fixed split. Here the subsets checked can be arbitrary. The [110-triple test](../binary/erasure.md) uses a prescribed selection and needs only singleton and triple values.

The [height and color conclusions](README.md) leave two, five or eight reds. With five reds the [graph calculation](distance.md) gives at least 21. Here are the other two counts.

* With two reds use the [63 inventories](three2.md), before any further restrictions from the maximum eight-set. In the [stored order](blueeven.py), starting at zero, indices $2,3,6,7$ count the odd blue triples, $8,9,10$ the even triples with one red and $15,16,17$ the odd triples with two reds. The omitted state in each group has ordinary parity. Summing these entries gives minima $37,46,31$ in the three lists indexed by the state of the red pair.
* With eight reds, use the [triple totals](crown8.md) and [division by color](fork8.md). There are eleven even all-red triples. The single all-blue triple has state $(1,6)$. The number of odd triples with two reds is $(27-11)+(3-1)=18$. There are twelve even triples with one red. In total $11+1+18+12=42$ triples change parity.

The [short check](combined.py) verifies the sums using these earlier results. If at least 52 pairs agree there are at most three wrong pairs. Agreement in parity on at least 145 triples leaves at most 20 changes and excludes the case of three wrong pairs. The [two-error theorem](README.md) finishes the proof.

Run the earlier checkers as specified in the linked proofs, then run **python -B combined.py**.
