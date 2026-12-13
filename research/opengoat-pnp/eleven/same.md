# When both wrong pairs have the same color

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

We continue the [five-red calculation](parity.md) with exactly two incorrect pairs. The case of one pair of each color is [impossible](bicolor.md). Here a state means $(h(S),h(S^c))$.

**Subsequent steps.** The [red case](blueface.md) and [blue case](bluepair.md) are excluded in the follow-up notes.

**Theorem.** The only possibilities left by the following tests are

* two disjoint red pairs, each in state $(0,1)$, or
* two blue pairs of states $(2,1)$ and $(2,7)$, with exactly one monochromatic triple of state $(3,8)$. That triple is blue and contains the $(2,7)$ pair.

In the second case $h$ attains eight on the complement of the triple. These are necessary conditions.

## Counting triples through the two pairs

The [previous inventory calculation](parity.md) gives the pair states above, but leaves open their intersection and the presence of the triple. It gives 10 divisions into triple counts by color for the red case and 224 for the blue case. Each division has the totals in [the ordered state lists](ranks.md) for every color composition.

Use the same integer inequality certificates throughout. To mark a pair, use blocks consisting of the pair, the remaining red vertices and the remaining blue vertices. Require the designated exceptional state on the pair. Append the 13 counts of triples containing the pair as additional equality rows. These counts can be enumerated as two subinventories of the triple counts of the appropriate colors, since a red pair has 3 monochromatic and 6 mixed extensions and a blue pair has 4 monochromatic and 5 mixed extensions. Check the number of odd extensions modulo three, which must be zero for a red pair and two for a blue pair by the neighbor law.

Join two surviving rows only if they have the same underlying division. When the two errors have the same state, their two count lists may be taken in lexicographic order. For disjoint pairs no triple is counted twice. For pairs sharing an endpoint, the common triple is monochromatic, so the lists must have a common monochromatic state. Their sum may exceed the available counts by at most one unit in total, only on a monochromatic state. These are only rejection tests.

For the joint inequalities, use a block for each disjoint pair, or three singleton blocks for the common point and the two other endpoints. Group the remaining vertices by color. Impose both marked pair states and both lists of extension counts as equalities.

## Red pairs

The 10 divisions give 551 marked inventories, of which 80 pass the first test. Joining for a common endpoint gives 500 possibilities. The joint inequalities exclude all 500.

## Blue pairs

First suppose there is no blue triple of state $(3,8)$. There are 62 divisions. The first test retains 132 of 68,154 inventories. For disjoint pairs it remains to test 27 joins and they all fail. For a common endpoint 42 joins give just one survivor.

This survivor has all ten red triples in state $(3,2)$ and mixed triple counts $(5,1,47,75,0,7)$ in the list $L_2$. All five extensions by a red vertex of the blue pair in state $(2,1)$ have state $(0,1)$. But $R=(F+F^c)/3$ is odd on exactly six mixed triples, the five just identified and one more. It is even on every all-red triple. By the [red incidence formula](parity.md#red-incidences), the sum through each red vertex must be $210-9+33=234$. Each such vertex belongs to exactly one of the five specified triples. One other mixed triple cannot supply a second odd contribution at all five vertices. This excludes the last join.

Finally, mark any blue triple of state $(3,8)$, using the other three blues and the five reds as the other two blocks. For each exceptional blue pair prescribe the size of its intersection with the marked triple, an integer from zero to two. The 162 remaining divisions give $162\cdot9=1458$ rows, with 125 left by the certificates. Every one of these rows has a single $(3,8)$ among all monochromatic triples, and the intersection size for the pair in state $(2,7)$ is two. This proves the stated restriction.

Run `python -B same.py` with [same.py](same.py) and its [integer data](same.json) in this directory. The checker calls [parity.py](parity.py) and uses the same bound and scale. It needs no numerical solver.
