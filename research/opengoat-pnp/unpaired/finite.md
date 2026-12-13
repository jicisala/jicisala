# A finite reduction for the quartic problem modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ have $n=4+b$ elements with $b\ge 0$. On its subsets let
$0\le h(S)\le |S|$ be integral, $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$. Assume the multilinear degrees of $F,G$ are at
most $4,b$ respectively modulo 63. A coordinate is **essential**
modulo a given modulus if flipping it changes the residue of $F$ at
some input.

**Theorem.** The number of essential coordinates modulo 63 is at most
$N+100$, where the following finite Ramsey numbers give an explicit
choice of $N$. Write $R_j(u)$ for the least size guaranteeing a
monochromatic $u$-set in every six-coloring of the $j$-subsets. Put

$$
 m=R_1(R_2(R_3(R_4(28)))),\qquad
 N=8(m-1) .
$$

In fact at most $N$ coordinates are essential modulo seven, and at
most 100 more are essential modulo 63. Consequently, if the quartic
classification modulo 63 fails, it fails already for
$4\le n\le N+100$. This is a finiteness result. The bound is far too
large for direct enumeration.

## 1. Essential coordinates modulo seven

A nonzero multilinear polynomial of degree at most $d$ on a Boolean
cube is nonzero on a fraction at least $2^{-d}$ of the cube, over
any nontrivial coefficient ring. Indeed, take a monomial of largest
degree with nonzero coefficient. After fixing all other variables
arbitrarily, that coefficient still survives. Thus at least one
assignment on its variables gives a nonzero value.

For each essential coordinate modulo seven, its first difference has
degree at most three and is nonzero. Hence flipping that coordinate at
a uniformly random input changes $F$ modulo seven with probability at
least $1/8$. If more than $N$ coordinates are essential modulo seven,
some input $U$ has at least $m$ such flips, by averaging.

Choose $m$ of these coordinates. On them form the table
$$
 Q(J)=F(U\mathbin{\triangle}J).
$$
It has degree at most four modulo 63, since replacing a bit by its
complement and fixing other bits cannot increase multilinear degree.
Every singleton gives a residue modulo seven different from
$Q(\varnothing)$. Color each $j$-subset by its value modulo 63, one
of the six powers $1,2,4,8,16,32$. Apply the finite Ramsey theorem
successively for $j=1,2,3,4$ to retain 28 indices on which each of
these four colorings is constant.

On these 28 indices the coefficient at a set of size $j\le4$
depends only on $j$, by inclusion–exclusion. Thus
$$
 Q(J)\equiv \sum_{j=0}^4 c_j\binom{|J|}{j}\pmod{63}.
$$
The values for $|J|=28$ and $1$ coincide modulo nine, since
$9\mid\binom{27}{j}$ for $1\le j\le4$ and Pascal's identity applies.
The six powers have distinct residues modulo nine, so these two
values coincide modulo seven as well. But modulo seven the values for
$28$ and $0$ coincide since $7\mid\binom{28}{j}$ for $1\le j\le4$.
This contradicts the singleton condition.

## 2. Coordinates inessential modulo seven

Let $P$ be the set of all coordinates inessential modulo seven.
On subsets of $P$, the value of $F$ is one modulo seven. Thus
$h(S)\equiv0\pmod3$ there, and $F(S)$ is either one or eight modulo
63. Write $F\equiv1+7D$ there with $D$ taking values in $\{0,1\}$.
The degree of $D$ modulo nine is at most four by inclusion–exclusion.
Also $D$ vanishes through size two because $0\le h(S)\le|S|$.
The parity of $h(S)$ is precisely $D(S)$ on this cube.

We need the reflection identity
$$
 h(\bar S)\equiv h(S)+4-2r(S)\pmod3,
$$
where $r(S)$ counts deletions from $S$ changing exponent parity.
Here is a derivation. Write $t=(-1)^h$, $w=|S|$,
$H=(-1)^wG$ and $\chi_I(S)=(-1)^{|I\cap S|}$. Over both
$\mathbb Z/9\mathbb Z$ and $\mathbb F_3$ the characters are a basis,
since $2^n$ is invertible. By $x_i=(1-\chi_{\{i\}})/2$, $F$ uses
only levels at most four and $H$ only levels at least four. Both
reduce to $t$ modulo three, so $t$ modulo three is pure level four.
In particular $t(\bar S)=t(S)$ even over the integers. The sum over
all neighbors acts on that level by $n-8$, so the number $d(S)$ of
all sign-changing flips is four modulo three.

