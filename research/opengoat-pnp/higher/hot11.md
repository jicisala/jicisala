# The remaining eleven-red height-ten branch

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume the second alternative of [the height reduction](flowproof.md)
with $p=11$. Put $Y=X\setminus\{c\}$ and set
$R(S)=(F(S)+F(X\setminus S))/3$. The graph from that reduction is
empty. For every pair $e\subset Y$ let $(x,y)$ be its two exponents,
and $(u,v)$ those of $e\cup\{c\}$. The state lists in order are

$$
\begin{aligned}
 L &= ((0,1),(0,7),(1,0),(1,6),(2,3),(2,9)),\\
 H &= ((1,0),(1,2),(1,6),(1,8),(3,2),(3,4),(3,8)).
\end{aligned}
$$

These follow from reflection. In particular $u$ is odd, and the
predecessor residue of the triple is $x\bmod 2$ since both pairs
touching $c$ are even. For a triple $T\subset Y$, the predecessor
residue of $T\cup\{c\}$ likewise equals $h(T)\bmod 2$, because
its other three predecessors are all odd.

Use the same linear equations and inequalities as in the height
reduction, with blocks $\{c\}$, a marked subset of $Y$ of size
zero or two, and the rest of $Y$. Require all $c$-triples odd.
For triples $T\subset Y$ of each block composition, equate the
number with each parity to the number of $T\cup\{c\}$ with
corresponding predecessor residue, also excluding residue two.

Let $L_j,H_j$ denote populations in the lists, indexed from zero.
Marking two coordinates and maximizing the indicator of their pair
state $(2,9)$ gives a bound below one. Thus $L_5=0$. The unmarked
bounds, after rounding, are
$$
 L_0\le4,\quad L_1\le5,\quad L_2\le1,\quad
 H_0\le4,\quad H_1\le5,\quad H_2\le6,\quad H_4\le5,\quad H_5\le4.
$$
The number $m=L_2+L_3=H_1+H_3+H_5$ lies between 4 and 21.
Odd pairs in $Y$ form a graph with every degree divisible by three
by adjacency at the red singletons, hence $3\mid m$.
The total $H_0+H_1+H_2+H_4+H_5$ is five or six.

One more relation follows from the cubic
$D(S)=R(S\cup\{c\})-R(S)$ on $Y$. Complementing within $Y$ negates
$D$. Its means at ranks $0,1,9,10$ are $331,166,-166,-331$.
The means are polynomial in the rank of degree at most three since
a degree-$j$ monomial has mean $\binom{k}{j}/\binom{10}{j}$.
Interpolation gives mean $3009/45$ at rank two. Consequently
$$
 (1,2,22,86,4,8,88)\cdot H-(1,43,1,22,4,172)\cdot L = 3009.
$$

The [checker](hot11.py) enumerates all 938 pairs of population
vectors meeting these restrictions and having total 45 in each list.
Add the populations as equality rows. Unmarked bounds exclude
all but 17 candidates. For each type with positive population one
can mark a pair realizing that type. On the two-coordinate marked
system, a bound below one for the indicator at the marked pair
therefore excludes the candidate. These bounds leave four possibilities.

| $L$ | $H$ |
|---|---|
| 1, 1, 0, 15, 28, 0 | 1, 0, 4, 15, 1, 0, 24 |
| 1, 1, 0, 15, 28, 0 | 1, 1, 4, 14, 0, 0, 25 |
| 2, 0, 0, 18, 25, 0 | 1, 0, 5, 18, 0, 0, 21 |
| 2, 1, 0, 15, 27, 0 | 2, 0, 4, 15, 0, 0, 24 |

The verification uses [integer weights](hot11.json).
Since the populations affect only the right sides, the checker
evaluates each weight vector simultaneously on all candidates.
Run `python -B hot11.py` next to the height checker.
