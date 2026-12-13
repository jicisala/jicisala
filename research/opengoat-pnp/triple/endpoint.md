# Ruling out eight exceptional quintets

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Continue the [distance proof](distance.md) with $d=8$. All sums
$s(J)$ through at most two vertices vanish modulo three. We keep
the five red and $b\ge5$ blue vertices. The [checker](endpoint.py)
uses only the Python standard library.

## A cube of eight quintets

Every vertex belonging to some but not all exceptional quintets
splits them into two groups of at least four, by the support bound
applied with $j=1$ after splitting. Each group has signed sum
zero modulo three and hence two positive and two negative members.
Such a vertex exists by distinctness. Label the four positive
quintets by $1,2,3,4$ and the four negative ones separately by
the same labels.

Each splitting vertex selects a pair of positive labels and a
pair of negative labels. For any two such vertices the sizes of
the intersections on the two sides agree, since they are between
zero and two and congruent modulo three. Equal positive pairs thus
have equal negative partners. Distinct pairs correspond to distinct
pairs, with complementarity preserved in both directions.

This partial correspondence extends to a bijection of all six pairs
preserving complementarity. Complete the images of known complementary
pairs and then match the remaining complementary pairs arbitrarily.
There are $3!\,2^3=48$ such bijections. Permuting the four labels
gives 24 of them, and following each permutation by complementation
gives the other 24. These families are disjoint since complementation
takes the three pairs through a common point to three pairs without
a common point. A permutation alone would make corresponding positive
and negative quintets identical. Relabel the negatives so each
splitting vertex selects the complement of its positive pair.

Group the splitting vertices by their positive pairs, making three
block pairs indexed by
$$
 (12,34),\qquad (13,24),\qquad (14,23).
$$
The four positive labels select the patterns $000,011,101,110$
when the first block in a pair is coded zero. The four negatives
select their bitwise complements. Thus the quintets consist of a
common core and all eight choices of one block per pair. The two
blocks in each pair have equal size since the quintets have equal
size, and positive size by distinctness. Their red counts have
opposite parity since a single switch changes the sign.

## Pair errors on a bounded set

