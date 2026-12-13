# Removing arbitrarily many complementary pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $|X|=a+b$. Suppose positive integer tables $F,G$ on subsets of $X$
satisfy $FG=2^{|S|}$ pointwise and have multilinear degrees at most
$a,b$ in the membership bits $x_i$. Write $F=2^h$, $t=(-1)^h$,
$k(S)=|S|$, $H=(-1)^kG$, $\chi_I(S)=(-1)^{|S\cap I|}$ and
$z_D(S)=2^{|D\cap S|}$. We use the normalized Walsh transform, so a
coefficient is the average after multiplication by the corresponding
character. Its denominator is a power of two.

For each $a$-set $I$ write $c_I=[x_I]F$ and $d_I=[x_{X\setminus I}]G$,
where $x_D=\prod_{i\in D}x_i$. Define two families

$$
 \mathcal C=\{I:c_Id_I\ne0\},\qquad
 \mathcal D=\{I\in\mathcal C:9\nmid c_I\ \text{or}\ 9\nmid d_I\}.
$$

Make a matrix with one row per set in the chosen family and one column
per coordinate. Delete constant columns, subtracting one from $a$ for each
all-one column and one from $b$ for each all-zero column. Match disjoint pairs of complementary columns,
charging each pair once to each cap. Each row chooses exactly one of the
two columns in every pair. The remaining caps are the number of ones
and zeros in each remaining row. No choice of a maximum matching is
required for the implication below.

**Theorem.** The following statements hold without any bound on
$\sum_I\max(0,-c_Id_I)$, the number of columns, or the binary affine
dimension of the rows.

1. With the family $\mathcal D$, if one remaining cap is at most three,
   there is a fixed $a$-set $A_*$ with $F\equiv z_{A_*}\pmod{63}$
   everywhere. In particular $\mathcal D=\{A_*\}$.
2. With the family $\mathcal C$, the same cap condition implies
   $F=z_{A_*}$ and $G=z_{X\setminus A_*}$ exactly.

## 1. Which rows control the residues?

The Walsh supports of $F,H$ lie at levels at most and at least $a$,
respectively. At level $a$ their coefficients are $(-1/2)^a c_I$
and $(-1/2)^b d_I$. Both functions reduce to $t$ modulo three. Thus
the modular support of $t$ is nonempty and lies in $\mathcal D$.

Take either row family and let $W=I_0+V$ be its binary affine hull.
Addition of subsets means symmetric difference. Write $\mathcal K=V^\perp$
and let the label of $S$ be its coset modulo $\mathcal K$. For $r(S)$ the
number of sign-changing deletions from $S$, we need the following
two facts.

* $t(S)\chi_{I_0}(S)$ is constant on each label.
* $h(S)-r(S)$ modulo three is constant on each label.

For the first, the Walsh support modulo three gives invariance under
$\mathcal K$, and signs are distinguished modulo three. Hence the **exact**
Walsh support of $t$ lies in $W$. For the second, we detail why the
[distance argument](../cancellation/distance.md) still works for
the smaller family. Write $P$ for projection onto levels below $a$.
As $F+H\equiv(2-3k)t\pmod9$, below $a$ we have
$PF\equiv2Pt-3P(kt)\pmod9$. The support of $Pt$ is in $W$.

At a level-$a$ index outside $W$, the coefficient of $t$ vanishes
exactly and that of $kt$ vanishes modulo three, since multiplication
by $k=(|X|-\sum_i\chi_{\{i\}})/2$ changes a level by at most one.
Thus the sum of the two coefficients of $F,H$ is zero modulo nine.
Either one vanishes exactly or both vanish modulo nine by the
definition of $\mathcal D$. Therefore $F+3P(kt)$ modulo nine has
support in $W$, using $PF\equiv2Pt-3P(kt)$ below $a$. Dividing by $t$
gives a function constant on each label. The adjacency operator on
level $a$ shows that the total number of sign-changing neighbors is
$a$ modulo three. Selecting the downward shifts in $kt$ by the
half-difference under each bit flip gives
$2P(kt)\equiv t(2r-a)\pmod3$, as in the linked proof. Since
$F/t\equiv1-3h\pmod9$, the second fact follows.

A constant column has its singleton in $\mathcal K$. Turning it on changes $h$
modulo six by precisely its constant entry. Indeed the parity change
is that entry, all previous deletion tests stay unchanged and the new
one contributes that entry to $r$. A whole matched pair also belongs
to $\mathcal K$. Adding both bits reverses $t$, leaves earlier deletion tests
unchanged and adds exactly one to $r$ because the two new deletions
have opposite signs. Thus it adds one to $h$ modulo six. Since two has
order six modulo 63, adding a whole pair doubles both tables modulo 63.

## 2. The reduced cube

Work modulo 63. Constant columns may first be set to zero. The two
tables on the original cube are congruent to the restricted tables
times the indicated standard factors. Extracting their leading
monomials gives the reduced caps. For the rest of the proof write $m$
for the number of matched pairs and $Y$ for the unpaired coordinates.
Exchange factors if necessary and pad the smaller remaining cap to
three by multiplying $F$ by $1+x_i$ on each fresh bit. These bits
belong to $Y$ and are removed at the end. The caps are now $m+3,m+s$
with $|Y|=3+s$. Under exchange the row indices are complemented, so
the same pairs and the same label properties apply.

