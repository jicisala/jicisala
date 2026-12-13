# A four-point criterion for every quintic integer case

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ be a finite set with $|X|=5+b$, where $b\ge0$. Suppose
$0\le h(S)\le|S|$ is integral and the multilinear degrees of
$F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ are at most five and $b$.
Write $A=\{v:h(\{v\})=1\}$ and $i(S)=|S\cap A|$.

**Theorem.** If $h(S)=i(S)$ whenever $|S|\le4$, then $|A|=5$ and
$h(S)=i(S)$ for every $S$. No values on complements are assumed.

## A bound on red vertices

The following argument works at any first cap $a\ge5$. Suppose
$F$ has degree at most $a$ and $h(S)=|S|$ on red sets of size
at most $a-1$. For every red $a$-set $K$ let $d_K=2^a-F(K)\ge0$.
On any red set $S$,
$$
 F(S)=\sum_{j=0}^a\binom{|S|}j-
             \sum_{K\subseteq S,\ |K|=a}d_K.
$$
Indeed the monomial coefficients below size $a$ are one and
at size $a$ equal $1-d_K$.

On a red $(a+1)$-set the first sum is $2^{a+1}-1$. If all $F(K)$
were divisible by four, this would give $F(S)\equiv3\pmod4$,
impossible. Hence some $d_K\ge2^a-2$. If a red $(a+2)$-set existed,
its $a+2$ one-element deletions would require at least four different
such $K$, since each lies in only two deletions. Consequently
$$
 F(S)\le 2^{a+2}-(a+3)-4(2^a-2)=5-a\le0.
$$
Thus $|A|\le a+1$. This bound uses no condition on $G$.

## A quartic congruence

Return to $a=5$. The [reflection law](../general/README.md) gives
$p=|A|\equiv5\pmod3$ and
$$
 h(S^c)\equiv h(S)+5-2r(S)\pmod6,
$$
where $r(S)$ counts parity-changing deletions. We have $p=2$ or $5$.
Define $R=F+F^c$ and $B(S)=2^{i(S)}+2^{5-i(S)}$. Both have degree
at most four. Indeed complementation cancels the degree-five terms
in $R$. For $B$ the degree is at most two when $p=2$, and when
$p=5$ it is the sum of $2^{i(S)}$ and its complement.

On sets of size at most four, $r(S)=i(S)$ and $h(S)=i(S)$.
Thus $h(S^c)=5-i(S)+6m$ for some integer $m\ge0$. The least
possible exponent is at least one, so
$$
 R(S)\equiv B(S)\pmod{126}.
$$
By multilinear interpolation through rank four this holds everywhere.
At the whole set $R(X)=R(\varnothing)\equiv33\pmod{126}$, excluding
$p=2$ since that would give $B(X)=12$. Hence $p=5$.

Reduce the exponents in $R(S)$ modulo six and compare modulo 63.
A sum of two powers with exponents from zero to five has a unique
residue for each unordered exponent pair. Indeed all such sums
are in $[2,64]$ and binary expansion recovers the pair, including
the case of equal exponents. Thus
$$
 \{h(S)\bmod 6,h(S^c)\bmod 6\}=\{i(S),5-i(S)\}.
$$
When $|S|\le6$, the only possible extra value of $h(S)$ is six,
requiring $i(S)\in\{0,5\}$. Then $h(S^c)\equiv5\pmod6$,
making $R(S)$ even, whereas $B(S)=33$ is odd. So through rank six,
$h(S)$ is exactly $i(S)$ or $5-i(S)$.

## The six-set check

Put $D(S)=F(S)-2^{i(S)}$. Its only possible nonzero monomial
coefficients are at rank five. They equal the values of $D$ there.
Call a five-set swapped when its coefficient is nonzero, and set
$$
 (c_0,c_1,c_2,c_3,c_4,c_5)
 =\big(2^{5-i}-2^i\big)_{i=0}^5=(31,14,4,-4,-14,-31).
$$
For a six-set with $r$ red vertices, let $u,v$ count swapped
deletions of red and blue vertices respectively. When $1\le r\le5$,
$$
 u c_{r-1}+v c_r\in\{0,c_r\}.
$$
For $r=1,2,4,5$ both coefficients have the same sign. If $u>0$
this forces $v=0$ and $u=c_r/c_{r-1}$, which is never an integer.
At $r=3$ the condition says $v-u\in\{0,1\}$.

Any swapped five-set omitting a red vertex can be extended by
such a vertex. Then $u>0$, forcing $r=3$ and $v>0$. But the
resulting swapped blue deletion contains three red vertices and
can itself be extended to a six-set with $r=4$, a contradiction.
The only possible swap left is $A$. This would give $F(X)=1$,
contradicting $h(X)\equiv5\pmod6$ by reflection at the empty set.
All coefficients of $D$ vanish, proving the theorem.
