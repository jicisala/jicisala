# A height-eight bound for quartic Boolean power tables

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the proof and the accompanying arithmetic check.
This research note has not been peer reviewed or verified in Lean.

Let $X$ be a finite set and let $F(S)=2^{h(S)}$ on its subsets, with
$h(S)$ an integer between zero and $|S|$. Assume the real multilinear
degree of $F$ in membership indicators is at most four.

**Theorem.** We have $h(S)\le 8$ for every $S$. No condition on the
quotient $2^{|S|}/F(S)$ is needed.

By the [earlier quartic bound](../general/quartic.md), it suffices
to exclude a set $W$ of nine elements with $F(W)=512$ and
$F(W\setminus\{i\})=256$ for every $i\in W$. Restrict the other
coordinates to zero. The rest of the proof takes place on $W$ alone.

## 1. Counting from both ends

Write $z(S)=F(S)-1$. Use $p,q,K,Z$ for the sums of $z$ on ranks
one through four respectively. A subscript $i$ or $e$ restricts the
sum to sets containing that vertex or pair. In particular $p_i$ is
zero or one and $q_e$ is zero, one or three. For the pairs of $W$ put

$$
a_e=128-F(W\setminus e),\qquad A=\sum_e a_e,\qquad
M_i=\sum_{e\ni i}a_e.
$$

The allowed costs $a_e$ are $0,64,96,112,120,124,126,127$. On the
nine-cube we obtain

$$
\begin{aligned}
A&=762+5p-q,\\
K&=-260-15p+5q, &Z&=-789-40p+10q. \tag{1}
\end{aligned}
$$

Deleting a vertex $i$ gives

$$
\begin{aligned}
K-K_i&=-4-10(p-p_i)+4(q-q_i)-M_i,\\
Z-Z_i&=239-20(p-p_i)+6(q-q_i)-4M_i. \tag{2}
\end{aligned}
$$

For a pair $e=\{i,j\}$ we have

$$
 Z_e=378-A+M_i+M_j-a_e+3K_e-6q_e. \tag{3}
$$

Here are the interpolation details. For $m$ free bits the rank sums
of $z$ divided by $\binom{m}{k}$ are a polynomial of degree at most
four in $k$, since a monomial on $d$ free bits has mean
$\binom{k}{d}/\binom{m}{d}$. These are the multipliers for recovering
the indicated rank **sum** from the five listed rank sums, in order.

| Free bits | Input ranks | Target | Multipliers |
|---:|---|---:|---|
| 9 | 0,1,2,8,9 | 7 | 15, −5, 1, 5, −15 |
| 9 | 0,1,2,8,9 | 3 | 35, −15, 5, 1, −5 |
| 9 | 0,1,2,8,9 | 4 | 105, −40, 10, 5, −24 |
| 8 | 0,1,2,7,8 | 3 | 20, −10, 4, 1, −4 |
| 8 | 0,1,2,7,8 | 4 | 45, −20, 6, 4, −15 |
| 7 | 0,1,5,6,7 | 2 | −6, 3, 1, −3, 6 |

In the first three lines the input sums are $0,p,q,9\cdot255,511$
and the rank-seven sum is $36\cdot127-A$. For eight free bits fix $i$
absent. The last two inputs are $8\cdot127-M_i,255$. For seven free
bits fix both endpoints of $e$ present. The inputs are

$$
 q_e,\quad K_e,\quad 21\cdot127-A+M_i+M_j-a_e,
 \quad 7\cdot255,\quad 511.
$$

This proves (1)–(3).

## 2. A five-vertex inequality

For any $L\subset W$ of size five let $H=W\setminus L$ and put

$$
 M(L)=\sum_{i\in L}M_i,\quad I(L)=\sum_{e\subset L}a_e,\quad
 p_L=\sum_{i\in L}p_i,\quad Q_L=\sum_{i\in L}q_i,\quad
 q_{LL}=\sum_{e\subset L}q_e .
$$

In this section use $K^{(b)}$ and $Z^{(b)}$ for the sums on ranks
three and four over sets with exactly $b$ members in $L$. We claim

$$
 \boxed{3M(L)-I(L)\ge 1835+20p.} \tag{4}
$$

