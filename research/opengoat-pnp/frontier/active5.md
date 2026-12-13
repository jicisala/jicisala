# At least six active coordinates at the first parity-preserving error

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the proof and finite checker. This note has not
undergone peer review or formal verification.

Let $X=A\sqcup B$, $a=|A|$, $b=|B|$, and $p(S)=|A\cap S|$.
Take integers $0\le h(S)\le |S|$ and put
$$
 F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)}.
$$
Assume that the multilinear degrees in membership bits satisfy
$\deg F\le a$, $\deg G\le b$ **modulo 63**. Assume also
$h\equiv p\pmod 2$ and put $w=(h-p)/2$.

Index the normalized Walsh transform by subsets, using
$\chi_I(S)=(-1)^{|I\cap S|}$ and writing $+$ for symmetric difference.
Define
$$
 K=\{D\subseteq X:w(S+D)\equiv w(S)\pmod3\text{ for every }S\}.
$$
Equivalently, this is the orthogonal complement over $\mathbb F_2$
of the span of the Walsh support of $w\bmod3$. Indeed translation
multiplies the coefficient at $I$ by $\chi_I(D)$, and the two signs
are distinct modulo three. Call a bit of $A$ active if its singleton
is absent from $\pi_A K$, the projection to $A$. Define activity on
$B$ analogously.

**Theorem.** If $h\not\equiv p\pmod6$, both sides have at least six
active bits. In particular, character parity with $a\le5$ or $b\le5$
implies a coordinate split modulo 63. This improves the bound in
the [four-active-bit calculation](../uniform/l2.md) for the case $L=2$,
with no bound on the total number of coordinates or the Walsh rank.

## 1. Degree and translation constraints

Put $F_0=2^p$, $G_0=2^{|S|-p}$ and $H=(-1)^{|S|}G$, with $H_0$
defined from $G_0$ in the same way. Since $4=1+3$, modulo nine
$$
 F-F_0\equiv3\chi_A w,\qquad H-H_0\equiv-3\chi_A w.
$$
This uses inversion for negative $w$. The first difference uses
Walsh levels at most $a$ modulo nine and the second uses levels at
least $a$, since multiplication by $\chi_X$ complements each index.
Dividing by three gives $\chi_A w$ supported at level $a$ modulo
three. Thus $w\bmod3$ is balanced, meaning that each index in its
Walsh support uses equally many bits of $A$ and $B$. In particular
$X\in K$, and the average of $w$ over $B$ is constant in $A$ modulo
three.

In the rest of the proof the degree calculations are over
$\mathbb F_7$. Write $x_i$ for the membership bits, $z_i=1+x_i$,
$z'_i=2-x_i$, $y_i=1/z_i=1-x_i/2$, and use set subscripts for
products. Since $4$ has order three modulo seven,
$$
 R=F/z_A=4^w\in\{1,2,4\},\qquad G/z_B=R^2.
$$
The translations in $K$ preserve $R$. For each $B$ frequency $J$
let $P_J$ be its partial Walsh coefficient in $R$, a function of
the $A$ input. Then $z_A P_J$ has degree at most $a-|J|$ in $A$.
Indeed only monomials in $F$ involving all bits of $J$ can
contribute. If $U\in\pi_A K$, choose $T\subseteq B$ with $U+T\in K$.
Flipping $U$ multiplies $P_J$ by $\chi_J(T)$, so
$z_A(\cdot+U)P_J$ satisfies the same degree bound.

Let $C$ be the active bits of $A$ and $c=|C|$. We prove that
$c\le5$ implies $R=1$. The projection $\pi_A K$ contains every
inactive singleton and also $C$, since it contains $A$.
Expand $P_J$ in the tensor basis with factors $1/z_i$ and $1/z'_i$
on $A$, indexed by the set $\omega$ of second choices. This is a
basis since the one-bit determinant is $3/4$. For fixed $U$ the
products with $z_A(\cdot+U)$ have distinct leading monomials on
$\omega+U$, with nonzero leading coefficients because the unmatched
ratios have slopes $\pm3/2$. Comparing the largest terms first, every
nonzero coefficient must satisfy
$$
 |\omega+U|\le a-|J|\qquad (U\in\pi_A K).
$$
Choose $U$ on inactive coordinates so that $\omega+U$ includes all
of them, and use $U+C$ as well. Writing $v=|\omega\cap C|$ gives
$$
 \max(v,c-v)\le c-|J|.
