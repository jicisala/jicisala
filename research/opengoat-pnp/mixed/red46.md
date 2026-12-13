# Excluding mixed-pair anomalies at caps four and six

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ have ten elements. For integers $0\le h(S)\le |S|$, suppose
$F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have integer multilinear
degrees at most four and six. Put $A=\{i:h(\{i\})=1\}$ and $B=X\setminus A$.

**Theorem.** Every such table satisfies $h(S)=|S\cap A|$.

We use the [four-red theorem and mixed-pair criterion](../deviations/quartic.md).
In particular $|A|=4$, $|B|=6$, $h\le6$, and it suffices to show
$h(\{i,b\})=1$ for all $i\in A$, $b\in B$. We retain the necessary
bound $-\sum_{e\subset A,\ |e|=2} R(e)\le29$ from that proof.

## States and faces

For a table $V$ write $V^c(S)=V(X\setminus S)$ and put
$$
 R=(F-F^c)/3,\qquad T=G-G^c.
$$
These two antisymmetric tables have degrees at most three and five
because the highest even terms cancel. At each input $S$, the state is
$(x,y)=(h(S),h(X\setminus S))$. It determines the three values
$$
 F=2^x,\qquad R=(2^x-2^y)/3,\qquad T=2^{k-x}-2^{10-k-y},\qquad k=|S|.
$$
The [reflection law](../frontier/quartic10.md) gives, with $j$ odd
exponents among the immediate predecessors of $S$,
$$
 y\equiv x+4-2r\pmod6,\qquad
 r=\begin{cases}j&x\text{ even},\\ k-j&x\text{ odd}.\end{cases}
$$
In particular $R$ is integral. For $k\le6$ list the states by
increasing $x$, then $y$, respecting this congruence and
$0\le x\le k$, $0\le y\le\min(6,10-k)$. The list depends on $j$
only modulo three.

The **base** records these states on every subset of $A$. A
**column** for $b\in B$ records them on the 16 inputs $S\cup\{b\}$
with $S\subseteq A$. Complementation always uses all ten coordinates.

The checker generates bases in increasing subset-mask order, then
generates every single column over each base. At singletons $x$ is
fixed by the color. At red pairs use the bound above, which can be
tested incrementally since the individual terms $-R(e)$ are
nonnegative. Compute each monomial coefficient by subtracting the sum
of proper-subset coefficients from the current value. Require zero for
coefficients of $R$ above size three and of $F$ above size four. The
base is taken least under all 24 red permutations, using $8x+y$ to
encode each state.

## Necessary sums across six columns

Let $\rho_U,f_U,\tau_U$ denote the monomial coefficients of $R,F,T$.
For red pairs $e$, red triples $D$ and the full red set $A$,
$$
\begin{aligned}
 \sum_{b\in B}\rho_{e\cup\{b\}}
    &=-2\rho_e-\sum_{D\supset e,\ D\subseteq A,\ |D|=3}\rho_D,\\
 \sum_{b\in B}f_{D\cup\{b\}}
    &=3\rho_D-2f_D-f_A,\\
 \sum_{b\in B}\tau_{A\cup\{b\}}&=-2\tau_A.
\end{aligned}
$$
Indeed the coefficient at $U$ of a complemented polynomial is
$(-1)^{|U|}$ times the sum of its coefficients at supersets of $U$.
Use $R^c=-R$, $F-F^c=3R$, $T^c=-T$ at the respective sizes two, three
and four.

These are eleven exact sums. For each of the 16 red inputs, mark a
column by one if its exponent has parity different from the base
there, and zero otherwise. The sum of these marks is congruent to
four minus the number of parity changes along the four red directions,
modulo three, by the earlier adjacency identity. Thus the column
vector has 27 entries. For each coordinate, intersect its target set
with the interval from six times the least remaining value to six
times the largest. For a proposed column, add that entry to the
corresponding interval for five remaining columns. Discard the column
if this misses the interval between the extreme remaining targets.
Repeat until stable. Repetition of columns is allowed at this stage.

