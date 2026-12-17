# Eight red vertices force at least four incorrect pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and checked the integer certificates.
This research note has not undergone peer review or formal verification.

Consider eleven coordinates with degree caps five and six. The exponent
$h(S)$ is an integer in $[0,|S|]$, the factors are $2^{h(S)}$ and
$2^{|S|-h(S)}$, and a singleton of exponent one is red. A pair is
incorrect when its exponent differs from its number of red vertices.
The state of $S$ is $(h(S),h(X\setminus S))$.

**Theorem.** With eight red vertices there are at least four incorrect
pairs. Consequently, across all color counts, if exactly three pairs
are incorrect then the number of red vertices is either two or five.

The [global height reduction](triangle8.md) gives $h\le8$ and the [red-count restriction](ranks.md) leaves only two, five or eight reds. At eight reds, the [two-error result](two56.md) already forces three or more. Assume
exactly three. Use the [last allocation](outer8.md). Denote by $E$ the
red pair of state $(0,7)$. The other two incorrect pairs are red pairs
of state $(0,1)$ and both avoid $E$. Exactly one contains the selected
red $u$, and we denote it by $uv$. Write $b_0$ for the blue extending
$E$ to a triple of complementary exponent seven and $b_1,b_2$ for the
other blues. The quartet $Q=E\cup\{u,b_0\}$ has state $(4,7)$.

## Marking the second pair

The second pair of state $(0,1)$ either has the form $vw$ or is
disjoint from $uv$, of the form $ww'$. Mark its new endpoint or
endpoints as a block $D$. The red blocks in order are $E,\{u\},\{v\},D$
and the remaining reds. Follow them by $\{b_0\},\{b_1,b_2\}$. Thus
the two size vectors are

$$
 (2,1,1,1,3,1,2),\qquad (2,1,1,2,2,1,2).
$$

Use the [eight-red population test](red8.md#integer-inequalities) on
these blocks. Retain the 124 prescribed counts of the previous
projection by merging $D$ with the remaining reds when forming the
counts. More precisely, take each of the 32 surviving full records
from the last allocation, combine the blue labels as in that test,
and allow both possible lists of six counts at $uv$,

$$
 (3,0,0,3,0,1),\qquad (4,0,1,2,0,1).
$$

This permits ten distinct vectors of 124 counts. Every real table must
produce one of them. Each composition of a marked incorrect pair
contains only that pair. Require its prescribed state, and give every
other pair the state $(a,5-a)$ for its number $a$ of reds, as forced
by ordinary exponent and reflection.

## Triple and quartet states

Use the [counts at the selected red](trace8.md), the [mixed triple
location](fork8.md), the [changed partner test](partner8.md) and the
[last allocation](outer8.md). The following restrictions are used in
both placements.

* On extensions of $E$ the states are $(2,7)$ for $u$, $(0,7)$ for
  $b_0$, $(3,6)$ for each other blue, and either $(1,6)$ or $(0,5)$
  for any remaining red.
* On all-red triples not containing $E$, every state is among
  $(1,0),(1,6),(2,1),(3,2)$. Through $u$ only $(2,1),(3,2)$ occur.
  Indeed the twenty such triples in both surviving records have
  counts six and fourteen in those states.
* On triples with two reds not containing $E$, the states are among
  $(0,1),(1,4),(2,3)$. The triple $uvb_0$ has state $(0,1)$.
  Of the triples on $u,b_0$ and another red, exactly one has odd
  first exponent. This one meets $E$ because the number of odd
  predecessors of $Q$ is one modulo three by reflection, and
  $E\cup\{u\}, E\cup\{b_0\}$ are both even.
* With one red the states are $(1,4)$ or $(2,3)$ apart from a single
  $(3,6)$ with an end of $E$ and both $b_1,b_2$. The blue triple has
  state $(1,6)$.

Impose the indicated state on $Q$ itself.

## Two integer certificates

Let $Mz\le b$ denote the resulting system with its equality rows
first, including the prescribed counts. For integer weights $w$
nonnegative on upper bounds, a nonnegative solution of total 1,024
would give

$$
                  wb-1024\min_j(wM)_j\ge0.
$$

The [checker](finish8.py) verifies a strict violation using one
[integer weight vector](finish8.json) per placement, each covering
all ten right-hand sides. This rules out both placements.

Run `python -B finish8.py` in this directory. Numerical optimization
found the weights. Verification uses Python integer arithmetic and
runs the preceding allocation tests. The last two lines report zero
survivors in both placements. The proof leaves the two-red and
five-red cases with three errors open, as well as cases with more
errors.