The case $b=5$ follows from the [ten-coordinate result](../mixed/).
If $m=b-5$ is zero modulo three and $b>5$, there is an unused
vertex since the cube uses at most ten vertices. As in the
[unused vertex argument](distance.md#unused-vertices), this would
give $s(T)=0$ for every triple. The support bound with $j=3$
would require at least sixteen quintets.

For the rest take $m=\pm1$ in the field. Up to order the three
block sizes are $111,112,113,122$. Choose the two red counts in
each block pair between zero and its size with opposite parities.
Sort them within each pair and sort equal-sized pairs. Choose the
red count of the core and require at most five used reds. This gives
eleven patterns in total. Keep all five reds and all used blues,
adding arbitrary remaining blues to reach six blues if necessary.
When more than six blues are used retain all of them.

On this set label each pair by $e(P)=0$ or $\chi_A(P)$. For a
triple or quartet $Z$ let $E_2(Z)$ be the sum of its pair labels.
The equations of the distance proof give
$$
\begin{aligned}
 e(T)&=m\,s(T)+E_2(T),\\
 e(Q)&=m\,s(Q)+\sum_{T\subset Q}s(T)-m E_2(Q).
\end{aligned}
$$
Indeed every pair of $Q$ appears twice in the triple sum. Both
constant terms use only the eight known quintets. In order of
increasing larger endpoint and then smaller endpoint try both
values at each pair. Whenever the last pair of a triple or quartet
is assigned, exclude the one residue yielding $-\chi_A$ there.

The only surviving patterns both have $m=1$ in the field and
all pair labels zero. Since the extra blue vertices could have
been chosen arbitrarily, the pair labels needed on any such
restriction are determined.

* In pattern $111$ the blocks are three red-blue pairs, with
  both remaining reds in the common core.
* In pattern $113$ two block pairs consist of red and blue
  singletons. The last choice is between a red triple and a blue
  triple, with empty core.

In $113$ there are five used blues. If $b>6$, choose a six-set
consisting of the two blue singletons, two vertices of the red
triple and two unused blues. To apply the label conclusion to all
its pairs, first note that each choice of one unused blue together
with the five used blues gives zero errors on those pairs. For
the pair of unused blues itself use the triple equation with any
red. A nonzero pair error would give $e(T)=1$ on that triple of
negative reference sign, impossible.

On the six-set the only nonzero triple errors are $-1$ on the
two triples made from both blue singletons and one red. The only
nonzero quartet errors are $-1$ on the four quartets obtained
by adding one unused blue to such a triple. In particular the
quartet with both reds has $s(Q)=-1$ and its two triple sums
contribute $-2$, giving zero. All quintet errors are zero.
The degree-five bound therefore gives $e=0-(-4)+(-2)=2$ on this
six-set, impossible for a positive reference sign. Pattern $113$
now requires $b=6$.

## A linear test modulo seven

For $111$ keep the three red-blue pairs, the remaining two reds
and one unused blue, fixing all other bits to zero. For $113$ keep
all eleven bits. In either case this face contains all eight
exceptional quintets. Recover $e$ through size five from the known
values and formulas above, then interpolate to degree at most five.
Concretely subtract the sum of all proper submask coefficients
from each value through size five to get the monomial coefficients.
Use only those coefficients at larger sizes. This gives the
parity sign $t(S)=(-1)^{h(S)}$ on the face.

Write $F^c(S)=F(X\setminus S)$ with the complement in the full
cube, and let $d_S$ count single deletions changing $t$. By
[reflection](../general/README.md#1-proof-of-the-reflection-lemma)
$$
 h(X\setminus S)\equiv h(S)+5-2d_S\pmod 6,\qquad
 F^c(S)=2^{5-2d_S}F(S)\pmod7.
$$
The degree of $F$ is at most five and that of $F+F^c$ at most
four, since complementation reverses the highest possible degree
terms. Both bounds survive restriction.

Permute the red-blue singleton pairs simultaneously, preserving
colors. Independently permute the remaining two reds in $111$,
or each monochrome triple in $113$. All signs and deletion counts
are invariant. The groups have orders 12 and 72, invertible modulo
seven. Average $F$ over the group and use one unknown for each
orbit. Averaging preserves the linear conditions above.

For each required degree bound $q$ on a function $H$,
take one representative $Y$ of each orbit of subsets with
$|Y|>q$ and impose
$$
 \sum_{S\subseteq Y}(-1)^{|S|} H(S)=0.
$$

### Nine-bit face

Use both degree conditions with $H=F$ and
$H=(1+2^{5-2d_S})F$. The input containing all five reds and
the unused blue is fixed by every permutation. Its $F$ value is
nonzero modulo seven, so we may scale the homogeneous equations
to set it to one. The 95 equations on 120 unknowns have rank 87
and augmented rank 88. This excludes $111$ in all dimensions.

### Eleven-bit cube

Use the degree condition on $F$ and the displayed reflection
equation once per complementary orbit pair. Complementation acts
within this full cube. Also fix $F$ on the empty set and singletons,
and set $F=2$ at each pair of negative sign. The 333 equations
on 320 unknowns have rank 309.

For a representative $S$ of orbit length $L$, list the residues
$2^h\bmod7$ with $0\le h\le |S|$, $(-1)^h=t(S)$, and
$$
 (h+5-2d_S)\bmod 6\ \le\ 11-|S|.
$$
Here the residue is taken in $\{0,\ldots,5\}$. These tests are
necessary by reflection and the bound on the complementary
exponent. For the orbit average take all sums of $L$ independently
chosen listed residues divided by $L$ modulo seven. This permits
all actual averages.

Eliminate columns in decreasing order of the number of allowed
averages. Within ties use lexicographic orbit order, first the
sorted pair states (red bit plus twice the blue bit), then the
red triple count, blue triple count and unused blue bit. The
eleven free variables have domain sizes
$7,4,3,3,3,3,2,2,2,2,2$, giving 72,576 combinations. Test each
pivot against its own domain as soon as its free variables are
assigned. None of these combinations survives. This excludes
the final pattern and proves the stated bound.
