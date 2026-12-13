# Lifting a modular coordinate split past matched pairs in residual degree four

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed the proof
and checker. This note has not undergone peer review or formal verification.

**Lifting theorem.** Use either row family of the
[matching argument](../uniform/matching.md), with the setup of Sections 1–2
before padding. After deleting constant columns and choosing $m$
disjoint complementary pairs, suppose the residual caps
are $4,s$. Write $Y$ for the remaining $4+s$ coordinates. Assume that
with all $m$ pairs absent the tables are congruent modulo $63$ to
$z_A,z_B$, where $Y=A\sqcup B$, $|A|=4$, $|B|=s$ and
$z_D(y)=2^{|D\cap y|}$.

Then the split extends modulo $63$ across **all** the pairs. In the
case of matching on the full common support $\mathcal C$, it also
holds over the integers. The modular split on $Y$ is a hypothesis
of this lifting theorem.

## 1. Extracting the orientation terms

Write $F=2^h$, $t=(-1)^h$. As in the matching argument each pair has
one doubled singleton of $F$. Use those members together with $A$
for the standard first factor $F_0$, and the other coordinates for
$G_0$. We work by induction on the number $l$ of pairs represented by
exactly one member. Whole pairs double both tables modulo $63$ and
can be removed. The case $l=0$ holds by hypothesis.

Fix $l\ge1$ designated pairs and write $u$ for the number of doubled
members chosen among their singles. For a residual input $y\subseteq Y$
and $p=|A\cap y|$, let $\sigma(y)=(-1)^{d(y)}$ be the ratio of $t$
to $(-1)^{p+u}$, with $d$ taking values zero and one. This ratio is
independent of the orientations because a swap reverses both signs.
As in Section 3 of the matching argument, there are powers of two
$J(y),K(y)$ modulo $63$ with $JK=z_Az_B$ satisfying
$$
(F,G)=
\begin{cases}
(J2^u,K2^{l-u})&d=0,\\
(J2^{l-u},K2^u)&d=1.
\end{cases}
\tag{1}
$$
Indeed, all predecessors obtained by deleting one of the singles have
standard signs by induction. Their sign-change count is $u$ or $l-u$
respectively. The other deletion tests do not change under swaps.
The label identity for $h$ minus the sign-change count gives (1) in
exponents modulo three, and sign parity supplies the modulus six.

Identify and extract all other whole pairs in the differences
$F-F_0,G-G_0$. The resulting functions have degrees at most $4+l,s+l$
modulo $63$. Both vanish if any designated pair is absent or whole.
The coefficients containing both bits of every designated pair are
$(-3)^l(J-z_A)$ and $(-3)^l(K-z_B)$, by (1). Hence over $\mathbb F_7$,
$$
\deg(J-z_A)\le4-l,\qquad \deg(K-z_B)\le s-l .
\tag{2}
$$
A negative degree cap forces the zero function.

## 2. Determining $J$ by small row checks

Over $\mathbb F_7$, $J$ takes values in $\{1,2,4\}$.
If $l=1$ and $|y|\le3$, we have the additional restriction
$$
J(y)\in\{2^q\bmod7:0\le q\le |y|,\ q\equiv p\pmod2\}.
\tag{3}
$$
In fact the two exponents are a consecutive pair modulo six, each
in $[0,|y|+1]\subseteq[0,4]$. There is no wrap, and in both cases of
(1) the smaller exponent has parity $p$. We impose (3) only through
size three.

The [finite checker](lift4.py) uses $c=3$ when $l=1$, and $c=2$
when $l\ge2$. It enumerates all $J$ with $\deg(J-z_A)\le c$ and the
stated value restrictions on four $A$ bits and a small number of $B$
bits. A $B$ bit is relevant if changing that bit alone can change $J$.
The computed counts are

| $c$ | $B$ bits | Tables | Maximum relevant $B$ bits |
|---:|---:|---:|---:|
| 3 | 0 | 411 | 0 |
| 3 | 1 | 1,463 | 1 |
| 3 | 2 | 2,762 | 2 |
| 3 | 3 | 4,308 | 2 |
| 3 | 4 | 6,101 | 2 |
| 2 | 0 | 2,667 | 0 |
| 2 | 1 | 3,099 | 1 |
| 2 | 2 | 3,531 | 1 |