$$
It follows that the $B$-degree of $R$ is at most
$\lfloor c/2\rfloor\le2$. Also, with inactive inputs zero,
$z_C P_J$ has degree at most $c-|J|$, by the bound on $v$.

For any $B$ pair $E$, write $D_E$ for the coefficient of $x_E$ in
$R$ as a function of $A$. It equals $4P_E$ since $R$ has $B$-degree
at most two. Let $T\subseteq B$ satisfy $C+T\in K$. On active inputs
$S\subseteq C$ with inactive inputs zero we have
$$
 \deg(z_C D_E)\le c-2,\qquad
 D_E(C\setminus S)=\chi_E(T)D_E(S).                         \tag{1}
$$

## 2. The first rows

Call $R(S,\cdot)$ at fixed $S\subseteq A$ a row. If $|S|\le1$,
then $-1\le2w(S,Y)\le |Y|$ for all $Y\subseteq B$. Thus the row
is one through size one in $B$, and one or four on pairs. By the
quadratic bound it has the form $1+3\sum_E x_E$ for certain pairs.
Two adjacent pairs would give either zero or three modulo seven on
their triple, impossible. Two disjoint pairs would then give zero
on their four-set. The row is therefore one or $1+3x_E$ for one
pair $E$.

Expand $R^2-1$ in $y$-monomials on $B$. Its constant coefficient
$\tau$ is independent of $A$, and the vector $\lambda$ of linear
coefficients is affine in $A$. In fact multiplying by $z_B$ gives
$G-z_B$ of degree at most $b$. The coefficient of $y_J$ becomes the
coefficient of $z_{B\setminus J}$ in this latter expansion, of
$A$-degree at most $|J|$ since the $z_i$ are affine coordinates.

On a row $R=1$ we have $\tau=0$, $\lambda=0$, and mean $w=0$
modulo three. On a row $R=1+3x_E$ we have $R^2-1=x_E$,
$$
 \tau=4,\qquad \lambda=3\,\mathbf{1}_E,\qquad
 \operatorname{mean}_B w=1\pmod3.
$$
Here $\mathbf{1}_E$ is the incidence vector of the pair, and
$w=x_E$ modulo three has mean $1/4$. The constant $\tau$ forces all
rows with $|S|\le1$ to be of the same type. We distinguish these
two cases.

## 3. A finite row calculation

On a row with $|S|=2$ the values on the empty input and singletons
of $B$ belong to $\{1,2\}$ since $-2\le2w\le1$ there. For any
quadratic row with these restrictions and values in $\{1,2,4\}$,
the following implications hold. A relevant bit is one on which
the row depends. Row entries are listed in increasing binary mask
order after removing irrelevant bits.

* **Case I.** If $\tau=0$, $\lambda=0$ and the mean of $w$ is zero
  modulo three, the row is one or
  $(2,1,1,4,1,4,4,4)$. In particular every quadratic coefficient
  is zero or four.
* **Case II.** Suppose $\tau=4$ and the mean of $w$ is one modulo
  three. Suppose $\lambda/3$ modulo seven has integer representatives
  $m_i\in\{-1,0,1,2\}$ with $\sum_i m_i=2$ over the integers.
  Then the row and vector $m$ on the relevant bits are
  $(2,1)$ with $m=(2)$, or $(1,1,1,4)$ with $m=(1,1)$.

To reproduce the calculation, run the standard-library checker
[active5.py](active5.py) with Python 3.10 or later using
`python -B active5.py`. It gives

~~~text
bits  all  full  I  II
0 2 2 1 0
1 4 2 0 1
2 24 18 0 1
3 190 128 1 0
4 811 181 0 0
5 2445 68 0 0
6 5967 0 0 0
7 12637 0 0 0
~~~

The program visits masks in increasing order, subtracting the sum
of previously assigned proper-submask coefficients from each
permitted value to get the next coefficient. Beyond size two this
coefficient must be zero. The union of supports of the nonzero
monomials is exactly the set of relevant bits. The column “full”
counts rows using all bits. There are none on six or seven bits,
so in any dimension there are at most five relevant bits. Otherwise,
add nonzero monomial supports until their union first reaches size
six or more. Its size is six or seven, and restricting the remaining
inputs to zero preserves those monomials. The two cases are now
checked on the relevant bits only, since irrelevant bits change
neither the mean nor the constant term and give zero linear
coefficients. The checker obtains $w\bmod3$ from $1,2,4$ via
$0,-1,1$ respectively. It uses $x_i=2-2y_i$ to convert the
value table of $R^2-1$ to its $y$-coefficients.

