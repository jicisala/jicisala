# Excluding exactly ten exceptional quintets

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Take five red vertices and $b\ge5$ blue vertices under the hypotheses
of the [distance proof](distance.md), retaining its notation.
**Any positive number of exceptional quintets is at least eleven.**
By the [nine-term result](ninth.md) we need only exclude $d=10$.
For the finite calculations run `python -B tenth.py` with Python 3.10
or later. The [checker](tenth.py) uses only the standard library.

## A nonzero pair sum

Use the [same incidence test](ninth.md#a-nonzero-pair-sum).
The unused vertex argument there forces at least eleven exceptional
quintets if $m=0$ in the field and some vertex is unused, so the
bounds on unused vertices still apply. Write $\mu=m\bmod3$ in
$\{0,1,2\}$. There are at least $5+3c+\mu-L_\mu$ used blues, where
$(L_0,L_1,L_2)=(0,1,5)$. The number $p$ of positive columns must
be two, five or eight by the zero total sum.

In addition to testing each triple as its last vertex enters,
do the same for each quartet $Q$. When $\mu=0$, require
$s(Q)+\sum_{T\subset Q}s(T)=0$. Otherwise, substituting the
triple identity into the quartet identity gives
$$
 e(Q)=m\,s(Q)+\sum_{T\subset Q}s(T)-mc\sum_{P\subset Q}s(P).
$$
Here $P,T$ range over pairs and triples, respectively. Exclude
$e(Q)=-\chi_A(Q)$. The red prefix counts before adding blue
vertices are as follows.

| $c$ | $\mu$ | $p=2$ | $p=5$ | $p=8$ |
|---:|---:|---:|---:|---:|
| 1 | 0 | 62 | 95 | 35 |
| 1 | 1 | 0 | 38 | 2 |
| 1 | 2 | 0 | 11 | 2 |
| 2 | 0 | 73 | 94 | 46 |
| 2 | 1 | 12 | 16 | 0 |
| 2 | 2 | 281 | 358 | 221 |

No completed table with distinct columns and a nonzero pair sum
passes these tests.

## Vanishing pair sums

Take the larger sign class first, choosing either in a tie.
It has size five or eight. A nonconstant vertex incidence row
splits the columns into groups of at least four by the support
bound with $j=1$ on each group. Orient such a row to the side of
size four, or in a five-five split to a side with four columns from
the first sign class. This is possible since each side has zero
signed sum. Complementing rows preserves zero signed intersection
sums by subtraction.

Enumerate the distinct oriented rows in increasing mask order.
Require zero signed sums individually and on pairwise intersections.
Apply the [initial segment rule](distance.md#a-small-incidence-enumeration)
within columns of the same sign and row prefix, using the
lexicographically least row sequence under permutations of columns
within each class. Retain families in which the ten columns are
distinct, continuing to search for larger families too. Repetition,
complementation and constant rows cannot distinguish two identical
columns.

For each oriented row choose multiplicities from zero to five
for it and its complement, with positive total. Allow the common
core to fill the remaining column sizes when all deficits are equal.
For each of the resulting groups of identical vertices choose how
many are red, using at most five reds. Require the prescribed column
signs up to global reversal. The counts are

| First class size | Row families | Multiplicity assignments | Colorings |
|---:|---:|---:|---:|
| 5 | 4 | 12 | 64 |
| 8 | 0 | 0 | 0 |

All multiplicity assignments use at most ten vertices. For $b=5$
the [ten-coordinate theorem](../mixed/) applies. For $b>5$ there
is an unused vertex. When $\mu=0$ the [unused vertex argument](distance.md#unused-vertices)
then gives $s(T)=0$ on triples. Together with zero pair sums the
support bound with $j=3$ would require at least sixteen quintets.

For $m=\pm1$ in the field use the [pair error search](endpoint.md#pair-errors-on-a-bounded-set)
on all five reds and all used blues, including arbitrary extra
blues to reach six if necessary. The search tries both pair values,
testing every triple and quartet as soon as its pairs are known.
There are four surviving records. Every one has $m=1$ in the field,
five used blues and zero pair errors on the chosen vertices.
The checker verifies that each support is of one of the following
types by trying all matchings of reds to used blues.

In both types each exceptional quintet selects one point from each
of five red-blue pairs.

1. Select exactly one or four reds.
2. Select either point of a distinguished pair. On the four other
   pairs select either all blues or exactly three reds.

## Two unused blues

If $b>6$ choose any two unused blues. Their pairs with the ten
used vertices have zero error by the arbitrary choice of extra
blue in the search. The pair of unused blues itself has zero
error by applying the triple equation with any red, since an error
of one would force a value of one on a triple of negative reference
sign.

Let $E_j$ sum $e$ over all $j$-subsets of the input under
consideration. With zero errors through pairs, interpolation of
degree at most five gives
$$
 e=E_5-E_4+E_3\quad\text{at size six},\qquad
 e=E_5-2E_4+3E_3\quad\text{at size seven}.
$$
These follow by counting occurrences of the lower values in the
multilinear coefficients. On both inputs below $E_5=0$.

In type 1 use all five reds and the two unused blues.
Here $e(T)=s(T)=-1$ on every all-red triple, since it lies
in two exceptional quintets of positive sign. Other triples
give zero. On a red quartet $e(Q)=1-4=0$ in the field. On
three reds and an unused blue it is $-1$, and otherwise zero.
Thus $E_3=-10$ and $E_4=-20$, giving $e=1$ in the field, impossible
for the negative reference sign.

In type 2 use the distinguished red, three other reds and both
unused blues. Each red triple containing the distinguished red
lies in two exceptional quintets of positive sign and has error
$-1$. The other red triple has two extensions of opposite signs.
Thus $E_3=-3$. The red quartet gives $1-3$, congruent to one.
Each of the three triples of error $-1$ gives a quartet of error
$-1$ with either unused blue. All other quartets have zero error.
Thus $E_4=1-6$ in the field, giving $e=2$ on a positive input.

## One unused blue

It remains to take $b=6$. Use the [eleven-bit test](endpoint.md#eleven-bit-cube)
modulo seven. Interpolate the parity sign from the determined
errors through size five. Average $F$ over permutations of all five
pairs in type 1, or the four undistinguished pairs in type 2,
preserving colors. The group orders 120 and 24 are invertible
modulo seven. Impose degree at most five, complementary reflection
and the known values through singletons and on negative pairs.

| Type | Unknowns | Equations | Rank | Augmented rank |
|---:|---:|---:|---:|---:|
| 1 | 112 | 119 | 111 | 111 |
| 2 | 280 | 293 | 276 | 277 |

Type 2 is inconsistent. In type 1, for each of the seven possible
residues of the one free variable, some pivot lies outside the
allowed averages. As in the eleven-bit test these averages allow
every choice of exponent with the prescribed parity, size bound
and complementary residue within the complementary size bound.
This excludes the last case.
