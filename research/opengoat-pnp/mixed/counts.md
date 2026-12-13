# Twelve coordinates and the size of the red group

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$ satisfy the integer
conditions of the [twelve-coordinate theorem](twelve.md). Let
$A=\{u:h(\{u\})=1\}$, $p=|A|$, $i=|S\cap A|$, and suppose $h(S)=i$
for all pairs.

**Theorem.** At caps $(5,7)$ or $(6,6)$, $p$ equals the cap of $F$.
No conditions are imposed on triples or on complementary exponents.

Reflection at the origin, or the adjacency identity, gives
$p\equiv a\pmod3$. For $(5,7)$ this leaves $2,5,8,11$.
The [marked-state tests](more12.md) exclude $8,11$ and the
[two-red computation](more12.md#five-and-seven-with-two-red-vertices) excludes $2$.

At $(6,6)$ we may exchange the factors, which exchanges the two
colors and preserves agreement on pairs. Take $p\le6$, so that
$p=0,3,6$. The [marked-state tests](more12.md) exclude $3$.
Here is a short exclusion of $0$ using only the modulus seven
after reflection.

## Excluding the case of zero red singletons

Suppose $p=0$. Write $G^c(S)=G(X\setminus S)$, $T=G-G^c$, and let
$T_k$ denote the sum of $T$ on rank $k$. The top even terms cancel
under complementation, so $T$ has degree at most five. Its rank means
are a polynomial of degree at most five since a monomial on $d$
bits has mean $\binom kd/\binom{12}d$. Interpolating at rank three
from ranks $J=(0,1,2,10,11,12)$ gives
$$
 T_3=84T_0-28T_1+7T_2+T_{10}-7T_{11}+28T_{12}
    =56T_0-21T_1+6T_2 .
$$
Indeed the multiplier of $T_j$ in the first equality is
$\binom{12}3\binom{12}j^{-1}\prod_{l\in J\setminus\{j\}}(3-l)/(j-l)$.
The second equality uses antisymmetry.

On a pair $e$, $h(e)=0$ and the complementary exponent is zero or
six by reflection. Since $2^3\equiv1\pmod7$, this gives
$$
 T_3\equiv6T_2\equiv6\binom{12}{2}(4-2^{10})\equiv1\pmod7.
$$
All predecessors of a triple are even. Thus there are zero or
three parity-changing deletions and $y=h(S^c)\equiv h(S)=x\pmod6$.
Consequently $T(S)=2^{3-x}-2^{9-y}\equiv0\pmod7$ on every triple.
This contradicts the sum and completes the proof.

## What follows

For $(6,6)$ the [lower bound on swapped triples](triples12.md)
now holds without assuming the size of the red group in advance.
The only hypothesis beyond the original integer model is agreement
on pairs. For $(5,7)$ we know the correct group size but have not
eliminated triple deviations. Neither case gives an unconditional
classification on twelve coordinates.

The [arithmetic check](sums.py) verifies the interpolation weights,
the residues and the vertex sums used in the two-red computation.