## 4. Case I

If all rows with $|S|\le1$ are one, then $\lambda$ vanishes
identically since it is affine, and the mean of $w$ is always zero
modulo three. Case I applies on every two-set. For a fixed $E$
write $D=D_E$ in (1). The values at the empty input and singletons
are zero. By (1) the same holds on their complements in $C$. For
$c\le3$ this covers all inputs. When $c=4$, the coefficient at any
triple in $z_C D$ is four times the sum of the three values of $D$
on its pairs. This vanishes by (1), so each value is zero since
the entries are zero or four.

Let $c=5$, $\varepsilon=\chi_E(T)$, and put
$$
 W=\sum_{|S|=2,\ S\subseteq C}D(S),\qquad
 W_i=\sum_{|S|=2,\ i\in S\subseteq C}D(S).
$$
The full coefficient in $z_C D$ gives $(-4+8\varepsilon)W=0$.
The coefficient on $C\setminus\{i\}$ gives
$4(W-W_i)-8\varepsilon W_i=0$. Both $-4+8\varepsilon$ and
$4+8\varepsilon$ are nonzero modulo seven. Thus $W=W_i=0$.
Every $W_i$ is the sum of four entries in $\{0,4\}$, so all
entries vanish. By (1), $D=0$ on the active cube.

Every pair coefficient therefore vanishes there. By Case I, all rows
with at most two active inputs and no inactive inputs are one,
since the exceptional three-bit row has nonzero pair coefficients.
Flipping $C+T$ covers the remaining active inputs. The translations
lifting inactive singletons now give $R=1$ everywhere.

## 5. Case II

Suppose the empty row has pair $E_0$, and the singleton rows have
pairs $E_i$. This requires $c\ge4$ by the $B$-degree bound. For
any pair $\{i,j\}\subseteq A$ the affine formula for $\lambda$
gives $\lambda/3$ represented by
$$
 m=\mathbf{1}_{E_i}+\mathbf{1}_{E_j}-\mathbf{1}_{E_0}.
$$
Its entries lie in $\{-1,0,1,2\}$ and their sum is two. Since
the mean is one modulo three, Case II of the finite check shows
that $m$ has no negative entries. Thus each endpoint of $E_0$ can
be absent from at most one singleton pair $E_i$.

Let $P=\{i\in C:E_i\ne E_0\}$, so $k=|P|\le2$. For $D=D_{E_0}$
and $S\subseteq C$ of size at most two we obtain
$$
 D(S)=3\,\mathbf1_{S\cap P=\varnothing}.                         \tag{2}
$$
Indeed, on a pair row the coefficient equals three precisely for
$m=\mathbf{1}_{E_0}$, which requires $E_i=E_j=E_0$.

The sign in (1) is positive for this $D$. For any inactive $i$
choose $T_i\subseteq B$ with $\{i\}+T_i\in K$. The singleton row
is the translation by $T_i$ of the empty row $1+3x_{E_0}$. It is one
at the empty $B$ input and at every singleton, so $T_i$ misses both
endpoints of $E_0$. Adding all these translations to $X\in K$ gives
$C+T\in K$ with $T$ containing both endpoints.

If $c=4$ and $P$ is nonempty, choose a two-set containing $P$.
Equation (2) gives different values there and on its complement.
If $P$ is empty, $D$ is constant three, contradicting the degree
bound in (1). For $c=5$, pair complementary sets in the full
coefficient of $z_C D$. Dividing by three gives
$$
 \sum_{i=0}^2\binom{5-k}{i}
 \left((-1)^{5-i}2^i+(-1)^i2^{5-i}\right).
$$
For $k=0,1,2$ its residues modulo seven are $1,6,1$, all nonzero.
This contradicts (1) and rules out Case II.

Thus $c\le5$ implies $R=1$, equivalently $w\equiv0\pmod3$ and
$h\equiv p\pmod6$. Interchanging the factors negates $w$ and
preserves $K$, proving the assertion on both sides.