For any collection of pairs, identify the two inputs within each pair
of the collection, using a new variable per pair. This substitution
and multilinearization do not increase degree. Extracting the product
of the new variables gives exactly the tables with these pairs absent,
by the whole-pair doubling law. In particular setting all pairs absent
gives caps $3,s$ modulo 63 on $Y$. The [modular cubic theorem](core.md)
gives a partition $Y=A\sqcup B$, $|A|=3$, $|B|=s$, with tables
$z_A,z_B$ modulo 63 there.

Each matched pair has one doubled singleton of $F$ and one undoubled
singleton, since exchanging these two bits reverses $t$. Define $F_0$
to be $z_A$ times the factors from the doubled members of the pairs.
Define $G_0$ using $B$ and the other members.

## 3. The first collection where a split could fail

Induct on the number $l$ of pairs with a single member present. Whole
pairs can always be removed by the doubling law. Fix a collection of
$l\ge1$ pairs and assume the standard residues whenever fewer pairs
are single. Write $u$ for the number of chosen doubled members and
$y\subseteq Y$ for the residual input. The ratio of $t$ to the
standard sign is independent of the orientations, since each swap
reverses both signs. Write this ratio as $\sigma(y)=(-1)^{d(y)}$.

On these inputs there are powers of two $J(y),K(y)$ modulo 63 with
$JK=z_Az_B$ such that

$$
 (F,G)=
 \begin{cases}
 (J2^u,K2^{l-u}) & d=0,\\
 (J2^{l-u},K2^u) & d=1.
 \end{cases}                                                     \tag{1}
$$

Indeed the $l$ deletion tests removing the chosen pair members have
standard predecessor signs by induction. They count $u$ when $d=0$
and $l-u$ otherwise. Every residual deletion test stays unchanged
under swaps. Since swaps preserve the label, $h-r$ is fixed modulo
three, and parity gives (1) modulo six in the exponents.

Identify and extract the other $m-l$ whole pairs in $F-F_0$ and
$G-G_0$. The resulting functions have degrees at most $3+l,s+l$.
They vanish if any of the $l$ designated pairs is absent or whole.
Extract the product of both bits in each of these $l$ pairs. This
alternating sum is $(-3)^l(J-z_A)$ for the first table and
$(-3)^l(K-z_B)$ for the second, by summing (1) over all orientations.
Reducing modulo seven gives

$$
 \deg(J-z_A)\le3-l,\qquad \deg(K-z_B)\le s-l.                     \tag{2}
$$

A negative cap means the zero function.

## 4. Determining the common factor on the orientation choices

First work modulo seven, so $J$ takes values in $\{1,2,4\}$.

For $l=1$, use both orientations in (1). One of the two exponents
is $q$ and the other is $q+1$ modulo six, where $2^q=J$ modulo 63.
For $|y|\le2$ the exponents lie in $[0,|y|+1]$. They cannot wrap
around the period, so $0\le q\le |y|$. In either case of (1) the
smaller exponent has the parity of $|A\cap y|$, by the definition
of $d$. Thus $J=z_A$ for inputs of size at most one. By (2) the only
possible nonzero terms in $J-z_A$ are $-3$ on an $AA$ pair and $+3$
on a $BB$ pair. A $BB$ term of $+3$ would give $J=2+3=5$ on the
triple obtained by adjoining any member of $A$. This is impossible.
Hence $J$ is independent of $B$.

For $l\ge2$ the correction in (2) is at most affine. Any nonzero
slope in a $B$ variable gives the same nonzero difference between
two elements of $\{1,2,4\}$ for all choices of the other inputs.
The six ordered nonzero differences are distinct modulo seven.
This forces $J$ to be constant in $A$ on either slice, contradicting
the surviving cubic coefficient of $z_A$. Again $J$ is independent
of $B$.

In both cases $K-z_B=z_B(z_A/J-1)$. Its coefficient at the full
$B$ monomial is $z_A/J-1$, which vanishes by (2). This works also
for empty $B$. Thus $J=z_A$ and $K=z_B$ modulo seven.

## 5. A pair cannot reverse its assignment

Fix the doubled member of one of the $l$ pairs to be present and
its partner absent. In the difference from the standard
table extract just the doubled bit of this pair and both bits of
every other pair. At the chosen pair the value on absence is zero
for the difference. The coefficient extracted from $F-F_0$ is
$-(-3)^{l-1}z_A d$ modulo seven by (1). Hence

$$
 \deg_{\mathbb F_7}(z_A d)\le4-l,                                         \tag{3}
$$

where degrees are in the residual variables. For $l=1$ the
same degree bound holds modulo 63. Indeed $q$ has the parity of
$|A\cap y|$ for **every** $y$ by (1) and the definition of $\sigma$.
Since $J=z_A$ modulo seven, $q$ also agrees modulo three, giving
the equality of powers modulo 63.

