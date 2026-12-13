# The middle layer at even degrees through 32

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [small-input setting](../higher/powers.md). Let $a=2m$
with $m\in\{6,8,10,12,14,16\}$ and $b\ge0$. Assume
$h(S)$ agrees with the number of reds on every input of size less
than $a$. As throughout, $0\le h(S)\le |S|$ is integral, the two
tables $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear
degrees at most $a,b$, and the number of coordinates is $a+b$.

**Theorem.** There are exactly $2m$ reds. Only inputs with exactly
$m$ reds can differ from the fixed split. On these inputs the
exponent is unchanged by complementing just the selected red bits,
or just the selected blue bits. There is a fixed split whenever
$b<6m$, and for $m=6$ the conclusion holds for every $b$.

Here complementing the red bits means replacing the selected subset
by its complement within all reds. The case $m=6$ gives a proof of
the degree-twelve result without the earlier constraint solver.

## Lower red counts

Write $A,B$ for the reds and blues, and $r=|S\cap A|$. By the
[interpolation and even-degree argument](../higher/evenmore.md#reduction-to-the-lower-red-counts)
we have $|A|=2m$, and
$$
 D(S)=F(S)-2^r=\sum_{K\subseteq S,\ |K|=2m}d_K,\qquad
 D(S^c)\equiv D(S)\pmod{63}.
$$
A nonzero residue requires $6\mid 2m-2r$.
For completeness, the rest of the reduction below checks the
numerical bounds up to 32.

Suppose $i<m$ is the least red count of a coefficient nonzero
modulo 63. Fix its blue part $J$. For red $i$-sets $I$, put
$z_I=2^{-i}d_{I\cup J}$ modulo 63. The possible representatives
are $0,1,3,7,15,31$. By the [two incidence sums](../higher/evenmore.md#counting-neighbors-twice),
on every red $(i+1)$-set the sum of $z_I$ inside it vanishes
modulo 63. Also $(2m-2i)z_I=0$ modulo 63. These identities use
only minimality, complementation and the nonambiguous red count
$i+1$. The positive multiple $2m-2i$ of six is at most 32, so
a nonzero residue must be seven and $2m-2i=18$. But then
$i\le7$, so the sum on any $(i+1)$-set is at most $56$.
This is impossible.

Consequently every row with fewer than $m$ reds agrees modulo 63
and so does every row with more than $m$ reds by complementation.
The [base-64 lemma](../higher/lift.md), including its initial step
and then induction on the red count, gives exact agreement for
fewer than $m$ reds. It uses blue degrees at most $2m\le32$.

## Expansion about twice the all-ones vector

For a fixed red set $R$ write
$$
 f_R(Y)=F(R\cup Y)/2^{|R|},\qquad V_R(Y)=1/f_R(Y)-1,
 \qquad Y\subseteq B .
$$
Every monomial of $G-2^{|Y|}$ contains at least $m$ red variables,
by the lower rows. Thus $2^{|Y|}V_R(Y)$ has blue degree at most
$b-m$ for every $R$. If $b<m$ this already proves the result.

Use $x$ for the blue membership vector. In the expansion
$V_R(x)=\sum_J v_J\prod_{j\in J}(x_j-2)$, all $v_J$ with
$|J|<m$ vanish. In fact multiplying by $\prod_{j\in B}(1+x_j)$
on the cube takes each term to
$(-2)^{|J|}v_J\prod_{j\notin J}(1+x_j)$.
These products are a triangular basis by degree. This argument
works for any required degree drop in place of $m$.

## The first upper row

Fix $|R|=m+1$ and write $f=f_R$, $P=f-1$. All $f(Y)$ are integral
powers of 64, allowing negative exponents. Also $P$ has blue degree
at most $m$ and is zero through size $m-2$, by homogeneity of $D$
and the lower rows. We show $P=0$.

**Height.** Write $f=64^t$. We have $-2\le t\le20$.
The lower bound follows from $|R|\le17$. Choose an inclusion-minimal
blue set $W$ attaining the maximum $M$ of $f$. Each immediate
deletion has value at most $M/64$. As in the
[small maximizing set bound](../general/degree-bound.md#1-a-small-set-attaining-the-maximum),
the Bernoulli average $q(z)$ of $f$ on $W$ has degree at most
$m$, lies in $[0,M]$ for $0\le z\le1$, and has derivative at one
at least $|W|M(63/64)$. Applying Markov's polynomial inequality
to $2q((x+1)/2)/M-1$ on $[-1,1]$ gives $|W|\le2m^2$.
Each multilinear coefficient on $j$ bits has magnitude at most
$3^j$ by inclusion-exclusion since $f(Y)\le2^{|Y|}$. Therefore
$$
 M\le\sum_{j=0}^{16}\binom{512}j 3^j<2^{126}=64^{21}.
$$

**A complementary constraint.** Work modulo $63^2$, inverting
powers of two. Since $P$ is zero modulo 63 we have
$V_R=-P$ modulo $63^2$. This congruence of value tables is preserved
under interpolation and integral changes of variables. Hence $P$
modulo $63^2$ is homogeneous of degree $m$ about the vector of twos,
by the preceding expansion. In particular
$$
 P(1-x)=2^{-m}P(-2x)\pmod{63^2}.
$$
Indeed both arguments after subtracting the vector of twos are
proportional by a factor two. At $|Y|\le m-2$ this gives
$P(B\setminus Y)=0$ modulo $63^2$. At $|Y|=m-1$ we get
$P(B\setminus Y)=-P(Y)/2$ modulo $63^2$ since $m$ is even.

As $64^t\equiv1+63t\bmod 63^2$, the corresponding restrictions
are $t(B\setminus Y)=0$ or $2t(B\setminus Y)=-t(Y)$, respectively,
as **integers**. Indeed $2t(B\setminus Y)+t(Y)$ lies between
$-6$ and $60$. At size $m-1$ we have also $6t(Y)\le m-1\le15$,
so only $0,2,-2$ are possible there.

**No differences on this layer.** The polynomial
$H(x)=f(1-x)-f(x)$ has degree at most $m-1$ by top-degree
cancellation and vanishes through size $m-2$. Its homogeneous
coefficients have the values
$$
 0,\quad c,\quad -64c,\qquad c=64-64^{-2},
$$
by the exact restrictions on $t$. On an $m$-set, suppose $x_1$
coefficients equal $c$ and $x_2$ equal $-64c$. We have
$$
 (x_1-64x_2)c=64^u-64^v,\qquad
 u,v\ge-2,\qquad x_1+x_2\le m .
$$
If the left side is zero then both counts vanish. Otherwise,
multiplication by $64^2$ gives $64^3-1\mid64^{|u-v|}-1$.
Thus $3\mid |u-v|$. A gap at least six forces
$|x_1-64x_2|\ge64^3+1$, impossible. For a gap of three this
absolute value is a power of 64, hence one or 64. Either case
forces $x_1+x_2=1$.

But $H(1-x)=-H(x)$, so the coefficient at any $(m-2)$-set in
$H(1-x)$ vanishes. This says the sum of all coefficients on its
one-point extensions is zero. Two nonzero terms there would lie
in the same $m$-set, just excluded. Thus $H=0$, and $P$ vanishes
through size $m-1$.

Now $P$ is homogeneous of degree $m$. By the minimal-union
argument of the [base-64 lemma](../higher/lift.md) at most one
coefficient is nonzero. A single coefficient gives a nonzero
coefficient on all blue bits in $2^{|Y|}V_R(Y)$, which has
degree at most $b-m$. This proves $f_R=1$ for every $R$ of
size $m+1$.

## Higher and middle rows

For fixed $Y$, only the middle coefficients of $D$ can now
contribute at red size $m+1$, because all coefficients with exactly
$m+1$ reds vanish by the result at blue size $m-1$. We obtain
$$
 \sum_{I\subset U,\ |I|=m} f_I(Y)=m+1\qquad (|U|=m+1).       \tag{1}
$$
Summing over the $(m+1)$-sets in any larger red set shows the
combined middle discrepancy there is zero as well. If some higher
coefficient remains, choose a minimal red part $R$ of one.
On this row $f_R-1$ is therefore homogeneous of degree $2m-|R|$
in the blue bits, even though the individual middle coefficients
need not vanish. Again the powers of 64 and the minimal-union
argument followed by the full blue coefficient test exclude it.

For fixed $Y$, the middle discrepancy as a function of the red
bits is now homogeneous of degree $m$, and zero off the middle
rank. Its difference from its red complement has degree below
$m$ and vanishes below size $m$. So $f_I(Y)=f_{A\setminus I}(Y)$
on the middle rank.

When $|Y|<m$, the values $f_I(Y)$ are all one. The congruence
of $D$ with its complement implies each $f_I(B\setminus Y)$ is
a power of 64. Every one is at most $m+1<64$ by (1), hence at
most one. Equality of the sums in (1) forces all of them to be one.
Now $f_I(1-x)-f_I(x)$ has degree below $m$ and vanishes below
size $m$. Thus $f_I$ is also invariant under blue complementation.
In particular $f_I-1$ is homogeneous of degree $m$ in blue and
invariant under blue complementation, without any assumption on
the number of different powers it takes.

## Four roots

Sum over red $m$-sets and put
$$
 L(Y)=\sum_I V_I(Y)=\sum_I\frac{(f_I(Y)-1)^2}{f_I(Y)}\ge0 .
$$
The identity follows by summing (1). The coefficient of the full
red monomial in $G$ is $2^{|Y|}L(Y)$ since $m$ is even.
It has degree at most $b-2m$ in blue. Let $\ell(z)$ be the
multilinear extension of $L$ on the diagonal $x_v=z$. This is the
Bernoulli average for $0\le z\le1$. It vanishes to order at least
$m$ at zero and at one, by the low blue ranks and complement
symmetry. By the expansion about two, it vanishes to order at least
$2m$ at two and by symmetry also at minus one.

If $b<6m$, these multiplicities exceed the degree. Thus
$\ell(1/2)=0$, forcing $L=0$ and exact agreement everywhere.
The same holds for any $b$ if each middle row takes at most six
distinct values. Indeed its reciprocal can then be interpolated
by a polynomial of degree at most five in that row, so
$\deg L\le5m$.

## Twelve without a solver

Take $m=6$. The seven values in (1) are positive powers of two
summing to seven. Each is at most four, and none can be below
$1/16$. Indeed multiplying by 64 gives powers with sum 448.
If a term is one or two, the remaining sum has more than six
binary ones. If a term is four, the remaining 444 has exactly
six binary ones, so the other six terms have to be
$4,8,16,32,128,256$. In particular a value of $1/16$ requires
a different unscaled row value of four in the same sum.

Fix a red seven-set $U$. Put $Z=\sum_{I\subset U,\ |I|=6} V_I$.
The coefficient of the red monomial on $U$ in $G$ is
$-2^{|Y|}Z(Y)$ since the other red rows are standard.
Thus $Z$ has no terms below degree seven about the vector of
twos. All values of $4Z$ are integers, so all coefficients in
this expansion of $4Z$ are integers. Modulo two the center is
zero, and $4Z$ vanishes on every blue six-set. But a value
$f_I(Y)=4$ contributes an odd summand to $4Z(Y)$, and all
other values contribute even summands. At most one four fits
in (1). Hence no four occurs on a blue six-set, and neither
does $1/16$.

On each middle row the coefficients of $f_I-1$ are its values
minus one on blue six-sets. They are all multiples of $1/8$.
Consequently every value on the row belongs to
$\{1/8,1/4,1/2,1,2,4\}$. The six-value argument finishes the proof.
