# A quartic bound for the Boolean weight table

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this unreviewed proof.

Let $F(S)=2^{h(S)}$ on the subsets of a finite set $X$, where
$h(S)$ is an integer in $[0,|S|]$. Assume that $F$ has multilinear
degree at most four in the membership indicators.

**Proposition.** We have $h(S)\le9$ everywhere. Every set with exponent
nine contains a nine-element set $W$ with $F(W)=512$ and
$F(W\setminus\{i\})=256$ for all $i\in W$. At most seven singletons
in $W$ can have value two.

## Proof

Choose an inclusion-minimal $W$ with $F(W)\ge512$, if one exists.
Write $m=|W|\ge9$. Every proper subset has value at most $256$.
On any face with $d$ free coordinates, the average $P(j)$ of $F$
over assignments with exactly $j$ of those coordinates present is a
polynomial of degree at most four in $j$. Indeed each monomial of
degree $r$ in the free coordinates averages to $\binom jr/\binom dr$.

If $m\ge24$, choose 24 free coordinates in $W$, fix the other elements
of $W$ present and all elements outside $W$ absent. The Lagrange weights
for evaluating $P(24)$ from nodes $0,4,12,20,23$ are

$$
\frac1{23},\quad-\frac9{76},\quad\frac5{22},\quad
-\frac34,\quad\frac{7680}{4807}.
$$

The positive weights sum to $71/38<2$. Hence
$F(W)=P(24)\le256\cdot71/38<512$, a contradiction.

For $9\le m\le23$, take all of $W$ free and fix the outside absent.
Set $\ell=\lfloor m/2\rfloor$. Interpolate $P-1$ at $0,1,2,\ell,m-1$
and evaluate at $m$. The term at zero vanishes. The terms at $1,\ell$
are nonpositive. The weights at $2,m-1$ are respectively

$$
A_m=\frac{m(m-1)(m-\ell)}{2(\ell-2)(m-3)},\qquad
B_m=\frac{m(m-\ell)}{(m-3)(m-1-\ell)}.
$$

For the fourteen integers $10\le m\le23$, direct substitution gives
$A_m\le253/15<17$ and $B_m\le25/14$. Thus

$$
F(W)\le1+3A_m+255B_m\le7103/14<512.
$$

Only $m=9$ remains. Necessarily $F(W)=512$. Now $A_9=15$ and
$B_9=15/8$, giving the upper bound $1+45+255\cdot15/8=4193/8$.
If any eight-subset had value below $256$, its value would be at most
$128$. This would reduce the upper bound by at least
$(128/9)(15/8)=80/3$, placing it below $512$. The weight at node $1$
is $-15$. If $p$ singletons in $W$ have value two, the omitted term
at that node is $-15p/9$. Consequently $512\le4193/8-15p/9$ and
$p\le7$.

Every set of value at least $512$ contains such a minimal $W$.
To exclude larger values, suppose $F(T)\ge1024$ and choose $T$
inclusion-minimal with this property. Its size is at least ten and
proper subsets have value at most $512$. The same two interpolation
bounds give $512\cdot71/38<1024$ for size at least 24 and
$1+3\cdot17+511\cdot25/14<1024$ for sizes 10 through 23.
This proves the proposition.

## Consequences

By the [active-coordinate bound](degree-bound.md), $F$ depends on at
most $\lfloor 2^4\cdot4\cdot9^2/10\rfloor=518$ coordinates.
If the quotient $G(S)=2^{|S|}/F(S)$ also has degree at most $|X|-4$,
the [reflection lemma](README.md) gives $h(X)=4$ and

$$
h(X\setminus\{i\})\in
\begin{cases}
\{4\},&h(\{i\})=0,\\
\{3,9\},&h(\{i\})=1 .
\end{cases}
$$

The classification for degree four remains open here.
[limits.py](limits.py) checks the interpolation bounds and the numerical
table in the general degree bound using exact rational arithmetic.
