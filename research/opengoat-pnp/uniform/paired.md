# Arbitrary rank when the affine hull has constant weight

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the following notation. On $X$ of size $n=a+b$, let the positive
integer functions $F,G$ satisfy $F(S)G(S)=2^{|S|}$, with multilinear
degrees at most $a,b$ in membership indicators. Write $F=2^h$,
$t=(-1)^h$, $k(S)=|S|$ and $H=(-1)^kG$. For the Walsh basis
$\chi_I(S)=(-1)^{|I\cap S|}$ let $\mathcal C$ consist of the indices
where both $\widehat F(I)$ and $\widehat H(I)$ are nonzero. They have
size $a$ by the degree bounds. Let $W=A+V$ be the binary affine hull
of $\mathcal C$.

**Theorem.** If every member of $W$ has size $a$, there is a fixed
$a$-set $A_0$ with $F(S)=2^{|S\cap A_0|}$ for every $S$. There is no
restriction on $\dim V$.

## 1. Three properties of the coordinate pairs

For each $i\in X$ let $v_i\in V^*$ evaluate the $i$-th coordinate of
a member of $V$, and let $\alpha_i=(-1)^{\mathbf 1_{i\in A}}$. The label
of $S$ is $z(S)=\sum_{i\in S}v_i$. Write $r(S)$ for the number of
deletions from $S$ changing the sign of $t$.

We use two facts from the [distance theorem](../cancellation/distance.md). There are functions $f,E$
on the label space such that
$$
 t(S)=\chi_A(S)f(z(S)),\qquad h(S)-r(S)\equiv E(z(S))\pmod3.
$$
A coordinate with $v_i=0$ belongs to every common index or to none.
By the [coordinate deletion lemma](../general/recovery.md) it factors off from $F$ or $G$ as
$1+x_i$. Deleting it preserves constant weight of the affine hull, with
the corresponding cap adjusted. Indeed the complementary top products
in the smaller cube are precisely the old ones with the constant
coordinate removed. If no coordinates remain the assertion follows.

The identity
$$
 n-2|A+D|=\sum_i\alpha_i(-1)^{v_i(D)}\qquad(D\in V)
$$
is constant in $D$. Its nonconstant Walsh coefficients vanish. We can
therefore pair the remaining coordinates with equal label and opposite
$\alpha_i$. There are $m$ pairs and $a=b=m$ after deletion. Each pair
has one singleton with $h=1$ and one with $h=0$, by the formula for $t$.
Let $A_0$ collect the first kind, $p(S)=|S\cap A_0|$, and $F_0=2^p$.

A set of **singles** uses exactly one coordinate in each of a chosen
collection of pairs and no others. The empty collection is allowed.
Three properties follow from the label formulas.

1. For fixed chosen pairs, the ratio $t(S)/(-1)^{p(S)}$ is independent
   of the choice of singles. Replacing either member of a pair by the
   other reverses both signs.
2. Adding $d$ other pairs in full does not change the label and
   multiplies $t$ by $(-1)^d$. The contributions of the singles to $r$
   are unchanged. Each whole pair adds exactly one to $r$, since its
   two deletions have opposite signs. Hence the operation increases
   $h$ by $d$ modulo three.
3. In particular, writing $U$ for a union of $d$ other whole pairs,
   $F(S\cup U)\equiv2^dF(S)\pmod7$ because 2 has order three modulo
   seven. The same identity holds exactly for $F_0$.

## 2. Extracting a coefficient

We record an elementary observation over any field of odd characteristic.
Suppose a table $J$ of degree at most $m$ satisfies
$$
 J(S\cup U)=2^dJ(S)
$$
for all singles $S$ and all unions $U$ of $d$ other whole pairs. If
$J$ vanishes on all singles of size less than $l$, fix $l$ pairs.
On their single choices one necessarily has
$$
 J(S)=\lambda(-1)^{p(S)}
$$
for some scalar $\lambda$ depending on the fixed pairs.

