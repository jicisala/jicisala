# Testing the split at degree five in arbitrary dimension

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Take $|X|=5+b$, $b\ge5$, and integral $0\le h(S)\le |S|$. Assume the multilinear degrees of $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ are at most five and $b$. Let $A=\{v:h(\{v\})=1\}$, call its elements red and all other elements blue. In this note assume **exactly five reds**. Put $i(S)=|S\cap A|$, $m=b-5$.

**Theorem.** If $h(S)\equiv i(S)\bmod2$ on sets of sizes four and five, then $h(S)=i(S)$ on every input. When $3\nmid m$, agreement on size five alone suffices. Neither assertion assumes anything further on pairs or triples.

## Recovering lower ranks

Work modulo three with $\chi_D(S)=(-1)^{|S\cap D|}$ and $e=(-1)^h-\chi_A$. The first term equals both $F$ and $\chi_X G$ in this field. Its Walsh expansion lies entirely on level five by the two degree bounds. The same holds for $e$ since $|A|=5$. We have $e(S)\in\{0,\chi_A(S)\}$ and $e$ vanishes at sizes zero and one.

For $D$ of size $d\le5$,
$$
 \sum_{U\subseteq X\setminus D}e(D\cup U)z^{|U|}
 =(1-z^2)^{5-d}(1+z)^m\sum_{J\subseteq D}e(J)(-z)^{d-|J|}.
 \tag{1}
$$
Indeed group the coefficients of the characters $\chi_R$ by $I=R\cap D$. By inversion on $D$, the sum in a group is $2^{-d}\sum_{J\subseteq D} e(J)(-1)^{|I\cap J|}$. The weight on the left for this group is $(-1)^{|I|}(1-z)^{5-|I|}(1+z)^{b-d+|I|}$. Extract the common factors in (1). Summing over $I$ gives a factor $2$ for each point in $J$ and $-2z$ for each point in $D\setminus J$.

Assume $e$ vanishes at size five. The coefficients of $z^{5-d}$ in (1) vanish. For pairs $P$, triples $T$ and quartets $Q$ they give
$$
 \left(\binom m3-3m\right)e(P)=0,\qquad
 \left(\binom m2-2\right)e(T)=m\sum_{P\subset T}e(P),\qquad
 me(Q)=\sum_{T\subset Q}e(T).
$$
All indices $P,T,Q$ have these fixed sizes. If $3\nmid m$ the middle multiplier equals $m$ modulo three. Each pair occurs twice in the triple sum on a quartet, so
$$
 e(T)=\sum_{P\subset T}e(P),\qquad e(Q)=-m\sum_{P\subset Q}e(P).
 \tag{2}
$$
If $e$ is zero on pairs it is now zero through size five and hence everywhere by multilinear interpolation. If a pair is exceptional, then $\binom m3\equiv0$, so $m\equiv1,2\bmod9$ by expanding $(1+z)^m$ in characteristic three.

## Graph of exceptional pairs

Continue with $3\nmid m$. Draw an edge at $P$ if $e(P)\ne0$. It contributes $+1$ for equal colors and $-1$ otherwise. Each vertex has congruent numbers of same-color and opposite-color neighbors modulo three, since the sum of $e$ over its neighbors in the cube is $me(\{v\})=0$.

By (2), $e(T)/\chi_A(T)$ is the sum over edges in $T$ of the sign of the omitted vertex, $-1$ for red and $+1$ for blue. It must be zero or one modulo three. This forbids a single edge opposite a red vertex, a two-edge path with both leaves blue, and a triangle with exactly two reds.

* The red graph is complete multipartite. Nonadjacency, including equality, is transitive by the first prohibition.
* The red neighbors of a blue point, if nonempty, form exactly one red part. Two different parts would give a forbidden triangle, and omitting a point of the same part would leave one edge opposite a red.
* The endpoints of any blue edge must together see all reds. Two blues attached to the same part must be adjacent by the path prohibition.

With at least three parts there are no blue edges and at most one blue attached to each part. Any part with an attachment has size divisible by three from the degree condition at the attached blue. Its reds would have same-color degree congruent to two and cross degree one. With no attachments every part has size congruent to two, impossible for at least three parts summing to five.

