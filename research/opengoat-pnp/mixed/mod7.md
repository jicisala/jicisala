# A quartic constraint on pairs modulo seven

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the argument. It has not undergone peer review
or formal verification.

Suppose $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear
degrees at most $4,n-4$ on $n$ coordinates. Both exponents are
nonnegative integers. Color a vertex red if its singleton exponent
in $F$ is one, blue otherwise. Let $p$ count the red vertices and
$c_i$ the pairs $e$ with $h(e)=2$ and $i$ red vertices.

**Proposition.** Without any hypothesis on the pair values,
$$
 2(c_0-2c_1+3c_2)\equiv 5p^2+4p-4\pmod7.
$$
In particular for $p=1$, one has $c_0+5c_1\equiv6\pmod7$.

It suffices to prove the result when $n\ge8$. One may add blue
coordinates, multiplying $G$ by their factors $1+x_j$. This leaves
$p$ and all three counts unchanged.

## The two roots

The rank polynomial of any degree-$d$ table is divisible by
$(1+z)^{n-d}$ since a monomial of size $j$ contributes
$z^j(1+z)^{n-j}$. Work modulo seven and write
$U(z)=\sum_S G(S)z^{|S|}$. Since $F^3=1$ pointwise, $U(z)$ is
the rank polynomial of $F^2$ evaluated at $2z$. The degree bounds
on $G,F^2$ and the distinct roots give
$$
 U(z)=(1+z)^4(1+2z)^{n-8}Q(z),\qquad \deg Q\le4.
$$
Write $m=n-8$ and $q_j=[z^j]Q$. By
[reflection](../general/README.md) and the
[height bound](eight.md), $h(X)=4$ and
$h(X\setminus\{v\})=4-h(\{v\})$ for every vertex $v$.
The constant, linear, leading and next-to-leading coefficients of
$U$ are $1,2n-p,2^{n-4},2^{n-5}(n+p)$, respectively. Thus
$$
 q_0=1,\quad q_1=12-p,\quad q_4=16,\quad q_3=8p.
$$
At a pair write $x=h(e)$, $y=h(e^c)$, and let $r$ be the number of
deletions changing exponent parity. Then $y\equiv x+4-2r\pmod6$.
Subtract $2^{-m}[z^{n-2}]U$ from $[z^2]U$, eliminating $q_2$.
The result is
$$
\begin{aligned}
 \sum_e 2^{2-x}(1-4^r)
 &= (2m+4)(12-p)+6+8m+4\binom m2\\
 &\quad -(4+m/2)8p-16\left(6+2m+\tfrac14\binom m2\right)\\
 &= -6np+12p-42 .
\end{aligned}
$$
Here $2^{6-y}=2^{2-x}4^r$ modulo seven.

## The cubic

The antisymmetric cubic $R=(F-F^c)/3$ has constant $-5$ and
linear coefficients three at red vertices and zero at blue ones.
Its quadratic coefficients are $\rho_e=(2^x-2^y)/3+5-3i$.
Comparing quadratic coefficients in $R^c=-R$ gives
$\sum_{T\supset e,\ |T|=3}\rho_T=-2\rho_e$. Thus
$5=R(X)=-5+3p+\frac13\sum_e\rho_e$ and $\sum_e\rho_e=30-9p$.

For even $x$ use $r=i$, and for odd $x$ use $r=2-i$. Direct
substitution gives $2^{2-x}(1-4^r)-\rho_e$ modulo seven as

| Red vertices $i$ | $x=0$ | $x=1$ | $x=2$ |
|---:|---:|---:|---:|
|0|0|0|1|
|1|1|1|−1|
|2|−3|−3|0|

Summing this table gives
$$
 p(n-p)-3\binom p2+c_0-2c_1+3c_2
 \equiv -6np+12p-42-(30-9p)\pmod7.
$$
Rearrangement yields the proposition.

## Consequence for any quintic

More generally, suppose the degrees are at most $a,n-a$ and $n\ge2a$.
The same two-root calculation gives
$$
 U(z)\equiv(1+z)^a(1+2z)^{n-2a}Q(z),\qquad\deg Q\le a
 \pmod7.
$$
At $a=5$ the counts at ranks $0,1,2,n-2,n-1,n$ therefore determine
every rank sum of $G$ modulo seven. Indeed, the first three sums
determine $q_0,q_1,q_2$ by triangular substitution from the low end.
The last three determine $q_5,q_4,q_3$ from the high end, where the
factor has invertible leading coefficient $2^{n-10}$. No assumption
on the number of red vertices is required.

In particular, if a fixed split of sizes $5,n-5$ agrees with the
given table at the two ends through pairs and complements of pairs,
the rank sums of $G$ agree with those of the split modulo seven in
every rank. This comparison also holds when $n<10$, by padding both
tables with fresh blue coordinates and cancelling the common factor
$(1+2z)^{10-n}$ afterward. In the padded tables, agreement through
the two ends persists because deleting at most two coordinates
deletes at most two old ones.