Indeed, identify the inputs in each of the other $m-l$ pairs, using
one new variable for each such pair, and multilinearize. Extract the
coefficient of the product of all $m-l$ new variables. The remaining
polynomial has degree at most $l$. If any of the fixed pairs has
neither or both members present, the table is zero for all assignments
of the new variables by the assumption on fewer singles. For single
choices the coefficient equals $J(S)$ because the full coefficient in
$\prod_j(1+x_j)$ is one. Vanishing at $00$ in each fixed pair means
each monomial contains a variable from each pair. Hence it uses exactly
one from each by the degree bound. Vanishing at $11$ then gives opposite
coefficients for the two choices in each pair. This proves the observation.

## 3. Recovery of the signs by reduction modulo seven

We prove simultaneously on all singles that $t=(-1)^p$ and
$F\equiv F_0\pmod7$. These hold for zero and one single. Otherwise
fix a smallest failing collection of $l\ge2$ pairs. For all its single
choices either the signs agree throughout, or they disagree throughout.
Every one-element deletion has the standard sign. Thus $r=p$ in the
first case and $r=l-p$ in the second. The label is fixed, so the same
unit $c=2^{E(z)}$ modulo seven works for all choices. The coefficient
observation applied to $J=F-F_0$ over $\mathbb F_7$ gives either
$$
 (c-1)2^p=\lambda(-1)^p,\qquad\text{or}\qquad
 c\,2^l4^p-2^p=\lambda(-1)^p .
$$
All $p=0,\ldots,l$ occur. The second equation is impossible already for
$p=0,1,2$, since $4,2,-1$ are distinct in $\mathbb F_7$ and their
Vandermonde matrix is invertible. The first equation forces $c=1$ and
$\lambda=0$ from $p=0,1$. This contradicts failure in both cases.
Adding whole pairs now proves the two identities everywhere.

## 4. Lifting through other odd primes

Suppose $F\ne F_0$. Let $j$ be the minimum $3$-adic valuation of a
nonzero difference $F-F_0$. Since parity is standard, $j\ge1$.
The first nonzero residue argument gives
$$
 h(S)-p(S)=2\cdot3^{j-1} w(S),\qquad w(S)\bmod3\ \text{depends only on }z(S).
$$
For clarity, $4^u-1$ has valuation $1+v_3(u)$ for nonzero integers
$u$, by cubing and the binomial theorem. This proves integrality of $w$
and shows that it is nonzero modulo three somewhere. Put
$H_0=(-2)^k/F_0$. Since $FF_0\equiv1\pmod3$,
$$
 H-H_0=-(-2)^k(F-F_0)/(FF_0)\equiv-(F-F_0)\pmod{3^{j+1}}.
$$
Consequently $(F-F_0)/3^j$ modulo three has Walsh support in
$\mathcal C$. Below and above level $a$ this follows from the degree
caps. At the shared level it follows by one coefficient vanishing
outside $\mathcal C$, since the standard pair has just $A_0$ there
and $A_0\in\mathcal C$ by reduction modulo three. Multiplying by
$\chi_{A_0}$ gives $w\bmod3$ by the expansion of
$4^{3^{j-1}}\equiv1+3^j\pmod{3^{j+1}}$. Its support lies in $V$, as claimed.

Choose any prime $q$ dividing
$$
 2^{2\cdot3^{j-1}}+2^{3^{j-1}}+1.
$$
It is odd and is not three, since the displayed integer is one modulo
three. The element $2^{3^{j-1}}$ has order exactly three modulo $q$,
by factoring the difference of cubes. Hence $F/F_0$ modulo $q$ depends
only on the label and differs from one somewhere.

Again $J=F-F_0$ satisfies the whole-pair identity over $\mathbb F_q$.
Take a smallest collection of pairs with a nonzero value on its singles,
which exists by removing all whole pairs. It has at least one pair.
The coefficient observation gives
$$
 (c-1)2^p=\lambda(-1)^p
$$
on all orientations for a fixed ratio $c=F/F_0$ modulo $q$. The values
$p=0,1$ force $3(c-1)=0$, contrary to $q\ne3$ and the nonzero value.
This proves the theorem.
