# Height restrictions with eleven coordinates and caps five and six

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Write $A$ for the red singletons and $p=|A|$. Assume $h(X)=5$.
There is no other assumption on the pairs. Then one of the following holds.

* $h\le 8$ on the whole cube.
* $p=8$ or $11$ and a unique red coordinate $c$ satisfies
  $h(X\setminus\{c\})=10$. Every pair containing $c$ has complementary
  exponent nine. In the graph on the other ten coordinates with edge
  $ij$ when $h(\{c,i,j\})$ is even, all blue degrees are two, and all red
  degrees are zero except possibly at two red vertices of degree three
  when $p=8$.

In particular the height is at most eight whenever $p=2$ or $5$.

## The full input

For $p=2,5,8$ the hypothesis $h(X)=5$ above is automatic. Reflection gives $h(X)=5$ or $11$. For the latter possibility form the two blocks of sizes $p,11-p$ and use the population system below. In mode `eleven` allow height eleven and impose $y=11$ at the empty set in place of $y=5$. No other large-input value is fixed. With zero objective, the three integer numerators from the bound at the end of this note are respectively

~~~text
-2206261334189916
-835079455845773
-102381952568621
~~~

Each is strictly negative, giving a contradiction. For $p=11$ the [all-red reduction](allred56.md) already forces $h(X)=5$, and the [final exclusion](score.md) together with this note rules out that entire case. Consequently the only possible singleton counts are two, five and eight, and the stated height restriction needs no extra hypothesis.

## Incidence inequalities

Use the reflection and adjacency laws for cap five. For a state
$(x,y)=(h(S),h(X\setminus S))$, let $k=|S|$ and $r=(x+5-y)/2$.
The sum $x+y$ is odd. The number of odd exponents on immediate predecessors
of $S$ is congruent to $w=r$ if $x$ is even or $w=k-r$ if $x$ is odd.
The number on immediate successors is congruent to
$5+(x\bmod 2)-w$. Indeed the total number of odd neighbors is congruent
to five for even $x$ and to $11-5$ for odd $x$. All these congruences
are modulo three.

Group the coordinates into labeled blocks of sizes $P_i$, each block
of one color. Let $J_i$ be the number selected in block $i$. Track the
population of each $(J,x,y)$ with $k=\sum J_i\le5$. Use the state
$(P-J,y,x)$ for its complement when counting larger sets. Fix the
population in stratum $J$ to $\prod_i\binom{P_i}{J_i}$ and apply
the degree equations of [the two-point criterion](../mixed/pairs11.md) with
multiplier $\prod_i\binom{J_i}{a_i}$ of degree at most $\sum_i a_i$.
The checker divides $R,T$ in that reference by three, which is integral
by opposite parities of the two $F$ exponents and equal parities of
the two $G$ exponents. It fixes only the origin and singleton exponents,
uses reflection through rank two, and applies the height restrictions
specified below.

For every oriented stratum $J$, count odd predecessors with multiplicity.
An odd vertex in stratum $J-e_i$ contributes $P_i-J_i+1$. For odd
successors the contribution from $J+e_i$ is $J_i+1$. On the other hand,
each state in $J$ contributes a count congruent to the required residue
$u$ above. If $d$ is $k$ or $11-k$ respectively, then the count is between
$u\bmod 3$ and $d-((d-u)\bmod 3)$. Apply both inequalities for the
whole stratum, omitting directions with $d=0$.

## Finite checks

For each of $p=2,5,8,11$ the following tests are done in order.

1. With height at most ten, the number of states with $y=10$ is less
   than two. The initial height assumption follows from $h(X)=5$.
   A singleton with $y=10$ must be red by reflection.
2. If there is one, put it alone in the first block. For $p=2,5$ the
   resulting system is infeasible. For $p=8,11$ fewer than one of its
   incident pairs has $y\ne9$. Thus all ten have $y=9$, and reflection
   gives first exponent two with a red partner and zero with a blue one.
3. If there is none, set the height to nine. There are fewer than two
   occurrences of $y=9$, and fewer than one for $p=11$. Any sole
   occurrence must be at a pair with one or two red ends, by reflection.
   Mark its red and blue ends in separate blocks from the remaining
   coordinates of those colors. Each of the six resulting systems
   for $p=2,5,8$ and either end count is infeasible, proving $h\le8$.

For the remaining height-ten alternative, every triple containing $c$
has zero or one odd predecessor. Its residue $w$ therefore recovers
the parity of the pair omitting $c$ exactly. The checker excludes residue
two and equates the number with residue one to the odd pair count for
each fixed block composition off $c$.

The graph in the statement has fewer than eleven edges. Marking a
second coordinate gives maximum degree below five. At a pair consisting
of $c$ and a red vertex, both predecessors are odd and the pair is even.
The adjacency law makes the number of odd triples above it divisible
by three. For a blue partner just one predecessor is odd, giving one
modulo three. There are nine triples above the pair, so graph degrees
are zero or three on red vertices and two on blue vertices. The number
of red vertices of degree three is even and at most four when $p=8$,
at most six when $p=11$. For $p=8$ with four such vertices, or $p=11$
with four or six, separate those vertices from the other red vertices.
The three block degree sums for inactive reds, active reds and blues
are $0,3d,2(11-p)$ for $d$ active reds. Each resulting system is
infeasible. Two active reds are impossible when $p=11$ because the
graph would lie on only two vertices.

The exact [checker](flowproof.py) uses the adjacent
[weights](flowproof.json). With equality rows first, all remaining
rows have the form $Mz\le b$ and have nonnegative weights. Hence
for objective $g$, scale $L=10^{15}$ and weights $w$,
$$
Lgz\le wb-1024\min_j((wM)_j-Lg_j).
$$
Infeasibility is certified with $g=0$ and a negative numerator.
Run `python -B flowproof.py` with Python 3.10 or later.