On the original cube $t$ modulo three uses only row frequencies from
the chosen family. Each frequency selects one member per pair and
the prescribed fixed columns. Consequently on every fixed paired
input $\sigma\chi_A$ on $Y$ is supported at level three modulo three,
also after any padding. Thus the Walsh indices of $\sigma$ modulo
three are balanced, using equally many elements in $A$ and $B$.
This gives two facts.

* $\sigma$ and $d$ are invariant under simultaneous complement in
  $A,B$, since the signs are distinct modulo three.
* The average of $\sigma$ over $B$ modulo three is independent of
  the $A$ input. Only the empty balanced index avoids $B$.

By complementing all inputs, (3) also holds for
$z'_A=\prod_{i\in A}(2-x_i)$ in place of $z_A$. For a partial
Walsh coefficient $d_J$ on $B$, both $z_A d_J$ and $z'_A d_J$
have $A$-degree at most $4-l-|J|$ over $\mathbb F_7$.
Expand $d_J$ in tensor products of the two one-bit functions
$1/(1+x_i)$ and $1/(2-x_i)$. They form a basis since the determinant
is $3/4$. A term with $v$ second choices, after multiplication by
$z_A$ or $z'_A$, has respective leading degrees $v$ and $3-v$ with
nonzero leading factors. The leading sets for each multiplier are
distinct, so by considering the largest degrees first every surviving
term satisfies

$$
 2\le\max(v,3-v)\le4-l-|J|.
$$

Thus for $l\ge2$ the reversal indicator is independent of $B$.
The average property makes $\sigma$ constant, and $d=1$ would
contradict (3) since $z_A$ has degree three.

For $l=1$, the $B$-degree of $d$ is at most one modulo seven. Each
row is constant or a single bit or its complement. Indeed a nonzero
affine slope fixes both endpoint values in $\{0,1\}$ independently
of the remaining bits. We need one constant row.

By (3) modulo 63 the full $A$ coefficient of $z_A d$ is independent
of the $B$ input $T$. It is given by

$$
 \sum_{U\subseteq A}(-1)^{3-|U|}2^{|U|}d(U,T).
$$

Its change between any two inputs has absolute value at most
$\sum_{U\subseteq A}2^{|U|}=27<63$, so it is constant over the
integers. Reducing modulo two shows that $d(\varnothing,T)$ is
constant. It is zero at $T=\varnothing$ by the choice of doubled
member. The average of $\sigma$ over $B$ is therefore one modulo
three for every row. For the three row types of $\sigma$ the
averages are $1,-1,0$, all distinct modulo three. Every row is
therefore identically one.

This proves $d=0$ in all cases. The signs now agree and $J=z_A$
modulo seven, hence $F=F_0$ modulo 63 by combining parity and the order
of two modulo seven. The product gives $G=G_0$ modulo 63. This
completes the induction, including inputs with whole pairs.
Undoing padding, any exchange and constant-column removal proves
the modular conclusion. All complementary top coefficients outside
the split vanish modulo nine, so $\mathcal D$ is a singleton.

## 6. From residues to integers

For $\mathcal C$ the modular split gives $t=\chi_{A_*}$ with
$A_*\in\mathcal C$ by reduction modulo three. Suppose the split
fails over the integers. By the [covering-radius theorem](cover.md),
for $V$ the binary direction space of the affine hull of $\mathcal C$,
both projections of $V^\perp$ to the two parts of the split have
covering radius at least $L=2\cdot3^{j-1}$, where
$j=\min_S v_3(F(S)-z_{A_*}(S))\ge2$.

Each constant column contributes its singleton to $V^\perp$.
Each matched pair belongs to $V^\perp$ and projects to a singleton
on each side because $A_*$ is a row. The full flip is in $V^\perp$
since all rows have the same size. Thus in the smaller residual part
we can clear all deleted positions and complement the remaining
positions together. Its radius is at most $\lfloor3/2\rfloor=1$.
This contradiction proves exact recovery.

## 7. Scope of the test

The smaller family $\mathcal D$ can give a useful dichotomy even
when the larger family has few matches. If the test succeeds on
$\mathcal D$ but the split fails, then $j\ge2$, $L\ge6$ and the
[first discrepancy](../cancellation/first-error.md) has size at
least six. The first-digit argument there gives at least 64 common
indices and $M\ge3402$. Indeed among 63 selected products away from
$A_*$, either at least 42 negative ones each cost at least 81 or at
least 22 positive ones each cost at least 162. The
[strict radius bound](strict.md) also requires at least 13 remaining
coordinates on each side when matching in $\mathcal C$. Every
constant or matched position is inactive in that bound because the
first-digit directions lie in $V$.

An arbitrary equal-row-weight matrix need not pass the test. For
example take all four-subsets of nine coordinates as rows. There
are no constant or opposite columns and the remaining caps are four
and five. This example illustrates a limitation of the matrix test.
It makes no assertion that those rows are realizable by a pair of
positive tables.
