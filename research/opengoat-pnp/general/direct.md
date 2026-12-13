# A direct proof for cubic divisors of the Boolean weight table

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed the proof. This note has not undergone peer review or formal verification.

**Theorem.** Let $X$ have $n\ge3$ elements. Let $F,G$ be positive
integer functions on its subsets. Suppose

$$
 F(S)G(S)=2^{|S|},\qquad \deg F\le3,\qquad \deg G\le n-3,
$$

where degree refers to multilinear polynomials in the membership
indicators $x_i$. Then there is a three-element set $A\subseteq X$
such that

$$
 F(S)=2^{|S\cap A|},\qquad G(S)=2^{|S\setminus A|}.
$$

We give an elementary proof in every dimension. The two preliminary
estimates are included for completeness. The main step uses the
quadratic polynomial $F(S)+F(X\setminus S)$.

## 1. An upper bound and a reflection formula

Write $F(S)=2^{h(S)}$, where $0\le h(S)\le |S|$, and put
$\bar S=X\setminus S$. First we show that $h(S)\le6$ everywhere.
Otherwise let $W$ be inclusion-minimal with $h(W)\ge7$ and put
$m=|W|\ge7$. The average $P(j)$ of $F$ over $j$-subsets of $W$ is
a polynomial in $j$ of degree at most three, since a monomial on $d$
coordinates of $W$ averages to $\binom jd/\binom md$.

Put $l=\lfloor(m-1)/2\rfloor$. Interpolate $P-1$ at $0,1,l,m-1$
and evaluate at $m$. The term from zero vanishes. The coefficient
at $l$ is negative and $P(l)\ge1$. Since $P(1)\le2$ and $P(m-1)\le64$,
the two remaining terms give

$$
 P(m)\le 1+\frac{m(m-l)}{(l-1)(m-2)}
          +63\,\frac{m(m-l)}{(m-2)(m-1-l)}
 \le 1+\frac72+63\cdot\frac{28}{15}<128.
$$

Here $m/(m-2)\le7/5$, $(m-l)/(l-1)\le5/2$ and $m-1-l\ge3$.
This contradicts $F(W)\ge128$.

We next establish

$$
h(\bar S)\equiv h(S)+3-2r(S)\pmod6,                         \tag{1}
$$

where $r(S)$ counts $i\in S$ such that $h(S\setminus\{i\})$ and
$h(S)$ have opposite parity.

Let $\chi_I(S)=(-1)^{|I\cap S|}$ and $\chi_i=\chi_{\{i\}}$.
The characters form an orthogonal basis, since a nonconstant
character sums to zero and products correspond to symmetric
difference. Their expansion coefficients have denominators dividing
$2^n$, so reduction modulo $3$ and $9$ is valid. The level of $\chi_I$
is $|I|$. By $x_i=(1-\chi_i)/2$, degree at most $d$ means support
on levels at most $d$. Complementation acts by $(-1)^{|I|}$.

Write $t=(-1)^h$, $k(S)=|S|$ and $H=\chi_XG$. Then
$F=t(-2)^h$ has levels at most three and $H=t(-2)^{k-h}$ has levels
at least three. Modulo $3$ both equal $t$, so $t$ modulo $3$ is
supported at level three. In particular $t(\bar S)=-t(S)$ exactly,
since the signs $1,-1$ are distinct modulo $3$. Let $d(S)$ count all
coordinates whose flip changes $t$. Summing over the neighbors of $S$
multiplies each level-three character by $n-6$, so
$(n-2d(S))t(S)\equiv(n-6)t(S)\pmod3$ and $d(S)\equiv3\pmod3$.

Let $P$ now denote projection onto levels zero and two. Then $Pt=0$
by the exact complement relation, and
$F(S)+F(\bar S)=2P(F+H)(S)$. Use $(-2)^j\equiv1-3j\pmod9$
on both sides and divide by $-3$. This gives

$$
t(S)(h(S)-h(\bar S))\equiv2P(kt)(S)\pmod3 .
$$

Since $2k=n-\sum_i\chi_i$, only the downward steps from level three
contribute to the right side modulo $3$. The half-difference with
the flip at $i$ selects exactly those characters containing $i$.
Hence

$$
2P(kt)(S)\equiv
-\sum_i \chi_i(S)\frac{t(S)-t(S\triangle\{i\})}{2}
= t(S)\bigl(2r(S)-d(S)\bigr)\pmod3.
$$

This proves (1) modulo $3$. The complement relation for $t$ proves
it modulo $2$.

## 2. The quadratic coefficients

