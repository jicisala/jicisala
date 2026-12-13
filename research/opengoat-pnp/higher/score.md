# Eliminating the four eleven-red height-ten profiles

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume the hypotheses of [the height reduction](flowproof.md) for
eleven coordinates with caps five and six and $h(X)=5$.

**Theorem.** If all eleven singleton exponents are one, then
$h(S)\le8$ for every $S$.

The height reduction leaves the possibility of one vertex $c$ with
$h(X\setminus\{c\})=10$. We exclude the four profiles left by
[the marked-pair argument](hot11.md), using their order in that
table. The proof uses [integer certificates](score.json) with a
[standard-library Python checker](score.py).

## A count at a marked vertex

Write $Y=X\setminus\{c\}$. For each pair $e\subset Y$ assign two
labels, the indices of the states of $e$ and $e\cup\{c\}$ in
the following lists, starting with zero. A state gives the exponents
at a set and its complement.

$$
\begin{aligned}
 L&=((0,1),(0,7),(1,0),(1,6),(2,3),(2,9)),\\
 H&=((1,0),(1,2),(1,6),(1,8),(3,2),(3,4),(3,8)).
\end{aligned}
$$

For $v\in Y$ let $\ell_i,r_j$ count pairs containing $v$ of the
indicated $L,H$ types. In all four profiles $L_2$ and $H_5$ are
absent. Thus the degree of $v$ in the graph of pairs of odd first
exponent is $\ell_3$. By the neighbor congruence at the singleton
$\{v\}$ this degree is divisible by three. Indeed its other incident
pair, with $c$, is even, and the deletion is even, so $11-\ell_3$
is five modulo three. Moreover $\ell_3=r_1+r_3$ since the odd
pair label is detected by the predecessor residue at $e\cup\{c\}$.

Define the local integer
$$
 q_v=3\ell_1+\ell_3+6r_0+6r_1+3r_2+6r_4 .
$$
It is divisible by three. Its sum is twice the same linear form
on the global profile. The certificates below give these bounds.

| Profile | Sum of $q_v$ | Lower bound on each $q_v$ | Additional bounds when $q_v\le6$ |
|---|---:|---:|---|
| 1 | 84 | $>6$ | |
| 2 | 84 | $>6$ | |
| 3 | 78 | $>5$ | $\ell_0+\ell_1+r_0<1,\ \ell_3<6$ |
| 4 | 84 | $>5$ | $\ell_0+\ell_1+r_0<1,\ \ell_3<3$ |

The first two profiles are impossible since ten scores of at least
nine sum to at least 90. In the last two, some vertex has score six.
At every such vertex $\ell_0=\ell_1=r_0=0$. Since $H_1$ and $H_4$
are absent in these profiles, $6=\ell_3+3r_2$.

In profile 3 there must be at least four vertices with score six,
by the total of 78. If all had $\ell_3=0$, the 18 odd pairs would
have to lie among at most six vertices, giving at most 15 pairs.
Thus one of these vertices has $\ell_3=3$. In profile 4 each vertex
of score six has $\ell_3=0$. Using the two totals of nine incident
pairs, we have forced the following local counts at a suitable vertex.

| Profile | $(\ell_0,\ldots,\ell_5)$ | $(r_0,\ldots,r_6)$ |
|---|---|---|
| 3 | $(0,0,0,3,6,0)$ | $(0,0,1,3,0,0,5)$ |
| 4 | $(0,0,0,0,9,0)$ | $(0,0,2,0,0,0,7)$ |

## Exact inequalities and rounding

Use the same population system as in [the marked-pair argument](hot11.md)
with blocks $\{c\},\{v\},Y\setminus\{v\}$. This is the call
`base(1)` in [hot11.py](hot11.py). Add the global profile as
equality rows. Each population is a nonnegative integer. Their sum
is 1024 since the representatives have size at most five.
The local counts are given by the same indicators as the global
ones multiplied by the indicator of $v$ in the representative.

For an integer objective vector $g$ and integer row weights $w$,
let $M,b$ collect the current equations and upper inequalities,
requiring nonnegative weights on all upper inequalities. Then with
$K=10^{15}$,
$$
 K g\cdot z\le w\cdot b-
       1024\min_j\big((wM)_j-Kg_j\big).
$$
This follows from $wMz\le w\cdot b$, nonnegativity of $z$ and its
total mass. Apply the bound to $-q_v$ to check the lower bounds in
the first table. For the two conditional bounds append $q_v\le6$
and use the indicated count objectives.

For profiles 3 and 4 also insert the forced incident counts as
equations. The certificate supplies successive triples $(g,u,w)$
with $g,w$ stored as lists of index and integer value. The checker
evaluates the displayed right side and requires it to be strictly
less than $K(u+1)$. As $g\cdot z$ is integral, append $g\cdot z\le u$
and continue. After 43 such inequalities for profile 3 and 90 for
profile 4, the certificate uses $g=0$ and gives a strictly negative
upper bound in each case. This excludes both profiles and proves the
theorem. The certificate search used numerical linear programming.
Only integer arithmetic is needed to verify each step.

Run `python -B score.py` with Python 3.10 or later alongside
the preceding checkers and their data. It rechecks the four-profile
reduction before the new bounds.

~~~text
total 938
marked 0 survivors 17
marked 2 survivors 4
1 total 84 all local scores at least 9
2 total 84 all local scores at least 9
3 total 78 rounded inequalities 43 excluded
4 total 84 rounded inequalities 90 excluded
~~~
