# A height of eight forces multiple pairs of complementary exponent seven

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument and integer certificates.
This research note has not undergone peer review or formal verification.

Work in the [eleven-coordinate problem](ranks.md) with degree caps five
and six, five red singletons, and ordinary parity at every pair. Write
$(x,y)=(h(S),h(X\setminus S))$. Let $b$ count pairs with $y=7$.

**Theorem.** If $h$ reaches eight, then $2\le b\le5$. If $b=2$, every
triple with $y=8$ contains a pair with $y=7$. The same holds for
all-red triples when $b=3$.

**Corollary.** With five red singletons and exactly three incorrect pairs,
the global bound $h\le7$ holds without any parity hypothesis. Indeed,
the [three-pair theorem](thirdface.md) gives ordinary pair parity and $b=1$.

## Marking a triple

By the [pair and height restrictions](parity.md), $h\le8$, the full-set
exponent is five and singletons have $y=5-x$. Pair states have $y\le7$.
Thus a value of eight requires a triple $T$ with $y=8$. The [state
lists](ranks.md#theorem-2) force it to be monochromatic and of state
$(3,8)$. Let $i=0$ for blue $T$ and $i=1$ for red $T$. Let $a$ count
pairs with $y=1$. These and the pairs with $y=7$ account for all errors,
so $a+b\le10$ by the parity bound.

Use the [population inequalities](parity.md) with blocks for $T$,
the remaining reds and the remaining blues. Append the counts $a,b$,
the indicator that $T$ has $y=8$, and the number $c$ of pairs in
$T$ with $y=7$. Test all 202 vectors $(a,b,1,c)$ with nonnegative
counts, $a+b\le10$ and $c\le\min(b,3)$. In each color the surviving
rows have $1\le b\le5$. A row with $c=0$ has $b\ge3+i$.

## Excluding a unique pair

Suppose $b=1$. The unique pair $D$ is in $T$. Split $T$ into the two
blocks $D$ and $T\setminus D$, imposing $y=7$ on $D$ and $y=8$ on
$T$. Of six rows per color, no red row passes and only $a=3,4$ pass
for blue $T$.

In the blue case count the pairs of complementary exponent one in
three classes. The first count $r$ is for red pairs, the second $u$
is for pairs joining $D$ to $T\setminus D$, and the third $v$ is for
pairs joining $D$ to a blue vertex outside $T$. Use these as three
further equality rows. Enumerate nonnegative counts with $r+u+v\le a$
and $u\le2$. Of 50 possibilities only $(r,u,v)=(a-1,0,1)$ passes for
each $a$.

In the order blue errors with $y=1,7$ followed by red errors with
$y=1,7$, this gives pair counts $(1,1,a-1,0)$. Apply the
[rank-three enumeration](ranks.md#theorem-2) for these two choices.
Require positive count of $(3,8)$ and a multiple of three odd mixed
triples, the latter by the [red and blue pair incidences](parity.md#red-incidences).
Impose the thirteen triple counts as additional equalities. None of
the 2,312 rows survives.

## Reproduction

Every exclusion uses integer weights nonnegative on the upper bounds
and unrestricted on equalities. For the system $Mz\le d$ including the
specified equality rows, nonnegative populations of total mass 1,024
require $wd\ge1024\min_j(wM)_j$. The [checker](apex.py) verifies this
using [integer weights](apex.json) found by numerical optimization.
Run **python -B apex.py** in this directory with Python 3.10 or later.
Only standard Python libraries and the local verification modules are used.

| Conditions | Tested | Remaining |
|---|---:|---:|
| Blue triple | 202 | 68 |
| Blue triple, unique pair marked | 6 | 2 |
| Red triple | 202 | 61 |
| Red triple, unique pair marked | 6 | 0 |
| Pair incidences | 50 | 2 |
| Triple counts | 2312 | 0 |
