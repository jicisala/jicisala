# Correct same-color pairs are impossible with eight red vertices

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the proof and checked the integer certificates.
This research note has not undergone peer review or formal verification.

Let $X=A\sqcup B$ with eight red vertices $A$ and three blue vertices
$B$. The integer exponent $0\le h(S)\le |S|$ equals one on red
singletons and zero on blue singletons. Suppose
$$
 F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)},\qquad
 \deg F\le5,\quad \deg G\le6
$$
in multilinear membership coordinates, and suppose $h\le8$ everywhere.

**Theorem.** There is a red pair $e$ with $h(e)\ne2$ or a blue
pair $e$ with $h(e)\ne0$. There is no assumption on the mixed pairs.

## Two possible partitions

Suppose all same-color pairs are correct. At each vertex the number
of mixed pairs of even exponent is a multiple of three by the
[parity graph argument](eight56.md#the-graph-of-parity-changes).
Consequently the mixed pairs of even exponent are exactly $D\times B$
for a red set $D$ of size $w=0,3$ or $6$. The case $w=0$ would
give agreement on every pair, excluded by the
[pair restriction](eight56.md). Put $C=A\setminus D$.

Use $(x,y)=(h(S),h(S^c))$ and $k=|S|$. Write the composition of $S$
as $s=(d,g,b)$, counting vertices from $D,C,B$ in that order.
For the two remaining choices $w=3,6$, reflection gives the states
below.

| Pair | State |
|---|---|
| Two red vertices | $(2,3)$ |
| Two blue vertices | $(0,5)$ |
| $CB$ | $(1,4)$ |
| $DB$ | $(0,3)$ or $(2,5)$ |

Let $t$ count $DB$ pairs of state $(0,3)$. For a triple, precisely
the $gb$ pairs of type $CB$ are odd. Thus its possible states form
the following list indexed by $gb$.
$$
\begin{aligned}
 L_0&=((0,5),(1,0),(1,6),(2,1),(2,7),(3,2),(3,8)),\\
 L_1&=((0,3),(1,2),(1,8),(2,5),(3,4)),\\
 L_2&=((0,1),(0,7),(1,4),(2,3),(3,0),(3,6)).
\end{aligned}
$$
Write $o,p,q$ for the triple populations in these lists, initially
combining all compositions using the same list. Their respective
totals are
$$
57+3w+3\binom w2,\qquad 3w(8-w),\qquad
3(8-w)+3\binom{8-w}2.
$$

## Bounds and rank equations

Use the [population and incidence equations](eight56.md#the-population-equations)
with blocks of sizes $w,8-w,3$, imposing the pair and triple lists
just given in place of the parity assumption there. The
[42 integer certificates](mixed8.json) give $0\le t\le5$ when $w=3$
and $6\le t\le7$ when $w=6$. They also give the following inclusive
intervals in list order. An entry 0 means that the count must vanish.
Intervals extending to the full class size use that trivial bound.

| $w$ | List | Intervals |
|---:|---|---|
|3|$L_0$|2–24, 0–1, 0–7, 0–5, 0–2, 48–68, 0–1|
|3|$L_1$|0–45, 0–11, 0, 0–11, 0–43|
|3|$L_2$|0–3, 0–1, 0–31, 13–45, 0–1, 0–4|
|6|$L_0$|35–41, 0, 0–2, 0–1, 0, 77–84, 0|
|6|$L_1$|7–24, 0–3, 0, 0–2, 12–28|
|6|$L_2$|0–1, 0, 0–9, 0–9, 0, 0–1|

Specifically the checker proves $cz<L$ by testing
$$
 ub-1024\min\bigl(0,\min_j((uM)_j-10^{15}c_j)\bigr)<10^{15}L.
$$
Here $z$ contains nonnegative populations totaling $1024$, $M,b$
are the constraint matrix and right side, and $u$ has nonnegative
entries at the rows of type $\le$. Lower bounds use negated costs.

The sums of $F,F^c,G,G^c$ at ranks zero, one and two are
$$
\begin{aligned}
 &(1,32,1,64),\\
 &(19,224,14,608),\\
 &(163+6w-3t,\ 704+48w-24t,\ 88-3w+3t,\ 2608-48w+48t).
\end{aligned}
$$
Use the [rank-three calculation](../higher/allred56.md#triple-arithmetic).
Interpolate rank means of $F,F^c,G-G^c$ at three from the six
known ranks $0,1,2,9,10,11$. For $G$ modulo seven, the rank polynomial
is divisible by $(1+z)^5(1+2z)$ because $\deg G\le6$ and
$G\equiv2^k F^2$ with $\deg F^2\le10$. The first and last three
coefficients determine the quotient. Thus on triples,
$$
\begin{aligned}
 \sum F&=667+84w-42t,\\
 \sum F^c&=1382+294w-147t,\\
 \sum(G-G^c)&=-5895+225(w-t),\\
 \sum G&\equiv4(w-t)-8\pmod7 .
\end{aligned}
$$

Enumerate $p,q$ in their intervals with the required totals.
Subtract their contributions to the four sums. For the remainder
both $32\sum F-\sum F^c$ and $\sum(G-G^c)$ must be divisible by
63, as seen directly on $L_0$. The checker groups $p$ by these
residues to speed up the enumeration. It then uses the
[one-color routine](../higher/allred56.py) called ordinary to enumerate $o$
under the remaining moment equations, checking the count intervals.
For $w=6$ nothing survives. For $w=3$ the six choices of $t$ give
79, 75, 71, 53, 37 and 10 populations respectively.

## Separating the ten compositions

Now $w=3$ and the block sizes are $P=(3,5,3)$. Set $R=(F+F^c)/3$.
For a vertex $v$ let $s_v$ be the sum of $R$ over incident pairs,
and let $\tau_v$ count incident $DB$ pairs of state $(0,3)$.
The rank sums of $R$ at zero, one and two are $11,81,343-9t$.
By [interpolation with a vertex fixed](two56.md#rank-sums),
the sum of $R$ over triples containing $v$ is
$$
 -15R(v)+5s_v+343-9t-6\cdot81+21\cdot11
 =
 \begin{cases}
 318-9t-45\tau_v&v\in D,\\
 228-9t&v\in C,\\
 363-9t-45\tau_v&v\in B.
 \end{cases}
$$
Indeed $s_v$ is respectively $64-9\tau_v,46,88-9\tau_v$.
Summing over $D$ and $B$ gives
$$
 \sum dR=954-72t,\qquad \sum bR=1089-72t.
$$

There is a second test from the neighbor law. For a pair composition
$J=(d,g,b)$ the number of odd triples through any such pair is congruent to
$$
 u(J)=5+gb-d-g \pmod3 .
$$
The number of odd neighbors is congruent to five for an even pair
or six for an odd one, and $d+g$ of its predecessors are odd.
For vectors write $\binom{s}{J}=\prod_i\binom{s_i}{J_i}$.
If $O_s$ counts odd triples of composition $s$, it follows that
$$
 \sum_s \binom{s}{J}O_s\equiv \binom{P}{J}u(J)\pmod3 .
$$

Split the combined vectors into the ten compositions with totals
$\binom P s$. Only $DCB$ uses $L_1$. Split $L_2$ into $CBB,CCB$,
then $L_0$ into $BBB,DBB,DDB,DDD,DDC,CCC,DCC$. Check both weighted
sums and all six pair congruences. The checker applies individual
tests as soon as their counts are known. In particular the $CB$
congruence already requires the odd counts in $p$ and $q$ to
agree modulo three. Of the 325 combined populations, the splitting
produces 25 candidates, two with $t=0$, 21 with $t=2$ and two with $t=4$.

## Testing each block of vertices

Write $z_s$ for the candidate counts by state within composition
$s$. At a vertex in block $j$ try counts $0\le y_s\le z_s$ of
incident triples, requiring total $\binom P s s_j/P_j$ at each
composition. Check the displayed vertex sum of $R$ for a permissible
$\tau_v$ between zero and $\min(3,t)$, with $\tau_v=0$ on $C$.
Let $o_s$ count odd triples in $y_s$. For each partner block $l$,
double counting gives
$$
 \sum_s(s_l-\delta_{jl})o_s\equiv
 (P_l-\delta_{jl})u(e_j+e_l)\pmod3 ,
$$
where $e_j$ is the unit vector of block $j$.

For each block choose a multiset of $P_j$ such vertex profiles.
Its counts at $s$ must sum to $s_j z_s$ entrywise, and the
$\tau_v$ values must sum to $t$ in $D$ and $B$ and to zero in $C$.
The checker tries the profiles in nondecreasing index order and
discards any choice exceeding the remaining target. None of the
25 candidates passes in all blocks. This proves the theorem.

Run the [checker](mixed8.py) with Python 3.10 or later alongside
the earlier files. It uses only the standard library.

~~~sh
python -B mixed8.py
~~~
