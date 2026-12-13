# A parity obstruction with two red vertices

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $|X|=11$, $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$, where
$h(S)$ is integral and $0\le h(S)\le |S|$. Suppose the multilinear
degrees are at most five and six, respectively. Write
$A=\{i:h(\{i\})=1\}$, $B=X\setminus A$.

**Theorem.** If $|A|=2$, at least ten pairs and triples in total
satisfy $h(S)\not\equiv |S\cap A|\pmod 2$. If $h(A)$ is odd, at
least twelve do. No bound on the complementary exponents is needed.

## A distance-three identity

Put $t(S)=(-1)^{h(S)}$. The [reflection argument](../general/README.md)
gives that the Walsh expansion of $t$ modulo three has only level
five. Indeed, $t$ is congruent to $F$ and to $(-1)^{|S|}G$,
whose levels are at most five and at least five respectively.

For **any** fixed pair $P\subset X$ and any $S$, we have
$$
 \sum_{\substack{T\subseteq X\setminus P\\ |T|=3}}
 t(S\triangle T)\equiv t(S\triangle P)\pmod3.
$$
For a character at frequency $I$ of size five, write
$j=|I\setminus P|\in\{3,4,5\}$. The multiplier on the left is the
coefficient of $z^3$ in $(1-z)^j(1+z)^{9-j}$, giving residues
$1,-1,1$ in order. These equal $(-1)^{5-j}$ as required.

Now $|A|=2$. Write $D(S)=1$ if $h(S)$ has the wrong parity and
zero otherwise. Let $e=D(A)$, and denote by $w$ the number of
wrong triples entirely in $B$. Set $S=\varnothing$ and $P=A$.
Since $\binom93=84$, the identity gives
$$
 w\equiv84-2w\equiv(-1)^e\equiv1+e\pmod3.                 \tag{1}
$$

## Counting the other wrong parities

The full neighbor sum multiplies every level-five character by
$11-2\cdot5=1$. Substitute
$t(S)=(-1)^{|S\cap A|}(1-2D(S))$. As $|B|-|A|=7\equiv1\pmod3$,
this gives
$$
 \sum_{i\in B} D(S\triangle\{i\})-
 \sum_{i\in A} D(S\triangle\{i\})\equiv D(S)\pmod3.        \tag{2}
$$

Let $H$ be the graph of wrong blue pairs, with $h_2$ edges.
For $a\in A$ let $m_a$ count wrong pairs with red vertex $a$.
Write $m=\sum_a m_a$. Let $u$ count wrong triples containing both
red vertices, and let $v_a$ count wrong triples with sole red
vertex $a$, with $v=\sum_a v_a$.

At a red singleton (2) gives $m_a\equiv e$. At a blue singleton
its degree in $H$ is congruent to its number of wrong mixed pairs.
Summing yields $h_2\equiv e$. At $A$ we get $u\equiv e$.
For a fixed red $a$, sum (2) over the nine mixed pairs containing
$a$. This gives $2v_a-u\equiv m_a$, hence $v_a\equiv e$.
At a blue pair $P$ write $w_P,v_P$ for the numbers of wrong
triples containing it with zero and one red vertex respectively.
Then
$$
 w_P-v_P\equiv\mathbf 1_{P\in H}\pmod3,\qquad 0\le v_P\le2. \tag{3}
$$

The number under study is $N=e+h_2+m+u+v+w$.

## The small possibilities

If $e=1$, the minima of the six summands are $1,1,2,1,2,2$,
and every increase is a multiple of three. At these minima,
$w_P\le2$ for each $P$. Equation (3) implies
$v_P\ge w_P-\mathbf1_{P\in H}$. This would give
$v\ge3w-h_2=5$, impossible. Thus $N\ge12$.

Suppose $e=0$. Then $N\equiv1\pmod3$. Assume $N\le7$.

* If $H$ is nonempty, $h_2+m\ge6$. Indeed three edges and no
  mixed errors would force all positive graph degrees divisible
  by three, requiring at least four vertices of degree at least
  three. Hence $w=1$ and $u=v=0$. By (3), $H$ consists of the
  three edges of that one triple. Its three vertices have degree
  two, so each has two wrong mixed pairs. This gives $m=6$,
  impossible.
* If $H$ is empty, all mixed pairs have correct parity because
  each blue vertex has at most two mixed pairs. If $v=0$,
  every pair used by a wrong blue triple lies in at least three
  such triples by (3). There are at least five participating
  vertices. Each has at least four partners, hence lies in at
  least six triples. This gives $w\ge10$.
* It remains that $H$ is empty and $v\ge3$, so $w=1$ or $4$.
  For $w=1$, (3) gives exactly one wrong mixed triple on each
  edge of the single blue triangle, and none elsewhere. Color
  each edge by the red vertex of that triple. At a blue vertex
  of the triangle, (2) on the two mixed pairs says the two
  color degrees are congruent modulo three. They sum to two,
  so both equal one. This would properly edge-color a triangle
  with two colors.
  For $w=4$ we must have $v=3$. Then $\sum_P(w_P-v_P)=9$.
  By (3) each difference is zero or three. Three blue pairs
  must each lie in at least three of the four triples. They
  account for at least nine unordered pairs of distinct
  triples, since two distinct triples share at most one pair.
  Only six unordered pairs are available.

This contradiction proves $N\ge10$.
