# Excluding exactly two changed pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the proof and checked the integer certificates.
The result has not undergone peer review or formal verification.

**Theorem.** Under the [eight-red hypotheses](eight56.md), at least
**three** pairs have $h(S)\ne|S\cap A|$. Here $|X|=11$,
$|A|=8$, $|B|=3$, $h\le8$, and the complementary degree caps are
five and six. The proof uses 47 [integer certificates](two56.json)
followed by a graph argument.

Suppose exactly two pairs are changed. By the previous theorem they
are red pairs of states $(0,1)$ and $(0,7)$. All pairs retain parity.
Use the same notation, lists $L_0,L_2$ for triples and population
equations as in [that proof](eight56.md). In particular
$R=(F+F^c)/3$ has degree at most four.

## Rank sums

Here are the initial rank sums computed from these pairs, the
singleton types and reflection.

| Rank | $F$ | $F^c$ | $G-G^c$ | $G$ | $G^c$ |
|---:|---:|---:|---:|---:|---:|
|0|1|32|−63|1|64|
|1|19|224|−594|14|608|
|2|157|818|−2646|94|2740|

The [triple arithmetic](../higher/allred56.md#triple-arithmetic) gives
$$
 \sum_{|S|=3} (F,F^c,G-G^c)=(745,2060,-6525),\qquad
 \sum_{|S|=3}G\equiv2\pmod7 .
$$
Indeed the first three rank means have degree at most five.
Interpolate them from ranks $0,1,2,9,10,11$ and multiply by 165.
Modulo seven, $G\equiv2^k F^2$, so the rank polynomial of $G$ is
divisible by $(1+z)^5(1+2z)$ from the degree bounds on $G$ and
$F^2$. Its quotient has degree at most five and is determined
by the first and last three coefficients of the rank polynomial.

Write $s_v$ for the total of $R$ over pairs containing a red vertex
$v$. The sum of $R$ over triples containing $v$ is
$$
 -21\cdot6+6s_v+(325-s_v)-6\cdot75+21\cdot11=-20+5s_v .
$$
This uses the same ten-variable interpolation as in the triple
arithmetic, with the vertex present and ranks $0,1,8,9,10$ known.
The total of $s_v$ over the eight red vertices is
$2(1+43+26\cdot4)+24\cdot6=440$. Hence the sum of $iR$ on triples
is $2040$, where $i$ counts their red vertices.

## Counting triples

Use two blocks $A,B$, with the two exceptional pair counts imposed.
The first four certificates give the following upper bounds.

| Triples counted | Upper bound |
|---|---:|
| Mixed triples with $x=0$ or $3$ |16|
| All triples with $y\le1$ |15|
| All triples with $y\ge6$ |14|
| One-color triples outside state $(3,2)$ |27|

As in the previous proof, for cost $c$ and integer vector $w$,
the upper bound on $10^{15}cz$ is
$wb-1024\min(0,\min_j((wM)_j-10^{15}c_j))$
for nonnegative populations $z$ and constraints with matrix $M$
and right side $b$. Weights on inequality rows are nonnegative.

Try counts $(h,i,j,k,l,m)$ in $L_2$ order for the 108 mixed triples,
with $h+i+l+m\le16$. In this enumeration only, the letter $i$
is a count of triples. Subtract their contributions from the four
rank-three targets. Apply the [one-color enumeration](../higher/allred56.py)
called ordinary to the remaining 57 triples in $L_0$ order.
It solves the three integer moment equations, checks the fourth
modulo seven and requires the prescribed total. Apply the three
other bounds in the table. This leaves 140 combined populations.

Choose the state of the sole $BBB$ triple. This fixes the vector
of $AAA$ counts. To divide the mixed vector into $ABB$ and $AAB$,
give it initially weight two for the sum of $iR$. Then subtract the
$R$ total of the desired $ABB$ vector to reach 2040. In $L_2$
order the $R$ values are $(1,43,6,4,3,24)$. Choose the first, second,
fifth and sixth entries for $ABB$. Its total 24 and the required
$R$ sum determine its two remaining entries. Keep only valid splits.

For each pair the number of parity-changing neighbors is five
modulo three. The reference exponent counting reds gives eight,
also five modulo three. Subtract the two laws. At a blue pair
the even $ABB$ triples and odd $BBB$ triples through it have
opposite signs in the difference. Summing over blue pairs counts
the $BBB$ triple three times. Thus the number of even $ABB$ triples
is divisible by three. The same reasoning at red pairs shows the
number of odd $AAB$ triples is divisible by three.

These tests give 752 separated populations. Fix the triple counts
in the two-block model and apply 24 exclusion vectors. There remain
28 candidates. Next distinguish the two vertices of the $(0,7)$
pair from the other six reds. Require the $(0,1)$ pair to intersect
the distinguished pair in zero or one vertices, testing each case
separately. Keep the same triple counts summed over the two red
blocks. Eight and eleven exclusion vectors respectively leave just
the same population in each case.

| Composition | Counts in list order |
|---|---|
| $BBB$ | 1, 0, 0, 0, 0, 0, 0 |
| $ABB$ | 0, 0, 23, 0, 1, 0 |
| $AAB$ | 0, 2, 8, 73, 0, 1 |
| $AAA$ | 4, 3, 3, 2, 1, 43, 0 |

## Why the last population fails

Every $ABB$ triple is odd. There are nine odd $AAB$ triples and
seven even $AAA$ triples.

For each blue vertex make a graph on the reds whose edges complete
it to an odd triple. Each degree is divisible by three, by the
neighbor law at the mixed pair and the absence of even $ABB$
triples. A nonempty graph needs at least six edges. Thus just one
graph $H$ is nonempty and it has nine edges. A degree at least
six would force degree sum at least $6+6\cdot3=24$. Therefore
$H$ is cubic on six vertices and has two isolated vertices.

Form the hypergraph of the seven even $AAA$ triples. Let $c_{uv}$
be the number through a red pair $uv$. The neighbor law there gives
$$
 c_{uv}\equiv{\bf1}_{uv\in H}\pmod3 .
$$
Indeed both deletions are odd, $6-c_{uv}$ red extensions are odd and
the number of odd blue extensions is the indicated graph entry.
Summing over partners of $u$ shows that its hypergraph degree $d_u$
is divisible by three since $\sum_{v\ne u}c_{uv}=2d_u$.

Each of the six nonisolated graph vertices has $d_u\ge3$. If either
isolated vertex belonged to a hyperedge, its link would be a nonempty
graph with all degrees divisible by three and hence at least six edges.
This would exceed the degree sum $3\cdot7=21$. Thus the six positive
hypergraph degrees are $6,3,3,3,3,3$.

At the vertex $u$ of degree six, each of the five possible partners
has degree three, so $c_{uv}\le3$. For the three neighbors in $H$ the
congruence forces $c_{uv}=1$. The sum over partners is at most
$3+2\cdot3=9$, contradicting $2d_u=12$. This proves the theorem.

Run the [checker](two56.py) with Python 3.10 or later. It imports
the two earlier checkers and uses only the standard library.

~~~sh
python -B two56.py
~~~