These bounds extend to arbitrary $s$. If $c=3$, a monomial containing
three $B$ bits would make all three relevant after setting the other
$B$ bits to zero. Hence each monomial uses at most two $B$ bits.
If three or more bits were relevant, add nonzero monomials until
the union of their $B$ indices first reaches three. The union has size
three or four, contradicting the corresponding row of the table after
restricting the other $B$ bits to zero. For $c=2$, the two-bit check
first rules out monomials with two $B$ bits, and then any two relevant
$B$ bits.

Every irrelevant $B$ bit contributes a separate factor $1+x_i$ to
$K-z_B=z_B(z_A/J-1)$ over $\mathbb F_7$. Removing it lowers the cap
in (2) by one. For $l\ge2$ there is at most one relevant bit left, so
the reduced cap is negative. This forces $K=z_B$ and $J=z_A$.
For $l=1$ we can reduce to exactly two $B$ bits, retaining any needed
irrelevant bits or adjoining dummy bits if $s<2$. Each new bit multiplies
the table $K-z_B$ by $1+x_i$ and preserves (3).
Checking $\deg(K-z_B)\le1$ on the 2,762 candidates leaves exactly one,
namely $J=z_A$. This proves $J=z_A$ and $K=z_B$ modulo seven in all cases.

For reproducibility, run `python -B lift4.py` with Python 3.10 or later.
The program uses only the standard library. It processes $B$ masks
$T$ in increasing order. Given the earlier rows, it subtracts $z_A$
and the coefficient functions for proper submasks of $T$. The remaining
function, the coefficient of $x_T$ in $J-z_A$, must have $A$-degree
at most $c-|T|$. This is enforced by the same recursion in $A$,
trying every permitted entry at each mask. Negative caps require
the entire coefficient function to vanish. The union of the $B$ masks
carrying nonzero functions is exactly the set of relevant $B$ bits.
The final quotient test uses Möbius inversion over all six bits.

## 3. Constraints on reversal

As in Section 5 of the matching argument, extract one doubled bit
in a designated pair and both bits in the $l-1$ other pairs. By (1)
the coefficient for the first difference table is
$-(-3)^{l-1}z_A d$ modulo seven. Consequently
$$
\deg_{\mathbb F_7}(z_A d)\le 5-l.
\tag{4}
$$
For $l=1$, (4) holds modulo $63$ as well. Indeed (1) gives
$J$ an exponent of parity $p$ for all $y$, since the sign of $F$
modulo three is $(-1)^{p+u+d}$. Its value modulo seven fixes that
exponent modulo three, so $J=z_A$ modulo $63$.

For fixed pair orientations the residual sign table $\sigma\chi_A$
has Walsh support at level four modulo three. Each original frequency
of $t$ modulo three selects one coordinate per pair, and the prescribed
constant columns, leaving four residual coordinates in its index.
Thus every Walsh frequency of $\sigma$ modulo three uses equally
many $A$ and $B$ indices. In particular $\sigma$ and $d$ are invariant
under simultaneous complement, exactly as integer tables since the two
signs are distinct modulo three. The average of $\sigma$ over $B$
is independent of the $A$ input modulo three.

Complementation gives (4) with $z'_A=\prod_{i\in A}(2-x_i)$ as
well. For a $B$ frequency $I$, let $d_I$ be the partial Walsh
coefficient as a function on $A$. Both $z_A d_I$ and $z'_A d_I$
have $A$-degree at most $5-l-|I|$ over $\mathbb F_7$.
Use the tensor basis of the [covering-radius argument](../uniform/cover.md),
with factors $1/(1+x_i)$ and $1/(2-x_i)$. For a term with $v$
second choices, multiplication by $z_A$ or $z'_A$ gives respective
leading degrees $v$ and $4-v$ with nonzero leading factors. The leading
sets for each multiplier are distinct, so a surviving term requires
$$
2\le\max(v,4-v)\le5-l-|I|.
\tag{5}
$$

Call the function on $B$ at a fixed $A$ input a row. For $l\ge2$
each row of $d$ has degree at most one modulo seven.
Every such Boolean row is constant, a bit or its complement,
since a nonzero slope determines both endpoints. The averages of
$\sigma$ over $B$ are respectively $1,-1$ for constant signs and
zero for nonconstant signs. They agree modulo three, so either all rows
are the same constant or all are nonconstant. In the latter case
the $B$ average of $z_A d$ is $z_A/2$ modulo seven, contradicting
(4) since this has degree four. Constant $d=1$ is also impossible
by (4). This settles $l\ge2$.

