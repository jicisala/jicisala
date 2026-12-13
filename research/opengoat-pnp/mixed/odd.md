# Four red singletons with all red pairs odd

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [quartic setting](local.md), with exactly four red singletons $A$
and all mixed pairs standard. No bound on the number $b$ of blue
coordinates is imposed. This note rules out the case in which every
red pair has exponent one.

Write $R=(F-F^c)/3$ as before. A red pair has $F=2,R=-10$, since
reflection gives the complementary exponent five. The corresponding
monomial coefficients are $f_e=-1,\rho_e=-11$. Every red triple $D$
has three odd predecessors. Its state can be enumerated by reflection
with $0\le x\le3,0\le y\le8$. Subtracting lower coefficients gives
$$
 f_D=F(D)-1,\qquad \rho_D=R(D)+29.
$$
All permutations of the four triples are induced by permutations of
the four vertices. Take the four states in sorted order. The vanishing
quartic coefficient of $R$ and the formula for the top coefficient of
$F$ give
$$
 R(A)=57+\sum_D R(D),\qquad f_A=F(A)-\sum_D F(D)+5 .
$$
Trying each top state satisfying reflection and this $R$ identity
leaves 20 bases. On each one we need
$$
 \sum_{v\in B}f_{D\cup\{v\}}=g_D:=3\rho_D-2f_D-f_A .
$$
This follows by comparing coefficients at $D$ in $3R=F-F^c$.

For a single blue bit $v$, let $\Delta U(S)=U(S\cup\{v\})-U(S)$
on red inputs. Both $\Delta F$ and $\Delta R$ vanish through red
rank one because the mixed pairs are standard and $h\le 8$.
For each $e\cup\{v\}$ all three predecessors are odd. Try all six
states there independently for the six red pairs. Force
$$
 \Delta R(S)=\sum_{e\subseteq S}\Delta R(e),\qquad
 \Delta F(A)=\sum_D\Delta F(D)-\sum_e\Delta F(e),
$$
where $e,D$ always range over red pairs and triples respectively.
These equations express degrees at most two and three for the
differences. Enforce reflection as well on each triple and the
full red set with $v$ added. Each surviving column gives
$f_{D\cup\{v\}}=\Delta F(D)-\sum_{e\subset D}\Delta F(e)$.

The [integer check](odd.py) finds between four and seven possible
columns per base. For **every** base there is a red triple $D$ such
that $g_D\ne0$ and every possible column satisfies
$g_D f_{D\cup\{v\}}\le0$. Summing would give $g_D^2\le0$.
This contradiction does not depend on the number of columns.

Run `python -B odd.py` with Python 3.10 or later.
