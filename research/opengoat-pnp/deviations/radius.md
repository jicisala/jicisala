# Strict covering radius from the degree of the ratio

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the notation of the [first digit argument](../uniform/cover.md).
Let $X=A\sqcup B$, $a=|A|$, $b=|B|$, and write $p(S)=|A\cap S|$.
Suppose $F=2^h$ and $G=2^{|S|-h}$ are positive integer tables of
multilinear degrees at most $a,b$. Assume $h\equiv p$ modulo two
but $F\ne 2^p$. Put
$$
 j=\min_S v_3(F(S)-2^{p(S)}),\qquad
 L=2\cdot 3^{j-1},\qquad Z=2^L,\qquad Q=(Z^2+Z+1)/3.
$$
Here $v_3(0)=+\infty$. Then $w=(h-p)/L$ is integral and nonzero
modulo three somewhere. Write $K$ for the binary translation
periods of $w$ modulo three, and use the ratios
$$
 R=F/2^p=Z^w,\qquad V=G/2^{|S|-p}=R^{-1}=R^2\pmod Q.
$$
The modulus $Q$ is prime to six and $Z$ has order three modulo
$Q$. In particular $1,Z,Z^2$ are distinct and their pairwise
differences are units modulo $Q$. These facts follow from
$Z\equiv1\pmod3$, $Z^2+Z+1\equiv3\pmod9$ and
$\gcd(Z^2+Z+1,Z^2-1)\mid3$.

**Theorem.** In the ring modulo $Q$,
$$
 \deg_B R\ge L+1,\qquad \deg_A V\ge L+1.
$$
Consequently both $\pi_AK$ and $\pi_BK$ have covering radius
at least $L+1$, and both parts have at least $2L+2$ active bits.
In particular for $j=2$ the respective bounds are seven and
fourteen. The degree and radius statements impose no bound on
the number of bits, the affine rank or the cancellation mass.

Indeed Section 2 of the first digit argument bounds $\deg_B R$
above by $\rho(\pi_A K)$, and symmetrically for $V$.
An inactive bit means one whose singleton belongs to the
corresponding projection of $K$. These singletons and the full
vector of that part are in the projection, so the radius is at
most half the number of active bits. We prove the degree assertion
by contradiction, assuming $\deg_B R\le L$. Exchanging the two parts
and tables proves the other assertion.

## 1. Opposite degree restrictions and the low rows

For clarity write $S\subseteq A$ and $T\subseteq B$ and evaluate
tables at $S\cup T$. A row is the table in $T$ at a fixed $S$.
We use $x_i$ for membership and $q_i=1-x_i/2$ so
$q_i(1+x_i)=1$. Subscripts on $x,q$ denote products on the
specified sets. For a coefficient of $V-1$ on $q_J$ in its
$B$ variables,
$$
 \deg_A [q_J]\,(V-1)\le |J|.                                \tag{1}
$$
Indeed multiplication by $z_B=\prod_{i\in B}(1+x_i)$ turns
$q_J$ into $z_{B\setminus J}$, and $z_B(V-1)=G-z_B$ has total
degree at most $b$. This uses only independent affine changes of
coordinates with invertible slopes. In particular the constant
coefficient of $V-1$ in $q_B$ is independent of $S$, and its
linear coefficients are affine in $S$.

We recall two facts modulo three. The Walsh support of $w$ consists
of indices with equal numbers of bits on the two sides. Indeed the
first differences $(F-2^p)/3^j$ and
$((-1)^{|S\cup T|}G-(-1)^{|S\cup T|}2^{|T|})/3^j$
are opposite modulo three and supported at levels at most and at
least $a$, respectively. The first is $\chi_A w$ modulo three,
as in Section 1 of the linked proof. It follows that the average
of $w$ over $B$ is constant modulo three, and simultaneous
complementation preserves $w$ modulo three. In particular
$$
 R(A\setminus S,B\setminus T)=R(S,T),\qquad
 V(A\setminus S,B\setminus T)=V(S,T)\pmod Q.               \tag{2}