## Compatibility of two columns

Take two distinct blue coordinates $b,d$, allowing their columns to
be identical. For every red subset $S$ the unknown state at
$S\cup\{b,d\}$ must satisfy reflection. Its predecessors consist of the
two known column entries at $S$ and the previously chosen entries in
the two-blue slice at the immediate predecessors of $S$.

For $V=R,F,T$ put
$$
 D_V(S)=V(S\cup\{b,d\})-V(S\cup\{b\})-V(S\cup\{d\})+V(S).
$$
This difference retains only monomials containing both blue
coordinates and removes both variables, so its red degree is at most
one, two or three, respectively. In particular for $m=|S|$,
$$
\begin{aligned}
 D_R(S)&=\sum_{i\in S}D_R(\{i\})-(m-1)D_R(\varnothing)
       &&(m\ge2),\\
 D_F(S)&=\sum_{e\subset S,\ |e|=2}D_F(e)
 -(m-2)\sum_{i\in S}D_F(\{i\})
 +\binom{m-1}{2}D_F(\varnothing)
       &&(m\ge3).
\end{aligned}
$$
These formulas follow by evaluating the polynomials from their
values through ranks one and two. Finally require
$\sum_{S\subseteq A}(-1)^{|S|}D_T(S)=0$.

For speed, first run the two-column test separately on each three-red
restriction. Equal restrictions share a table, after permuting red
labels. Record the choices on red subsets of size at most two.
The empty-set choice has four possibilities. Each singleton choice
has at most five, and each pair has at most five after its $R$ is
fixed. These bounds follow by direct enumeration and are checked in
the program. The resulting seven indices fit into
$4\cdot5^6=62500$ words. For the red triple, both $F$ and $R$ are
forced, determining $x,y$ uniquely if a state exists.

Relabel each word back to the four-red coordinate system and combine
the four lists, requiring equality on all overlaps. The stored indices
on a common subset refer to the same list once the lower choices
agree, since both the predecessor count and the forced $R$ then
agree. Every actual two-blue slice therefore occurs in this join.
The checker reconstructs each combined word on all four red
coordinates, testing the displayed constraints, including the last
$T$ equation. A successful word makes the columns compatible.

## Exhaustive conclusion

Make a graph on columns with compatibility as adjacency, including
loops. For permutations of the red coordinates preserving the base,
the checker computes their induced permutations of columns.
To test an unordered pair it suffices to move the member with the
larger orbit minimum to that minimum and try every partner with
smaller or equal orbit minimum. Restore all images of successful pairs.

Enumerate six mutually compatible columns in nondecreasing order,
allowing a repeated column only at a loop. At each step intersect
the available list with the chosen column's neighbors of at least
its own index. Use the coordinate intervals for the remaining number
of choices and test all eleven required sums and all sixteen residues
at completion. Any solution gives such a multiset, since every two
of its blue coordinates pass the compatibility test.

The largest three-red table has 1,698 projected columns, so the index products fit signed 32-bit integers. Pair totals use 64-bit counters. The [integer run](red46.txt) gives the following counts.

| Stage | Count |
|---|---:|
| Red bases | 5,634 |
| Columns before interval tests | 3,659,643 |
| Bases after interval tests | 2,170 |
| Columns after interval tests | 2,005,236 |
| Distinct three-red tables | 56 |
| Direct column-pair tests | 3,079,488,010 |
| Compatible unordered pairs including loops | 120,110 |
| Six-column multisets | 1 |
| Multisets with an incorrect mixed exponent | 0 |

Thus every mixed pair has exponent one and the mixed-pair criterion
proves the theorem. The [dimension-independent mixed-pair theorem](cross.md) gives an alternative last step.

## Reproduction

The [standalone checker](red46.cpp) requires C++17. The optional
argument is the number of worker threads, default one. No input files
are needed.

~~~text
g++ -O3 -std=c++17 -pthread red46.cpp -o red46
./red46 6
~~~
