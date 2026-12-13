# Quintet parity determines the number of red coordinates

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the proof. It has not been peer
reviewed or verified in Lean.

Let $|X|=5+b$ with $b\ge5$. Let $0\le h(S)\le |S|$ be integers and
assume $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear
degrees at most $5$ and $b$, respectively. Write $A$ for the set of red
coordinates, those with $h(\{v\})=1$. The others are blue.

**Theorem.** If $h(S)\equiv |A\cap S|\pmod2$ on every five-set,
then $|A|=5$.

In fact only the pure level-five condition modulo three is needed
from the degree assumptions. Work over $\mathbf F_3$, put
$t=(-1)^h$, $\chi_R(S)=(-1)^{|R\cap S|}$, $p=|A|$ and $m=b-5$.
The function $t$ equals both $F$ and $\chi_XG$ in this field.
Their Walsh supports lie on levels at most and at least five,
respectively. Thus $t$ is a linear combination of $\chi_R$ with
$|R|=5$. Each such character has neighbor sum $m\chi_R$, where a
neighbor flips one coordinate. Evaluating at the empty set gives
$|X|-2p=m$ in the field, so $p=5+3q$ for an integer $q$.

## A singleton identity

Write $\epsilon_v=\chi_A(\{v\})$. For any coordinate $v$,
$$
 \sum_{U\subseteq X\setminus\{v\}} t(U\cup\{v\})z^{|U|}
 =(1-z)^4(1+z)^{b-1}(\epsilon_v-z).
$$
Indeed for $\chi_R$ of level five the last factor is $-1-z$ if
$v\in R$ and $1-z$ otherwise. Linearity gives the formula since
$t(\varnothing)=1$ and $t(\{v\})=\epsilon_v$.
For $\chi_A$ the same expression acquires the additional factor
$$
 \left(\frac{1-z}{1+z}\right)^{3q}
 =\left(\frac{1-z^3}{1+z^3}\right)^q
 =1+qz^3+O(z^6).
$$
The identity holds in formal power series, including negative $q$.
The coefficients at $z^4$ agree by the quintet hypothesis. Therefore
$q(m\epsilon_v-1)=0$ for every $v$. If both colors occur, one of
the two multipliers is nonzero. There is at least one red since
$p\equiv2\pmod3$. If all coordinates are red, $p=10+m$ gives
$m\equiv1\pmod3$ and $\epsilon_v=-1$, again a nonzero multiplier.
Thus $p\equiv5\pmod9$.

## A level-five replacement for the reference sign

Suppose $p\ge14$. Put
$$
 C=\sum_{R\subseteq A,\ |R|=5}\chi_R,\qquad e=t-C .
$$
Since $\chi_R=\prod_{j\in R}(1+x_j)$ modulo three for membership
bits $x_j$, each red monomial of degree $j\le5$ in $C$ has coefficient
$\binom{p-j}{5-j}=1$ in the field. This follows from
$(1+z)^{p-j}=(1+z)^{5-j}(1+z^9)^{(p-5)/9}$.
Consequently, for $r=|S\cap A|$,
$$
 C(S)=\sum_{j=0}^5\binom rj.
$$
This equals $\chi_A(S)$ for $r\le5$, vanishes for $r=6,7,8$,
and equals one for $r=11$. The error $e$ has pure level five and
vanishes at sizes zero, one and five. On each pair $P$ it equals
either zero or $\chi_A(P)$. Call the latter pairs edges.

For $k=|S|$ put $E_j(S)=\sum_{J\subseteq S,\ |J|=j} e(J)$.
We use the [quintet interpolation identities](quintets.md#recovering-lower-ranks)
for $e$. Their derivation needs only its pure level and its three
vanishing layers.

* If $3\nmid m$, the identities give $e(T)=E_2(T)$ on triples
  and $e(Q)=-mE_2(Q)$ on four-sets. On any six-set the alternating
  sum is zero by degree five, so
  $e(S)=(-1+4+6m)E_2(S)=0$. Six reds now give $t(S)=0$, impossible.
* If $3\mid m$, the identities give $e(T)=0$ on triples.
  By [interpolation through size five](layers.md#the-pair-graph),
  $e(S)=-E_2(S)$ at size eight and $e(S)=E_2(S)$ at size eleven.

In the latter case, eight reds must induce a nonzero edge count modulo
three, while eleven reds cannot induce two edges modulo three, since
$t$ never vanishes. Both $\binom82$ and $\binom{11}2$ are one modulo
three. The complement of the edge graph on the reds therefore has
no eight-set with one edge modulo three and no eleven-set with two
edges modulo three. By the [graph lemma](layers.md#a-graph-lemma),
valid on at least thirteen vertices, that complement is empty.

For any blue vertex $v$ and seven reds, let $d$ count its neighbors
among those reds. On this eight-set $C=0$ and $E_2=21-d$.
Thus $d$ cannot be divisible by three. The vertex has at most six
red nonneighbors, hence at least eight red neighbors. A single red
nonneighbor together with six neighbors would violate the restriction.
Every mixed pair is therefore an edge.

At a red singleton the neighbor sum of $e$ is now
$(p-1)-(|X|-p)\equiv1-2\ne0\pmod3$, since $3\mid m$.
This contradicts $me(\{v\})=0$. Hence $p=5$.