Sum (3) over the ten pairs in $L$. The left side is
$\sum_b\binom b2 Z^{(b)}$ and the right side is

$$
 10(378-A)+4M(L)-I(L)+3\sum_b\binom b2 K^{(b)}-6q_{LL}.
$$

For either of the two sums with multipliers $\binom b2$, first use
$b-1$ instead, giving the sum of the vertex incidences in $L$ minus
the rank total. The corrections are $+1$ at $b=0,3$ and $+3$ at
$b=4$. Also, the coefficient of the monomial on $L$ vanishes, so

$$
 K^{(3)}=Z^{(4)}+q_{LL}-p_L-z(L).
$$

Thus $3Z^{(4)}$ cancels. Substituting (1) and (2) leaves

$$
 Z^{(0)}+Z^{(3)}+3z(L)
 =3M(L)-I(L)-2549-20p-13p_L
 +6Q_L-3q_{LL}+3K^{(0)} .
$$

The left side is nonnegative. We have $K^{(0)}\le 4\cdot7$.
Also $6Q_L-3q_{LL}$ counts internal pairs with weight nine and
crossing pairs with weight six. It is at most
$9\cdot 10\cdot3+6\cdot20\cdot3=630$. This proves (4).

## 3. The graph of positive costs

Join the two endpoints of every positive-cost pair. Since $q\le108$,
(1) gives $A\ge654$. Equations (1) and (2), using $Z_i\ge0$,
$q_i\le24$ and $Z-Z_i\ge0$, $q-q_i\le84$, give

$$
 113\le A-541\le M_i\le\left\lfloor(239+6\cdot84)/4\right\rfloor=185.
$$

Every vertex has degree one or two. No two edges of cost greater
than 64 can meet. An isolated edge $e=\{i,j\}$ would give
$M_i=M_j=a_e$. Equation (3) would yield
$Z_e\le378-654+127+3\cdot7\cdot7=-2$, impossible.

First suppose all degrees are two. There are nine edges, and edges
of cost greater than 64 form a matching. As nine is odd, some
vertex has $M_i=128$. Thus $A\le669$. Every cost is at most 120
since each edge has another edge at its endpoint. If at most one
edge cost more than 64, the total would be at most $8\cdot64+120=632$.
If at least three did, the total would be at least $9\cdot64+3\cdot32=672$.
Exactly two do. Take for $L$ the five vertices avoiding these two edges.
Then $M(L)=640$. At most four edges cross to the other vertices, which
each use one incidence on a higher-cost edge. Thus at least three
edges lie inside $L$, and $3M(L)-I(L)\le1920-192=1728$, contrary
to (4).

There remain $2r\ge2$ vertices of degree one. Each has a single
cost at least 113 and is adjacent to a vertex of degree two.
Consequently its cost is exactly 120, and its neighbor has $M_i=184$.
All these neighbors are distinct. For each such neighbor (2) gives

$$
 0\le239-20(p-p_i)+6(q-q_i)-736.
$$

This forces $p-p_i=0$ and $q-q_i\ge83$. The 28 pairs avoiding $i$
have $q_e\in\{0,1,3\}$, so their total must be 84. Taking two
distinct neighbors now gives $p=0$ and $q\ge105$, since only the
pair of those neighbors could contribute less than three. Thus
$654\le A\le657$. There are $9-r$ edges, at least $2r$ of cost
120, giving $A\ge64(9-r)+2r\cdot56=576+48r$. Hence $r=1$.
Two edges cost 120. The other six start at 64 each, and the
additional cost must be between 30 and 33. Thus one of them costs
96 and five cost 64.

Take $L$ to consist of the two degree-one vertices and the three
vertices avoiding all three higher-cost edges. We get
$M(L)=2\cdot120+3\cdot128=624$. Each vertex outside $L$ has at
most one incident 64-cost edge. Hence the three vertices of cost
sum 128, with six such incidences altogether, give at least one
edge inside $L$. Now $3M(L)-I(L)\le1872-64=1808$, again
contradicting (4). This excludes $W$ and proves the theorem.

## Reproduction

The proof above is self-contained after the earlier corner reduction.
The optional [arithmetic check](eight.py) uses only Python integer
operations. It checks the interpolation rows on the monomial basis,
the resulting identities as affine forms, and the numerical inequalities.
