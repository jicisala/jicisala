# Elimination of all-blue four-set errors from eleven blue coordinates onward

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume $|A|=5$, $b\equiv2\pmod3$, $b\ge11$ and agreement of exponent parity with the red count on every five-set. We use the integer degree bounds $5,b$ and the [lower-rank recovery](layers.md). Call a set active when the two parities differ.

**Claim.** There is no active all-blue four-set. Thus by [the single-red argument](oneblue.md) and [the integer lifting step](quintets.md#returning-to-integers), the table splits exactly. Combined with [the other residue classes](quintets.md) and the [ten-coordinate case](../mixed/), this leaves only $b=8$ for the quintet criterion with five reds.

## Two small fields

For $Y$ a set of $s$ blues, let $m$ be the number of active four-sets inside $Y$, reduced modulo three. The [interpolation identity](layers.md) says that the activity indicator of $Y$ is $(5-s)m$ modulo three. This residue must be zero or one. The number $q$ of active immediate predecessors satisfies
$$
 q\equiv(6-s)(s-4)m\pmod3
$$
by counting the deletions preserving each four-set. Write $d$ for the number of deletions changing the sign, so $d=q$ on an ordinary input and $d=s-q$ on an active input. Consequently $d\equiv0$ for $s\equiv0\bmod3$, and $d\equiv m$ otherwise. Indeed when $s\equiv1$ we have $q\equiv0$ and the indicator equals $m$, and when $s\equiv2$ the indicator is zero and $q\equiv m$.

Work modulo seven. On the blue face put
$$
 D(Y)=F(X\setminus Y)-4F(Y)=(2^{5-2d}-4)F(Y)
$$
using [reflection](../general/README.md#1-proof-of-the-reflection-lemma). The degree is at most five. Let $U=\{1,2,4\}$. The possible values of $D$ for $d\equiv0,1,2\bmod3$ lie respectively in $\{0\},U,-U$, since $F$ is a power of two. In particular $D$ vanishes at sizes zero through three, six and nine. At size four it is zero on an ordinary input. On an active four-set $h=1$ or $3$, so $D=4F$ equals $1$ or $4$.

## Determining the fifth layer

Since $D$ has degree at most five, its alternating sum on each six-dimensional face starting at zero vanishes. As the six-set value is zero, the sum of its five-set values equals the sum of its four-set values there. Thus on five-sets
$$
 L(Z)=D(Z)-\tfrac12\sum_{Q\subset Z,\ |Q|=4}D(Q)
$$
sums to zero inside every six-set. Here every four-set survives two of the six deletions.

This implies $L=0$. More generally, if the values on $j$-sets sum to zero on every $(j+1)$-set, with at least $2j+1$ coordinates and $0\le j\le5$, all values vanish modulo seven. For $j=0$ this is immediate. Otherwise compare the sums formed by appending either of two distinct coordinates to a common $j$-set. The differences on the $(j-1)$-sets of the remaining coordinates satisfy the previous case. Hence exchanging one point preserves the value. All values are equal, and $j+1$ is invertible. Apply this with $j=5$. This is the step requiring at least eleven blues.

The degree-five monomial coefficient on $Z$ is now minus half the sum of the four-set values in $Z$. Each four-set in $Y$ is counted in $s-4$ five-sets. It follows that
$$
 D(Y)=\frac{6-s}{2}\sum_{Q\subseteq Y,\ |Q|=4}D(Q)\pmod7. \tag{1}
$$

## A nine-point calculation

If any all-blue four-set is active, choose nine blues containing it. Equation (1) already holds on the whole blue face and hence on this restriction. Label each four-set by $0,1,4$ according to its value of $D$. On each subset of size $s$ with $a$ labels one and $c$ labels four, use the following tests.

* $m\equiv a+c\bmod3$ gives $(5-s)m\not\equiv2\bmod3$.
* $(6-s)(a+4c)/2$ modulo seven lies in the required class for $d$, as above.

These tests are inherited by every smaller set of points. Begin with a single nonzero four-set. To grow from $n-1$ to $n$ points, assign labels to the four-sets containing the last point in increasing bit mask order. Test each subset as soon as its last label is assigned.

One can require the new point to have minimum degree, where degree counts incident nonzero labels. Indeed in any nonempty labeling with $E$ nonzero labels, the least degree is at most $4E/n<E$ for $n>4$. Deleting a point of minimum degree leaves a nonempty labeling. Therefore by induction every possible labeling is generated up to a permutation of its points. For each old point $j$, start a counter at its old degree. Decrease the counter whenever a new nonzero label misses $j$. It is exactly the current degree of $j$ minus the current degree of the new point, so a negative value cannot be repaired.

The [standard-library checker](blue4.py) sorts points by the two nonzero label counts and the degrees of their neighbors in each labeled four-set. It tries permutations within some tied classes and merges equal relabelings. The cutoff on trying permutations affects only the number of duplicates kept. No labeling is rejected on the basis of a degree signature match.

| Points | Parents | Passing extensions | Distinct stored labelings |
|---:|---:|---:|---:|
| 5 | 2 | 25 | 8 |
| 6 | 8 | 334 | 51 |
| 7 | 51 | 1544 | 170 |
| 8 | 170 | 43 | 22 |
| 9 | 22 | 0 | 0 |

Run `python -B blue4.py` with Python 3.10 or later. There is no surviving labeling, proving the claim. The nine-point search is performed only after the eleven-point inclusion argument. It does not eliminate the eight-blue case.
