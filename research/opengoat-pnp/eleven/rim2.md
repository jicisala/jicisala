# Seven-subsets of an eight-set of exponent eight

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume caps five and six on eleven coordinates with two red
singletons and exactly three pairs whose exponents differ from the
number of reds they contain. For a set $S$ abbreviate its state
$(h(S),h(X\setminus S))$ to $(x,y)$.

**Theorem.** If $|U|=h(U)=8$, at least seven of its eight
seven-subsets have exponent seven. The eighth has odd exponent.
At least one of the seven-subsets of exponent seven has a
complement of exponent four. Thus both members of that complementary
pair attain their sizes.

The [preceding result](peak2.md) shows that $T=X\setminus U$ is a
blue triple of state $(3,8)$. It contains the unique pair $E$ of
state $(2,7)$. Write $T=E\cup\{c\}$. The two red vertices form
a pair of state $(2,3)$ and all pair parities are ordinary.
Call a vertex $v\in U$ deficient if $h(U\setminus\{v\})<7$.
Write $d$ for their number and $r$ for the number of red ones.

Use the eight [inventories](three2.md) for red-pair state $(2,3)$
with exactly one triple of state $(3,8)$. We number them by
zero-based index in the third list of surviving inventories in
[the data](three2.json). Use the [population equations and
inequalities](../higher/flowproof.md) with height bound eight.
Fix the eighteen inventory counts, the red pair and all pair
parities. Require the pair of state $(2,7)$ to be $E$ and the
triple of state $(3,8)$ to be $T$. A triple with $a$ reds has
$a(3-a)$ odd predecessors, so keep only states with that
predecessor residue modulo three.

First use the blocks $E,\{c\}$, the six remaining blues and the
two reds. Impose at most five occurrences of $y=7$ on the eight
extensions $T\cup\{v\}$. Four integer inequalities exclude every
inventory. Hence $d\le2$. Since $x+y$ is odd, every extension
with $y=7$ has even first exponent. The number of odd extensions
of $T$ is divisible by three by the neighbor law because $T$ has
odd exponent and no odd predecessor. There can be at most two
such extensions, so there are none. This proves the oddness claim.

Now test each possible $d,r$ separately. After $E,\{c\}$ use
blocks of sizes $6-d+r,d-r,2-r,r$, splitting the other blues
and then the reds into ordinary and deficient vertices. Omit empty
blocks. Require every extension of $T$ to have even first exponent
and to have $y=7$ exactly when the added vertex is ordinary.

| $d$ | $r$ | Integer inequalities | Remaining inventory indices |
|---:|---:|---:|---|
| 2 | 0 | 4 | none |
| 2 | 1 | 4 | none |
| 2 | 2 | 5 | none |
| 1 | 0 | 4 | 15, 16, 27, 37 |
| 1 | 1 | 3 | 15, 16, 27, 37 |
| 0 | 0 | 3 | 15, 16, 25, 27, 37 |

Thus $d\le1$. Repeat the last three tests while forbidding
state $(4,7)$ on every extension of $T$. Four inequalities per
test exclude all inventories. This proves the remaining assertion.
Existence in the five surviving inventories is open here.

## Six-subsets

At least eight six-subsets of $U$ have exponent six. If $d=0$
this improves to at least twenty.

Indeed put $F_k=\sum_{S\subseteq U,\ |S|=k}2^{h(S)}$.
The rank means $F_k/\binom8k$ are polynomial of degree at
most five, since a monomial on $j$ variables has mean
$\binom kj/\binom8j$. Interpolation at $0,1,2,3,7,8$ gives
$$
 F_6=-10F_0+6F_1-3F_2+F_3+3F_7-6F_8.
$$
Here $F_0=1,F_1=10,F_8=256$. There are at most two changed
blue pairs in $U$, so $F_2\le4+24+15+6=49$.
Among the thirty triples of $U$ with one red, at most six have
first exponent zero, by the two counts in positions 8 and 9
of each inventory above, numbering from zero. Therefore
$F_3\ge56+24=80$. As $F_7\ge7\cdot128+2=898$, it follows that
$F_6\ge1141$, or $F_6\ge1519$ when $F_7=1024$. If $t$ six-subsets
have exponent six then $F_6\le64t+32(28-t)$, as required.

## Verification

For the population matrix $M$ with equality rows followed by
upper bounds and right sides $b$, each integer row vector $w$
has nonnegative entries on the upper bounds. Nonnegative
populations of total mass $1024$ require
$$
 wb-1024\min_j (wM)_j\ge0.
$$
The [checker](rim2.py) verifies strict violations using the
[supplied vectors](rim2.json). The eighteen inventory counts are
the first eighteen entries of $b$, so the same vector can test
several inventories. Numerical optimization helped find the
vectors. Verification uses standard-library integer arithmetic.
Run `python -B three2.py`, `python -B peak2.py`
and `python -B rim2.py` in order with Python 3.10 or later.