$$

First suppose $L\ge6$. The exponent bounds give
$$
 -|S|\le Lw(S,T)\le |T|.                                  \tag{3}
$$
If $|S|<L$, then $R=1$ through size $L-1$ in $B$, and
$R\in\{1,Z\}$ at size $L$. Since its $B$-degree is at most $L$,
each such row is
$$
 R=1+(Z-1)\sum_E x_E                                     \tag{4}
$$
over some family of $L$-sets in $B$. There can be at most one
set in the sum. Otherwise choose a union of two distinct sets of
smallest possible size $u$. Any two counted sets within that union
must also have union of size $u$, so their complements in it are
pairwise disjoint. The number of counted sets there lies between
two and $\lfloor u/(u-L)\rfloor\le L+1$. But $(R-1)/(Z-1)$
takes only the residues $0,1,Z+1$, a contradiction.

However, (1) and (2) imply for each row that the multilinear
interpolant of $V-1$ has the same value at all $x_i=2$ and at
all $x_i=-1$ in $B$. Indeed the former value is the constant
$q$ coefficient, and the latter is that same coefficient on the
complementary row. If the sum in (4) had exactly one term, then
$V-1=(Z^2-1)x_E$ would take the two different values
$(Z^2-1)Z$ and $Z^2-1$ there. Thus all rows with $|S|<L$
are standard.

By (1) each coefficient of $V-1$ in the $q$ basis with
$|J|<L$ vanishes on the entire $A$ cube, as its values on
the rows of size at most $|J|$ determine it. The same is true
in the complemented basis $q'_i=3/2-q_i$ by (2).

We record a consequence used twice below. Suppose a row of
$V-1$ is homogeneous of degree $d>0$ in $q$, and its expansion
in $q'$ has no terms below degree $d$. Then it is homogeneous
of degree $d$ in the ordinary $x$ basis as well. In fact,
write it as $\sum_{|J|=d}c_J q_J$. At any $I$ of size below
$d$ the coefficient in $q'$ equals
$(-1)^{|I|}(3/2)^{d-|I|}\sum_{J\supseteq I} c_J$.
The sum therefore vanishes since $3/2$ is a unit.
Substituting $q_i=1-x_i/2$ gives zero coefficients below
degree $d$ in $x$ too.

## 2. Rows below twice the first exponent step

Continue to assume $L\ge6$. Fix $|S|<2L$ and let $P_+,P_-$ be
the indicators of $w=1,-1$ modulo three on this row. By (3),
$P_+$ vanishes at $|T|<L$, since the negative representative
$-2$ is excluded. Also
$$
 (R-1)/(Z^2-1)=P_--ZP_+\pmod Q.                           \tag{5}
$$
We give the lifting argument of [the strict bound](../uniform/strict.md)
here because it applies on this entire range of rows.

Let $P_0$ count the $L$-subsets of its input on which $P_+=1$.
If $P_+\ne P_0$, take an inclusion-minimal differing input $Y$.
Its size is at least $L+1$. The counted sets in $Y$ have pairwise
disjoint complements there by minimality, hence $P_0(Y)\le L+1$.
Take an $(L+1)$-face with top $Y$ and write $\delta$ for its
alternating sum with positive top sign. Since $P_0$ has degree
at most $L$, we obtain
$$
 0<|\delta P_+|=|P_+(Y)-P_0(Y)|\le L+1,\qquad
 |\delta P_-|\le 2^L=Z.
$$
By (5), $\delta P_-=Z\delta P_+$ modulo $Q$ and hence exactly
because $Q>Z(L+2)$ for $L\ge6$. This requires
$|\delta P_-|=Z$, so $P_-$ fills one parity class of the face
and vanishes on the other. Its disjoint indicator $P_+$ cannot
have a nonzero alternating sum of the same sign. Consequently
$P_+=P_0$. This is zero or one monomial $x_E$ of degree $L$,
since two such monomials would give a value at least two on
their union. Then (5) also forces $P_-$ to have real degree at
most $L$, as its $(L+1)$-face differences vanish modulo $Q$
and have magnitude at most $Z<Q$.

