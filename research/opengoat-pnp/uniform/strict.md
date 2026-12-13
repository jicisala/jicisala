# Removing inactive coordinates from the radius bound

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the notation and proof of the [covering-radius theorem](cover.md). Call a
coordinate in $A$ inactive when its label in $V_1^*$ belongs to the
linear span of the labels in $B$, and let $A'$ denote the remaining
coordinates in $A$. Define $B'$ symmetrically.

**Claim.** A nonstandard pair with character parity must have
$|A'|,|B'|\ge2L$. For $L\ge6$ both inequalities are strict.

Indeed, $C=\pi_AK_1$ contains the singleton of every inactive
coordinate, since a relation expressing its label can be completed
using only $B$ coordinates. It also contains the full set $A$ and hence
$A'$. Thus $\rho(C)\le\lfloor|A'|/2\rfloor$, proving the first bound.

Suppose $L\ge6$ and $|A'|=2L$. Keep $Z=2^L$, $Q'=(Z^2+Z+1)/3$,
$R=F/F_0=Z^w$ modulo $Q'$. We have $Q'>Z(L+2)$, since
$2^L>3(L+2)$ for $L\ge6$. Also $Z-1$ and $Z^2-1$ are units modulo
$Q'$: the gcd with $Z^2+Z+1$ divides three and $3\nmid Q'$.
By the radius argument the $B$-degree of $R$ is at most $L$.

## 1. Rows with fewer than L active inputs

Fix any $L$-set $J\subseteq B$ and write $P$ for the coefficient of
$x_J$ in $R$, divided by $Z-1$. It is a unit multiple of the partial
Walsh coefficient at $J$ since the degree in $B$ is at most $L$.
On an input $S\subseteq A'$ of size less than $L$, the row of $R$ is
one on $B$-inputs smaller than $L$. At $J$ it is either one or $Z$ by
the bounds on $h-p$. Hence $P(S)\in\{0,1\}$.

The tensor basis in the radius proof shows that each surviving
orientation index $\omega$ uses exactly $L$ of the second factors on
$A'$. In fact $|\omega+U|\le a-L$ for every $U\in C$. Choose $U$
making all inactive positions belong to $\omega+U$, then also use
$U+A'$. These inequalities force equality on the active positions.

On values at a bit ordered as zero, one, the matrix
$$
 T=\frac13\begin{pmatrix}5&-4\\4&-5\end{pmatrix}
$$
has eigenvalues $1,-1$ on the respective basis functions $1/z_i$ and
$1/z'_i$. Thus the sum of the $2L$ individual operators on $A'$
annihilates $P$. At $S\subseteq A'$ this says
$$
 \sum_{i\in A'\setminus S}P(S\cup\{i\})
 =\frac52(L-|S|)P(S)+\sum_{i\in S}P(S\setminus\{i\})\pmod{Q'}.
$$
At the empty set the right side would be $5L/2>2L$ if $P$ were one,
impossible as both sides are nonnegative integers below $Q'$.
Thus $P(\varnothing)=0$. Inductively, sums of at most $2L$ zero-one
values vanishing modulo $Q'$ force $P(S)=0$ through size $L-1$.
As this works for all $J$, each such row of $R$ is identically one
by its degree cap and values through size $L$ in $B$.

## 2. Rows with exactly L active inputs

Fix $I\subseteq A'$ of size $L$. As functions of the $B$ inputs let
$P_+,P_-$ indicate the respective residues $+1,-1$ of $w$ modulo three
on this row. On rows of smaller active size both indicators vanished.
The indicator $P_+$ is zero for $B$-inputs smaller than $L$ by
$-L\le h-p<L$. On the fixed row
$$
 (R-1)/(Z^2-1)=P_- - ZP_+\pmod{Q'}.
$$

We claim $P_+$ has integer degree at most $L$. For $Y\subseteq B$ let
$P_0(Y)$ count the $L$-subsets of $Y$ where $P_+$ equals one.
Suppose $Y$ is inclusion-minimal with $P_+(Y)\ne P_0(Y)$.
Then $|Y|\ge L+1$. The complements in $Y$ of the counted sets are
nonempty and pairwise disjoint, as two counted sets cannot lie
together in a proper subset. Equivalently, each element of any fixed
$(L+1)$-subset of $Y$ can be omitted by at most one counted set, and
each counted set omits at least one of these elements. Thus
$P_0(Y)\le L+1$.

Take an $(L+1)$-face with top $Y$ and let $\Delta$ denote its full
alternating sum, with positive top sign. Since $P_0$ has degree at
most $L$, we have $\Delta P_+=P_+(Y)-P_0(Y)$, nonzero of magnitude at
most $L+1$. Also $|\Delta P_-|\le2^L=Z$. The degree of $R$ gives
$\Delta P_-=Z\Delta P_+$ modulo $Q'$ and hence exactly, by the bound
on $Q'$. This requires $|\Delta P_-|=Z$. Then $P_-$ is one on an
entire parity class and zero on the other. The disjoint indicator
$P_+$ could only have an alternating sum of the opposite sign or zero.
This is impossible, so $P_+=P_0$ everywhere. Now $P_-$ also has
integer degree at most $L$, since every alternating sum on an
$(L+1)$-face is zero modulo $Q'$ and of magnitude at most $Z$.

For every $B$-frequency of size less than $L$, its partial coefficient
in $w\bmod3$ as a function of the $A$ inputs has degree less than $L$
by balance. After setting inactive $A$ inputs to zero, it vanishes
through size $L-1$ by Section 1, hence identically. On row $I$,
$w\bmod3=P_+-P_-$ therefore has only level $L$. This level is even,
so complementation in $B$ preserves the three residues. In particular
$P_+(B)=P_+(\varnothing)=0$. The count formula gives $P_+=0$ everywhere.

## 3. Eliminating the negative indicator

Write $G_0=2^{|Y|}$ for $Y\subseteq B$. On row $I$ we have
$G-G_0=(Z-1)G_0 P_-$ modulo $Q'$, and the left side is zero on all
proper subrows. The expression on the right is therefore the
coefficient of $x_I$ in $G-G_0$, of $B$-degree at most $b-L$.

In the variables $t_i=1/(1+x_i)=1-x_i/2$ on $B$, $P_-$ has degree
at most $L$. Multiplying a monomial $t_J$ by $G_0$ gives the product
of $1+x_i$ outside $J$, with distinct leading monomials. Thus all
terms in $P_-$ have exactly degree $L$ modulo $Q'$. Complementation
preserves $P_-$ and sends $t_i$ to $3/2-t_i$. Comparing coefficients
of $t_R$ for $|R|<L$ shows that the sum of coefficients of all
$L$-sets containing $R$ vanishes, since $3/2$ is a unit. Substituting
$t_i=1-x_i/2$ gives zero coefficients through degree $L-1$ in $x$.
Thus the zero-one values of $P_-$ vanish exactly below size $L$.
Its integer degree is at most $L$, so its highest coefficients are
nonnegative indicators. Their sum is $P_-(B)=P_-(\varnothing)=0$.
This proves the entire row is standard modulo $Q'$.

## 4. Conclusion

All partial Walsh coefficients of $R$ on $B$-frequencies of size $L$
now vanish for active $A$ inputs of size at most $L$ and inactive
inputs zero. Each coefficient changes at most by a sign under any flip
in $C$. Using the inactive singleton flips and the flip of $A'$ gives
vanishing on all inputs. Thus $R$ has $B$-degree at most $L-1$.
The last section of the covering-radius proof yields a contradiction.
Exchanging the sides proves the other strict bound.