Let $\Pi$ project onto levels one and three. Then $\Pi t=0$ exactly
and $F(S)-F(\bar S)=2\Pi(F+H)(S)$ modulo nine. Substitute
$F\equiv t(1-3h)$ and $H\equiv t(1-3(w-h))$ and divide by $-3$.
This gives
$$
 t(S)(h(S)-h(\bar S))\equiv 2\Pi(wt)(S)
 \equiv -\sum_i\chi_{\{i\}}(S)
      \frac{t(S)-t(S\mathbin{\triangle}\{i\})}{2}
 = t(S)(2r(S)-d(S))\pmod3.
$$
The second congruence uses $2w=n-\sum_i\chi_{\{i\}}$ and the fact
that multiplying a level-four character by $\chi_{\{i\}}$ lowers
the level just when its index contains $i$. This proves reflection.

For $S\subseteq P$, the complements $\bar S$ and $X$ have equal
values of $F$ modulo seven. Thus $h(\bar S)\equiv h(X)\equiv4$
modulo three, the last congruence by reflection at the empty set.
As $h(S)\equiv0\pmod3$, we have $r(S)\equiv0\pmod3$.

Call a triple in $P$ marked if $D=1$ on it. On a four-set containing
$j$ marked triples, the count $r$ is $j$ if $D=0$ and $4-j$ if
$D=1$. Thus $j=2$ is impossible, and for $j=0,1,3,4$ the values of
$D$ are $0,1,0,1$, respectively.

On any five-set in $P$ let $n_j$ count its four-subsets containing
$j$ marked triples. Each marked triple occurs twice. The degree cap
on $D$ therefore yields
$$
 D\equiv n_1+n_4-\frac{n_1+3n_3+4n_4}{2}
   =\frac{n_1-3n_3-2n_4}{2}\pmod9 .
$$
The right side is an integer between $-7$ and $2$, so it equals zero
or one. In particular $n_1\ge3n_3+2n_4$ and $n_3+n_4\le1$.
If $n_3=n_4=0$, there is at most one marked triple. If $n_3=1$,
then $n_1=3$ by parity, so the three marked triples are within a
common four-set. If $n_4=1$, the four marked triples there already
force each of the four other four-sets to contain one, so there
are exactly four marked triples, again in a common four-set.

In particular two marked triples cannot intersect in just one point.
Nor can they be disjoint. On their six-point union any further
triple would meet one of them in exactly one point. Every four-set
therefore contains at most one marked triple. All quartic coefficients
of $D$ on that union are then zero, so the degree cap gives
$D\equiv2\pmod9$ on the union, impossible. Finally, if two distinct
marked triples meet in two points, their four-point union contains
all marked triples. Any third meeting both in two points and using
an outside point would give a five-set violating the result above.

Choose $E\subseteq P$ of size at most four containing all marked
triples, allowing $E=\varnothing$ if there are none. Every quartic
coefficient of $D$ outside $E$ also vanishes, since a four-set not
contained in $E$ has at most one marked triple. By the degree bound,
$F$ restricted to the cube on $P$ therefore depends only on $E$
modulo 63.

## 3. At most 96 additional coordinates

Set $Z=P\setminus E$. Fix any assignment to $X\setminus Z$ and
write $f$ for the resulting table on $Z$. Modulo nine, $\deg f\le3$.
Indeed, coefficients of degree four entirely within $Z$ are
unchanged by fixing the remaining coordinates, since the full degree
is at most four. They vanish by the previous section.

All values of $f$ have the same residue modulo seven. Thus their
exponents agree modulo three, and modulo nine they are all
$\pm f(\varnothing)$ because $2^3\equiv-1\pmod9$. Define the
Boolean table $B$ by
$$
 B\equiv\frac{1-f/f(\varnothing)}{2}\pmod9 .
$$
The denominators are units. Every fourth mixed difference on a
four-face of $B$ vanishes modulo nine. As an integer it lies between
$-8$ and $8$, hence is zero. All higher mixed differences vanish
also, so the real degree of $B$ is at most three.

For completeness a Boolean function of real degree at most three
depends on at most twelve variables. For any essential variable of $B$, its first difference has
degree at most two and hence the flip changes $B$ with probability at
least $1/4$ by the monomial argument in Section 1. On the other hand the sum of these probabilities is at
most three. To see this, expand $s=1-2B$ in real Walsh characters.
Orthogonality gives the sum as $\sum_I |I|\widehat s(I)^2$, at most
$3\sum_I\widehat s(I)^2=3$. This proves the claim.

The residues modulo nine distinguish all six powers modulo 63.
Thus for each assignment to $X\setminus Z$ at most twelve variables
of $Z$ are essential modulo 63 on that slice. If a variable in $Z$
is essential globally, its first difference modulo nine has degree at
most three and is nonzero on at least $1/8$ of all inputs by the
same monomial argument. Therefore it is essential on at least $1/8$
of the slices. Averaging the bound of twelve over all slices gives at
most 96 globally essential variables in $Z$. Adding $E$ gives the
claimed 100.