Set $A=\{i:h(\{i\})=1\}$, $B=X\setminus A$ and $p=|A|$.
Since $p=d(\varnothing)$, we have $p\equiv0\pmod3$.
By (1) and $0\le h\le6$, we have $h(X)=3$ and
$h(X\setminus\{i\})=3-h(\{i\})$.

The function $R(S)=F(S)+F(\bar S)$ has degree at most two because
the cubic terms cancel. Its values at the empty set and singletons
give the expansion

$$
 R(S)=9-3|S\cap A|+3\sum_{\{i,j\}\subseteq S}w_{ij}.
$$

The symmetry $R(S)=R(\bar S)$ implies

$$
 \sum_{j\ne i}w_{ij}=2\,\mathbf{1}_{i\in A}.                   \tag{2}
$$

Indeed, compare the linear coefficients after replacing each $x_i$
by $1-x_i$.

Here is the complete list of pair possibilities. In the table,
$s=|\{i,j\}\cap A|$, $u=h(\{i,j\})$ and $v=h(X\setminus\{i,j\})$.
For a pair, $r=s$ when $u$ is even and $r=2-s$ when $u$ is odd.
Thus (1) gives the listed $v$ in $[0,6]$, and
$3w_{ij}=2^u+2^v-9+3s$.

| pair | $u$ | $v$ | $w_{ij}$ |
|---|---:|---:|---:|
| $BB$ | 0 | 3 | 0 |
| $BB$ | 1 | 0 or 6 | $-2$ or $19$ |
| $BB$ | 2 | 5 | 9 |
| $AB$ | 0 | 1 | $-1$ |
| $AB$ | 1 | 2 | 0 |
| $AB$ | 2 | 3 | 2 |
| $AA$ | 0 | 5 | 10 |
| $AA$ | 1 | 4 | 5 |
| $AA$ | 2 | 1 | 1 |

Fix $i\in A$. There cannot be distinct $j,k\in B$ with
$w_{ij}=w_{ik}=-1$. Otherwise $R(\{i,j,k\})=3w_{jk}$ is
nonpositive or one of $27,57$. The latter numbers each have more
than two ones in binary, so neither is a sum of two powers of two.

Consequently the row of $i$ has at most one negative entry and each
of its $p-1$ entries inside $A$ is at least one. By (2),
$2\ge p-1-1$. Thus $p$ is either zero or three. When $p=3$,
even one $AA$ weight above one would force the corresponding row
sum to be at least $5+1-1>2$. All $AA$ weights are therefore one.
The $AB$ entries in each such row must sum to zero. They belong to
$\{-1,0,2\}$ with at most one negative entry, so all are zero.

Now every row inside $B$ sums to zero. If there is a positive $BB$
entry, its weight is at least nine, so one endpoint must have at
least five neighbors of weight $-2$. Any two of these neighbors
must be joined by a positive weight, since otherwise $R$ on their
triple with the endpoint would be at most $9-12<0$. Three of the
neighbors therefore form a triple with $R\ge9+3\cdot27=90$.
This is impossible because $F$ is at most eight on triples and
at most $64$ everywhere. Thus all $BB$ weights are zero by (2).

## 3. The cubic coefficients

Put $F_0(S)=2^{|S\cap A|}$ and $D=F-F_0$. The pair table and the
weights just found show that $F$ agrees with $F_0$ through size two.
As $p\le3$, the polynomial $D$ therefore has only cubic terms,

$$
 D(S)=\sum_{\substack{T\subseteq S\\ |T|=3}}d_T .
$$

Writing $s=|S\cap A|$, the quadratic formula now gives

$$
 R(S)=9-3s+3\binom s2=2^s+2^{3-s}\quad(0\le s\le3).
$$

These are two distinct powers of two, so binary expansion determines
their unordered pair. Hence $F(S)$ is either $2^s$ or $2^{3-s}$.
Also $D(S)+D(\bar S)$ is constant, equal to zero when $p=3$ and
seven when $p=0$. Comparing its quadratic coefficients gives

$$
 \sum_{T\supseteq\{i,j\},\ |T|=3}d_T=0
 \qquad(i\ne j).
$$

On a triple $T$, $d_T=D(T)$ equals zero or $2^{3-s}-2^s$ with
$s=|T\cap A|$. For each $BB$ pair all summands in the last identity
are nonnegative. For each $AA$ pair all are nonpositive. Every
triple contains a pair of one of these two types, so all $d_T$
vanish. Thus $F=F_0$, and $F(X)=8$ forces $p=3$. The product
identity gives the formula for $G$.
