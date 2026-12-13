# A bounded modular obstruction after any number of pair deletions

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $F(S)=2^{h(S)}, G(S)=2^{|S|-h(S)}$ on a cube of size $n=a+b$,
with integral $0\le h(S)\le |S|$ and integer multilinear degree
caps $a,b$. Use the **full** common top support $\mathcal C$ from the
[matching proof](../uniform/matching.md). A row is an $a$-set $I$
for which the product of the coefficients of $x_I$ in $F$ and
$x_{X\setminus I}$ in $G$ is nonzero. Delete all constant columns
and any disjoint pairs of opposite columns. Exchange factors if
needed to make the residual caps $r\le s$.

**Theorem.** If $4\le r\le12$ and the original tables do not split,
then for some
$$
 r\le d\le r+\min(r-3,\lfloor2r/3\rfloor)
$$
there is a nonsplit cube with caps $d,m-d$ **modulo 63** and
$d\le m\le N(d)$, where $N(d)$ is the explicit bound of
[the twin argument, Section 5](twins.md#5-the-dimension-bound).
One can use $d=4$ when $r=4$. The assertion has no restriction on
the number of pairs, on $s$ or on cancellation mass.

Here a modular cube still has an integer exponent between zero and
the input size. Its high coefficients need only vanish modulo 63.
A modular split means $h(S)\equiv |S\cap A|\pmod6$ for one fixed
$d$-set $A$. Counterexamples in this larger class need not lift to
integer counterexamples. The implication supplies a **sufficient**
finite test. The dimension bound is far beyond a practical search.

## Proof

A split modulo 63 on the original cube is already enough. Indeed
its split set is a row of $\mathcal C$ by reduction modulo three.
If the exact split failed, the first differing digit in the
[covering-radius argument](../uniform/cover.md) would have
$j\ge2$ and $L=2\cdot3^{j-1}\ge6$. By the
[strict radius bound](../uniform/strict.md) there must be at least
13 active bits on each side. The span of the first digit's Walsh
support lies in the binary span of differences of common rows.
Thus every constant column gives an inactive singleton. Each
deleted opposite pair gives a period whose projection is a
singleton on each side, so these positions too are inactive.
The smaller side then has at most $r\le12$ active bits, impossible.

Choose the proposed split by the doubled singletons. This is
necessary since a split fixes all singleton values. Set the constant
positions to zero. Their original contributions are standard modulo
63. In every matched pair there is one doubled singleton, and adding
both positions of a pair doubles both factors modulo 63. These facts
and the following extraction use Sections 1–3 of the matching proof
without padding. Retaining $l$ pairs and setting the other pairs
absent gives a modular cube with caps $r+l,s+l$. Indeed identify
the two bits in each removed pair, then extract the product of the
new variables. A single extraction gives twice the restricted value
minus that value, leaving the restricted value itself. This lowers
both degree caps by one.

If the residual cube with all pairs absent fails to split modulo
63, take $l=0$. Otherwise any failure can be witnessed with only
single pair members and unpaired positions present. Choose the
least number $l>0$ of pairs needed. The [first-failure bounds](liftrows.md)
give $l\le r-3$ and $3l\le2r$. Retain just those $l$ pairs. A
modular split on this cube would agree with its singletons and
therefore with the already fixed residual split and pair
orientations. This contradicts the witness. For $r=4$ the
[quartic lifting theorem](../unpaired/lift4.md) excludes $l>0$
altogether.

In either case $d=r+l\le20$. Apply the twin argument to this modular
cube, deleting every position inessential for its first table
modulo 63. The cap $d$ is unchanged. The other cap falls by the
number of deleted positions. The smaller table still cannot split,
since any split there would extend. This proves the theorem.

## Two stronger conclusions under extra hypotheses

1. Suppose the parity of the **original** $h$ is the parity of
   $|S\cap A|$ for some $A$. Modulo three its sign has only Walsh
   level $a$, so $|A|=a$. If the proposed split fails modulo six
   in the exponent, the [six-active-bit theorem](active5.md) gives
   at least six active bits on both sides. Here its period group is
   that of the first digit with $j=1$. By the same common-support
   argument as above, at most $r$ can be active on the smaller side.
   Thus for $r\le5$ the split holds modulo 63, hence exactly.
2. At $r=5$ it also suffices that the **residual** cube split
   modulo 63 and the [fifteen small inputs per pair](lift5.md)
   agree. By the [quintic result](quintic.md#7-when-the-split-holds-modulo-seven),
   a residual split modulo seven is enough for the first hypothesis.
   It follows in particular when at most six residual bits are
   essential for $F$ modulo seven. The extra pair checks are still
   required by this argument.

The ten-variable results in [caps four and six](quartic10.md) and
[caps five and five](balanced.md) use exact degree constraints.
They cannot be substituted for the modular classification in this
reduction.
