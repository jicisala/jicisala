# Two rank obstructions at degree 29

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and manuscript. This research note has not undergone peer review or Lean verification.

Use the [odd-cap reduction](odd.md) for $a=29$. Write $A$ for the 29 red coordinates and $B$ for the $b$ blue coordinates. The small-input hypothesis is that $h(S)=r(S)=|S\cap A|$ whenever $|S|<29$. In addition to the product and degree conditions in that note, this hypothesis is needed throughout.

**Theorem.** If a nonstandard table exists, the first flipped coefficient has thirteen reds. In particular, one obtains the fixed split for $b<42$ by the [three-zero argument](zeros.md). The theorem does not by itself rule out thirteen reds when $b\ge42$.

Here $D=2^h-2^r$ is homogeneous of degree 29 in the membership bits, $D(S^c)\equiv-D(S)\pmod{63}$, and on a row with $j$ red coordinates the possible residues are zero and $c_j=2^{29-j}-2^j$. A flip means the second residue occurs. Each coefficient at a 29-set is the value of $D$ there. The odd-cap reduction leaves only ten or thirteen reds for the smallest red count of a flipped coefficient.

## 1. Transfer across four ranks

For an array on one rank let $U_t$ sum its values over subsets $t$ ranks below the argument and let $L_t$ sum over supersets $t$ ranks above it. We use disjoint pair differences as in the [degree-25 proof](cap25.md#2-a-small-degree-extension-from-one-rank). Recall that if all order-$(d+1)$ pair differences vanish then an array is represented on its rank by a multilinear polynomial of degree at most $d$. Differences commute with each $U_t,L_t$ on the remaining points whenever the required ranks exist.

We will need the following extension of the elementary transfer argument. Work over $\mathbb F_p$ for a prime $p$. A polynomial $P$ of degree $d<2p$ vanishes on rank $r$ of an $n$-set with $d\le r\le n-d$. On every rank congruent to $r$ modulo $p$ we have
$$
 P(x)=\left(\binom{|x|}p-\binom rp\right)L(x),
 \qquad \deg L\le d-p,                                      \tag{1}
$$
where $|x|$ denotes the number of selected points. For negative degree bounds use the zero polynomial.

To prove (1), multilinearize. Suppose the current degree is $j>0$. Taking $j$ pair differences with a background of size $r-j$ shows that every order-$j$ difference of the top coefficient array on rank $j$ vanishes. Its entries are therefore linear combinations of the functions $\mathbf1_{H\subseteq J}$ on $j$-sets $J$, with $|H|<j$. We can remove each such summand by a polynomial of degree at most $j$ which vanishes on rank $r$.

* If $j-|H|\ne p$, use
  $$
  \frac{|x|-r}{j-|H|}\sum_{\substack{|K|=j-1\\H\subseteq K}} x_K,
  $$
  where $x_K$ is the product of the membership bits of $K$. The degree-$j$ coefficient is the desired indicator since there are $j-|H|$ choices of a predecessor containing $H$.
* If $j-|H|=p$, use $(\binom{|x|}p-\binom rp)x_H$. The binomial on the cube equals the sum of all degree-$p$ monomials. A degree-$j$ term requires disjointness from $H$, giving the desired indicator again.

After subtraction, iterate at the lower degree until the residual is zero. On the stated ranks all terms of the first kind vanish. Those of the second kind give (1). In particular, with $d<p$ a zero on one suitable rank transfers directly to all congruent ranks.

## 2. No first nonzero rank eleven modulo seven

Assume there is a flip with ten reds and no earlier flip. Each row with at most ten reds vanishes for $D$ modulo seven because $7\mid c_{10}$. Suppose a flipped 29-set has eleven reds. Fix its blue part $K$ of size 18. On red eleven-sets $I$ let $z(I)$ be the zero-one indicator of a flip at $I\cup K$. Over $\mathbb F_7$ we have
$$
 L_t z=0\quad(1\le t\le11),\qquad U_2 z=0.                 \tag{2}
$$
Indeed, the coefficient at $x_K$ on any red row is $c_{11}$ times the sum of entries inside that row, since $D$ is homogeneous. The multiplier is a unit. Rows complementary to ranks below eleven vanish modulo seven, so counting entries disjoint from any prescribed smaller set and applying inclusion-exclusion gives the first identities. The row at rank thirteen vanishes modulo seven since $7\mid c_{13}$, proving the second.

Take the greatest order $j$ of a nonzero pair difference of $z$, including order zero. Its result on $(11-j)$-sets of $29-2j$ points is a nonzero constant by maximality and exchange connectivity. Applying $U_2$ gives $\binom{13-j}{2}=0$ modulo seven, so $j=5$ or $6$. Then $L_1$ gives $19-j=0$ modulo seven, forcing $j=5$. Hence $z$ has a polynomial representative $Q$ of degree at most five.

Write $V$ for the terms of $Q$ of degree at most four, and use a star for complementation of all red bits. On rank 18, the coefficient multipliers from $U_7$ are $\binom{18-l}{7}$ for degree $l$. They are two for $l\le4$ and one for $l=5$ modulo seven. Inclusion-exclusion using (2) gives
$$
 Q+V=U_7 z=-Q^* .
$$
Transfer with degree at most five from rank 18 gives this identity on all ranks $4,11,18,25$. Complementing and substituting yields $V^*=V$ on these ranks.

Let $P=Q^2-Q$, of degree at most ten. It vanishes on rank eleven, so (1) gives $P=(\binom{|x|}7-1)L$ on these four ranks with $\deg L\le3$. The multiplier is respectively $-1,0,1,2$ modulo seven. On rank four set $u=Q=V$. Then $Q^*=-2u$, and
$$
 u^2-u=-L,\qquad 4u^2+2u=2L^*.
$$
Eliminating $u^2$ gives $2L+L^*=3V$ on rank four. All terms have degree at most four, so the equality transfers to the four ranks. Its complement gives $2L^*+L=3V$. Thus $L=L^*=V$. On rank four the first equation now gives $u^2=0$. By transfer $V$ and $L$ vanish throughout the four ranks. In particular $Q$ takes only values zero and one on rank 18, and $Q=-Q^*$ there. Both values must vanish, contradicting the choice of $K$.

## 3. A quadratic on the red ten-sets

All rows with eleven reds now vanish modulo 63. In fact they vanish modulo seven by homogeneity and the exclusion above, and $c_{11}$ is a unit modulo seven.

Fix the blue part $J$ of size 19 of a flip with ten reds. On red ten-sets write $z(I)$ for the indicator of a flip with $J$, reusing the letter for this new array. Since $\gcd(c_{10},63)=7$, the coefficient argument from Section 2 gives
$$
 L_t z=0\quad(1\le t\le10),\qquad U_1 z=0\pmod9.             \tag{3}
$$
In particular each eleven-set contains zero or nine marked ten-sets.

Work first modulo three. Take the greatest order $j$ of a nonzero pair difference and put $d=10-j$. It gives a nonzero constant on $d$-sets of the remaining $29-2j$ points. From $U_1$ we get $3\mid d+1$, leaving $d=2,5,8$. If $d=5$ then $L_3$ gives $3\mid\binom{17}{3}$, which is false.

If $d=2$, take the same eight differences before reduction and call the resulting array on pairs of thirteen points $g$. Equation (3) gives
$$
 g_{xy}+g_{xz}+g_{yz}=0\pmod9
$$
on every triple. Subtract the equations with $x$ replaced by a fixed $x'$ to see that $g_{xy}-g_{x'y}$ and $g_{xz}-g_{x'z}$ sum to zero for any two distinct remaining points. Using three such points and invertibility of two shows these differences vanish modulo nine. Thus all edges have a common residue, which is zero modulo three by the triangle equation. This contradicts the choice of the differences.

It follows that $d=8$ and $j=2$. Represent $z$ on rank ten by a polynomial $Q$ of degree at most two over $\mathbb F_3$. Apply (1) to $P=Q^2-Q$ of degree at most four. Since $\binom{10}3$ is divisible by three,
$$
 P=\binom{|x|}3 L(x)
$$
on all ranks congruent to one modulo three, for an affine $L$. Thus $L$ on rank four and $-L$ on rank seven take values in $\{0,2\}$, the range of $q^2-q$ over the field.

All but at most one of the linear coefficients of $L$ are equal. Otherwise we could choose two disjoint pairs with unequal coefficients within each pair. Indeed, if the largest equal class has at least two members, pair two of them with two outsiders. If all coefficients are distinct, any two disjoint pairs will do. Taking one member from each pair and two fixed points outside them would give all three residues on rank four, impossible. Hence $L$ attains the same set of values on ranks four and seven, distinguished at most by the one exceptional bit. Only zero belongs to both $\{0,2\}$ and $\{0,1\}$. Transfer gives $L=0$ on all the stated ranks, where $Q$ is therefore binary.

Let $V$ be the part of $Q$ of degree at most one. On rank nineteen the multipliers $\binom{19-l}{9}$ are $2,2,1$ modulo three for $l=0,1,2$. By inclusion-exclusion using (3),
$$
 Q+V=U_9 z=Q^* .
$$
Transfer this equation to all ranks congruent to one modulo three. On rank one it says $2Q=Q^*$, forcing both values zero. Hence $V$ vanishes on rank one and therefore on every rank in question. We may take $Q$ homogeneous quadratic and invariant under complementation on those ranks.

## 4. Classifying the quadratic

Write $Q=\sum_{x<y} q_{xy}x_x x_y$ using an arbitrary order of the red coordinates. We use only its being binary on rank four until the final step. Adding $\lambda_x+\lambda_y$ to each edge weight $q_{xy}$ leaves the values unchanged on ranks congruent to one modulo three since each selected vertex is counted $|S|-1$ times.

Choose three anchors. Make their triangle weights zero using such a change, possible because two is invertible. For every other vertex record the three weights to the anchors. Their sum is zero or one by the four-set including all anchors. Thus each vector is constant, has three distinct entries, or has two equal entries and a third one larger by one in the field. For each pair of outside vertices, the sum of their two vectors cannot have three distinct entries. Otherwise using these vertices and two anchors would give all three values as one varies the omitted anchor.

There are at most two vectors with three distinct entries. Indeed such a vector is a permutation of $0,1,2$, and every other permutation is obtained by multiplying by $1$ or $-1$ and adding a constant. Two related by just adding a constant are forbidden by the sum rule. Moreover none can coexist with a constant vector.

We can arrange that a constant vector exists. Otherwise at least 24 vertices are of the two-equal type. Subtract the repeated entry at each such vertex by the allowed change. The vectors become unit vectors $e_i$ indexed by the distinguished anchor $i$. For two vertices of the same type $e_i$, choosing two anchors gives values $q_{xy}$ and $q_{xy}+2$, forcing $q_{xy}=1$. At least four vertices of the same type exist. Use three of them as new anchors and normalize their triangle by adding one at each anchor. The fourth vertex now has a constant vector.

After this choice no vectors have three distinct entries. Normalize constants to zero and two-equal types to $e_i$ by changes at the outside vertices. For a pair of outside vertices the possible weights follow by considering two anchors:
$$
 q_{xy}=
 \begin{cases}
  1 & e_i,e_i,\\
  -1 & e_i,e_j,\ i\ne j,\\
  0 & e_i,0,\\
  0\text{ or }1 & 0,0 .
 \end{cases}
$$

If all vectors are zero, among outside vertices two edges of weight one sharing a vertex force the third edge of their triangle to have weight one too. Otherwise adding an anchor gives value two. Thus the edges of weight one form disjoint complete graphs. Two different components with edges would give a four-set with value two. There is at most one nontrivial clique.

If some vector is $e_i$, all edges between zero vectors must be zero. Indeed take their two endpoints together with the $e_i$ vertex and vary an anchor, obtaining the edge weight and that weight plus one. Two vertices of type $e_i$ and one of another type $e_j$ cannot coexist, since adding the third anchor gives $1-1-1=2$ in the field. If more than one nonzero type occurs then each is a singleton, so at least two zero vectors are available. They and two different nonzero types again give value two. Hence only one nonzero type occurs. Its vertices together with the corresponding anchor form a clique of weight one, with all other edges zero.

In either case there is a set $H$ of red vertices such that on all ranks congruent to one modulo three,
$$
 Q(S)=\binom{|S\cap H|}{2}\pmod3 .
$$
In particular a ten-set is marked exactly when its intersection size with $H$ is two modulo three. Nonzero $z$ requires $|H|\ge2$. Complement symmetry on singletons and their complements excludes $|H|\equiv0,2\pmod3$ when both parts are nonempty, since both $|H|$ and $|H|-1$ occur on those complements and neither can be two modulo three. If $H=A$ then no ten-set is marked. Thus $|H|\equiv1\pmod3$ and $|A\setminus H|\equiv1\pmod3$. A singleton complement would also give no marked ten-set, since intersection sizes on ten-sets would then be nine or ten. Both parts therefore have size at least four.

On an eleven-set meeting $H$ in $u$ points the number of marked ten-subsets is $u$ if $u\equiv0\pmod3$, $11-u$ if $u\equiv2\pmod3$, and zero otherwise. By (3) the only allowed $u$ are
$$
 0,1,2,4,7,9,10,11 .
$$
But the attainable intersection sizes are all integers from $\max(0,|H|-18)$ through $\min(11,|H|)$, at least five consecutive integers. This contradiction excludes the first rank ten and proves the theorem.