## 4. Reduction to a finite cube

Delete all coordinates inessential modulo 63, writing $T$ for the
deleted set. On the remaining coordinates let $F',G'$ be the tables
with all deleted bits zero. Then modulo 63
$$
 F=F',\qquad G=G'\prod_{i\in T}(1+x_i).
$$
This follows from the product identity and the invertibility of the
values of $F$. Extracting the product of the deleted variables gives
$\deg G'\le b-|T|$. In particular $|T|\le b$ since $G'(\varnothing)=1$.
The restricted exponent still satisfies the original size bounds.
A split of the restricted table into four prescribed bits for $F'$
and the rest for $G'$ lifts by sending every deleted bit to $G$.

Thus a finite test suffices for the unrestricted quartic statement
modulo 63. The reduction applies also to the residual cube obtained
by first setting complementary pairs absent in a matching argument,
whenever the reduced caps there are four and $b$. It requires no
bound on the number of pairs previously removed. The [separate step of restoring such pairs](lift4.md) uses their orientation constraints.

## 5. A small number of essential coordinates forces a split

**Corollary.** If at most six coordinates are essential modulo seven,
the quartic table has a fixed split modulo 63. The total number
of coordinates is arbitrary.

First suppose $F\equiv z_A\pmod7$ for a four-set $A$, where
$z_A(S)=2^{|S\cap A|}$. Then $h(S)\equiv |S\cap A|\pmod3$. The
exponents agree exactly through size two. The only possible triple
errors are an exponent zero on three members of $A$ or an exponent
three on three members of $P=X\setminus A$. Here $P$ is exactly the
set of coordinates inessential modulo seven.

Consider $R=F-F^c$ and $R_0=z_A-z_A^c$ with the superscript denoting
complementation of the input. By [reflection](nine.md) the two tables
agree modulo 63 through size two and on correct triples. On the two
kinds of incorrect triples $R-R_0$ is respectively $-21$ and $21$
modulo 63. Indeed all three deletion exponents are even in either
case and the complement exponents follow from (1) of that proof.
The difference is cubic modulo 63 and changes sign on complementing
all variables. Comparing quadratic coefficients, the sum of cubic
coefficients through each pair is zero modulo 63. Thus a pair must
belong to a multiple of three incorrect triples, as only one of the
two kinds can contain it. For a pair in $A$ there are at most two
such triples. For a pair in $P$ there are also at most two, since
all marked triples lie on at most four coordinates by Section 2.
There are no errors. Apply [quartic rigidity through triples](triples.md).

Now let $q$ be the number of essential coordinates modulo seven.
Set all other bits to zero. As in Section 4, now working only modulo
seven, the restricted tables have caps $4,q-4$, so $q\ge4$. For
$q=4$ the restricted $G$ is one modulo seven, giving the hypothesis
of the preceding argument. For $q=5$ the restricted $G$ is affine
modulo seven and takes values in $\{1,2,4\}$. A nonzero slope
determines its two endpoints because the six ordered differences
are distinct. Thus $G$ depends on at most one bit. It cannot be
constant since then $F$ would have degree five. On that one bit the
singleton bound forces $G=1+x_i$ modulo seven, making the bit
inessential to $F$ after all.

Finally take $q=6$. The restricted $G$ has degree at most two modulo
seven. The restricted $F$ still has degree at most four modulo 63.
Keep the **original** complement in $R$, then restrict that table
as well. It has degree at most three modulo 63. Every immediate
predecessor of an input on these six bits is still on those bits, so
the original reflection rule computes $R$ from the restricted
exponents. No upper bound of $6-|S|$ on the complementary exponent
is imposed.

The [six-bit checker](six.py) enumerates exactly these necessary
conditions. Every doubled singleton is essential modulo seven, so
the count $p$ of doubled singletons on the six bits is the original
count, one or four by the neighbor identity. Permute them to the
front. At each mask of size $m$ try all exponents from zero to
$\min(5,m)$, impose the singleton prescription, compute the three
coefficients by subtraction over strict submasks, and check the
three caps. Record the union of masks carrying nonzero $F$
coefficients modulo seven. This is precisely the essential set.
All six bits must be in that union since fixing globally inessential
bits to zero preserves every essential bit modulo seven.

Run `python -B six.py` with Python 3.10 or later. The counts at
successive mask boundaries are

~~~text
p v1 v2 v4 v8 v16 v32 v64
1 1 1 3 15 15 0 0
4 1 1 3 15 22 10 10
~~~

None of the ten complete assignments uses all six bits modulo seven.
The checker raises an error if it encounters such an assignment.
This proves the corollary.