## 4. The one-pair case

Suppose $l=1$. By (5) the $B$ rows of $d$ have degree at most two
modulo seven. Every third alternating difference of a zero-one
function has magnitude at most four. All such differences must therefore
vanish as integers, so the real degree of each row is at most two.

Write $\sigma_I(U)$ for the partial Walsh coefficient of the sign
$\sigma$ at the $B$ frequency $I$, on row $U\subseteq A$.
For any $B$ pair $I$ put $D=2\sigma_I$. Then $D$ is integer-valued
with $|D|\le2$. Indeed $\sigma=1-2d$ and the degree-two coefficient
of $d$ at $x_I$ is $-D$.

By (4) modulo 63, $z_A D$ has $A$-degree at most two modulo 63.
This bound holds over the integers as well. In any alternating sum on
a three-face, divide by the common power of two coming from the fixed
bits. The result still vanishes modulo 63 and has magnitude at most
$2(1+2)^3=54$. Complementation gives $D(A\setminus U)=D(U)$,
so $z'_A D$ also has integer degree at most two.

By the tensor argument of (5) over the rationals, each surviving
term of $D$ uses exactly two second choices. On values at a bit in
the order $0,1$, the operator
$$
\frac13\begin{pmatrix}5&-4\\4&-5\end{pmatrix}
$$
has eigenvalues $1,-1$ on the two respective basis functions.
The sum of the four operators annihilates $D$. At $U\subseteq A$ this
gives
$$
\sum_{i\in A\setminus U}D(U\cup\{i\})
=\frac52(2-|U|)D(U)+\sum_{i\in U}D(U\setminus\{i\}).
\tag{6}
$$
On the other hand $D$ modulo three is supported at Walsh level two
in $A$, by balance. The sum over its four neighbors is zero modulo
three since that level has adjacency eigenvalue $4-2\cdot2=0$.
Comparing with (6) at the empty set forces $D(\varnothing)=0$ modulo
three, hence exactly. Then the same comparison at each singleton
forces $D=0$ there. By complement symmetry this holds through all
rows except $|U|=2$. Thus on each of these outer rows $\sigma$ is a
constant sign or a signed single character of $B$.

For a singleton frequency $I\subseteq B$, complement symmetry gives
$\sigma_I(A\setminus U)=-\sigma_I(U)$. The full $A$ coefficient in
$z_A\sigma_I$ is zero modulo 63 by (4). Pairing complementary sets
in its alternating sum yields
$$
-15\sigma_I(\varnothing)+6\sum_{i\in A}\sigma_I(\{i\})\equiv0\pmod{63}.
$$
Indeed the middle terms cancel. The displayed integer has magnitude
at most $15+24=39$, so it is zero. Since
$\sigma_I(\varnothing)\in\{-1,0,1\}$, divisibility by six forces it
to vanish. Therefore the empty $A$ row has constant sign, necessarily
one because $d(\varnothing)=0$ by the designation of the doubled member
of the pair. The common average modulo three now forces every outer
row to have sign one.

For each fixed $B$ input, $d$ modulo three has $A$-degree at most two
by balance and the real $B$-degree bound. Its only possible nonzero
values are on the six $A$ pairs. Each triple has value zero, so the
three pair values there must sum to zero modulo three. As zero-one
values they are all equal. This propagates across all pairs, and hence
$$
 d(U,T)=\mathbf 1_{|U|=2}\,e(T).
$$
The coefficient of the full $A$ monomial in $z_A d$ is $24e(T)$,
constant modulo 63 by (4). Thus $e$ is constant. By balance a function
independent of $B$ must also be constant in $A$ modulo three, forcing
$d=0$.

## 5. Conclusion

The signs agree and the first table has standard values modulo seven.
Combining parity with the order of two modulo seven gives $F=F_0$
modulo $63$, and the product gives the same conclusion for $G$.
This completes the induction. For matching on $\mathcal C$,
the [covering-radius theorem](../uniform/cover.md) now gives exact recovery as in
Section 6 of the matching argument. Indeed any first nonzero difference
has minimum 3-adic valuation at least two, so the lower bound on the
radius is at least six. Clearing the matched and constant coordinates
and complementing the four remaining positions on the $A$ side
gives an upper bound of two.