With two parts there is at most one attachment per part. Each part size equals the same-color degree of reds in the opposite part, hence is zero or one modulo three. The sum five forces both residues one. The sizes are one and four with one attachment each. Choose the singleton red, two other reds, and one blue. For $m\equiv1\bmod3$ take an unattached blue, giving pair sum two. For $m\equiv2\bmod3$ take the blue attached to the singleton, giving pair sum one. Either way (2) gives $e(Q)=1$ while $\chi_A(Q)=-1$, impossible.

This leaves one red part. The set $C$ of blues joined to all reds is a clique of size $c\equiv0\bmod3$ by the red degrees. There are no edges among the other blues. Any other blue touching $C$ must see all of $C$ by the path prohibition, and at most one can do so. If $c>0$, a point in $C$ already has $c-1\equiv5\bmod3$ neighbors within $C$, so it has no other blue neighbor. If $c=0$ there are no edges. Thus a nonempty graph consists exactly of the clique and its edges to the reds.

## Interpolation and the three finite cases

For $k=|S|\ge2$, $u=|S\cap C|$ we have
$$
 e(S)=\phi(k)\left(\binom u2-i(S)u\right),\quad
 \phi(k)=1+\mathbf1_{m\equiv1\bmod3}\binom{k-2}2-\binom{k-2}3.
 \tag{3}
$$
Define the right side to be zero at sizes zero and one. It is of degree at most five. For each edge use its indicator times an elementary symmetric polynomial of degree at most three on the remaining coordinates. The factors at sizes two through five are $1,1,-m,0$ in the field, so interpolation using (2) proves (3).

For $b\ge15$ take eight blue points with $u\equiv2\bmod3$. Use eight from $C$ if $c\ge8$, or two from $C$ and six others when $c=3,6$. Then $\phi(8)=2$ and $e(S)=2$, impossible since $\chi_A(S)=1$. The residues of $m$ leave only $b=6,7$. With $b=6,c=3$, two reds, one attached blue and one unattached blue have pair sum $-2$, so (2) contradicts $\chi_A(Q)=1$.

The last three cases admit a short linear contradiction modulo seven. Take blocks $P=(5,c,b-c)$, and for each composition $s$ let $Z_s$ be the sum of $F$ over sets of that composition. We do not assume $F$ is constant within a block or a composition.

1. For $0\le j\le P$ coordinatewise, $|j|<b$, impose
$$
 \sum_s(-1)^{|s|}\prod_{\ell=1}^3\binom{s_\ell}{j_\ell}Z_s=0.
$$
The multiplier is an elementary symmetric polynomial in each block, of total degree $|j|$. The product with $F$ has degree below $|X|$, giving zero alternating sum.
2. Formula (3) gives the parity at every composition. Compute $r_s$, the number of single deletions that change this parity, counting choices of coordinate. By [reflection](../general/README.md), $h(S^c)\equiv h(S)+5-2r_s\bmod6$. Add $Z_{P-s}=2^{5-2r_s} Z_s$ modulo seven for $s$ lexicographically smaller than $P-s$.
3. Fix $Z_s$ from the empty input and singleton values, and on every odd pair, where $h=1$ is forced.

Gaussian elimination gives the following ranks. Each augmented system contains a row with zero left side and nonzero right side.

| $|X|$ | $c$ | Unknowns | Equations | Rank | Augmented rank |
|---:|---:|---:|---:|---:|---:|
| 11 | 6 | 42 | 46 | 41 | 42 |
| 12 | 3 | 120 | 135 | 119 | 120 |
| 12 | 6 | 84 | 96 | 83 | 84 |

Run `python -B quintets.py` to reproduce the [finite calculation](quintets.py) using the Python standard library.

## Returning to integers

When $3\nmid m$ this proves $e=0$. The [five-active-coordinate theorem](../frontier/active5.md) applies because the integer degrees also hold modulo 63 and there are just five red bits. Thus $h(S)\equiv i(S)\bmod6$. Through size five both exponents are in $[0,5]$, so they agree. Now $F$ and $\prod_{j\in A}(1+x_j)$ have degree at most five and agree through that size. They coincide everywhere.

When $3\mid m$ adjoin a fresh blue bit, leave $F$ unchanged and multiply $G$ by $1+x_{\rm new}$. The new caps are $5,b+1$. Correct parity on the old quartets and quintets gives correct parity on every new quintet. Apply the proved case and restrict back to the old cube. This finishes the theorem.