It follows that $V-1=(Z-1)P_-+(Z^2-1)P_+$ has $B$-degree
at most $L$ modulo $Q$ on this row. By the two vanishing
conditions from Section 1 it is homogeneous of degree $L$
in the $q$ basis and hence in the $x$ basis. The coefficients
of $(V-1)/(Z-1)$ at size $L$ are its values there, represented
by $0,1,Z+1$. At most one can be nonzero. To see this, take
the smallest union of two nonzero supports, as in Section 1.
At that input between two and $L+1$ positive representatives
would contribute. Their sum is below $Q$ since
$(L+1)(Z+1)<Q$ for $L\ge6$. If one contributes $Z+1$ the
sum exceeds $Z+1$, and otherwise it lies between two and $L+1$.
Neither is allowed. A single nonzero term is excluded by the
zero constant coefficient in the $q$ basis, since $x_E$ at all
$x_i=2$ is the unit $Z$. Thus all rows with $|S|<2L$ are standard.

## 3. Eliminating the last possible coefficients

Since $V=R^2$ modulo $Q$, its $B$-degree is at most $2L$.
By (1) and the agreement through row size $2L-1$, every $q_B$
coefficient of $V-1$ below degree $2L$ vanishes everywhere.
By (2) the same holds in the complemented basis.
Section 1 therefore gives homogeneity of degree $2L$ also in
the $x_B$ basis. In particular $V=1$ on every input with
$|T|\le L$, and so $R=1$ there. Its $B$-degree bound gives
$R=1$ everywhere, contrary to the nonzero first digit.

## 4. The case $L=2$

Here $Z=4$, $Q=7$. We can also start from the weaker assumptions
of the [six-active-bit theorem](../frontier/active5.md), with the degree caps
only required modulo 63, $h\equiv p\pmod2$ and $w=(h-p)/2$
nonzero modulo three somewhere. Its first section provides the
same balance, complement and ring properties used in Section 1.

Again assume $\deg_B R\le2$. On any row $|S|\le1$, (3) and the
degree bound give $R=1+3\sum_E x_E$ for a family of pairs.
Two adjacent pairs would give zero or three on their triple,
both impossible. Two disjoint pairs in a matching give zero on
their union. Thus the row is one or $1+3x_E$ for a single pair.
In the latter case $V-1=x_E$ has constant $q_B$ coefficient four.
If this holds at $S=\varnothing$, complementation makes the full
row of $V-1$ equal to $\prod_{i\in E}(1-x_i)$ with constant
$q_B$ coefficient one. This contradicts (1).
Therefore all rows of size at most one are constant one,
by constancy of the degree-zero coefficient.
It follows by (1) that the constant and linear $q_B$ coefficients
of $V-1$ vanish everywhere.

Apply the finite quadratic row classification from
[Section 3 of the orientation argument](../frontier/liftrows.md#3-quadratic-rows-determine-the-ratio),
checked in [liftrows.py](../frontier/liftrows.py). Its hypotheses here are
$R\in\{1,2,4\}$, $\deg_B R\le2$ and zero constant and linear
$q_B$ coefficients of $R^2-1$. In addition to the constant row
one, this permits the following two rows on the relevant bits,
written in increasing binary mask order.
$$
 (2,1,1,4,1,4,4,4),\qquad
 (2,1,1,1,1,1,1,2,1,1,1,2,1,2,2,4).
$$
Both nonconstant rows have value four at the full input, whereas
no row in the list has value four at the empty input. Irrelevant
bits do not change either value. By (2) the full value of each
row equals the empty value of its complementary row, so no
nonconstant row occurs. Thus $R=1$ everywhere, a contradiction.

This finishes the two degree bounds and the asserted strict
covering-radius improvement.
