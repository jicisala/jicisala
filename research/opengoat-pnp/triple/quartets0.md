# Quartet parity when the two degree bounds agree modulo three

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

Let $n=5+b$, where $b\ge5$ and $b\equiv2\pmod3$.
Suppose $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ are positive
integers of multilinear degrees at most five and $b$ respectively.
Let $A=\{i:h(\{i\})=1\}$, $p=|A|$ and $B=X\setminus A$.
For $S=R\sqcup Y$ with $R\subseteq A$ and $Y\subseteq B$
write $r=|R|$, $s=|Y|$, $k=r+s$. An input is active when
$h(S)\not\equiv r\pmod2$.

**Result.** If no four-set is active, then $p=5$ and no pair
is active. If $b\ge14$, no triple is active either. Thus in
this range the problem reduces to the [triple and quartet
criterion](lifting.md).

## Recovering the colors and pairs

By [reflection and its proof](../general/README.md#1-proof-of-the-reflection-lemma),
$t=(-1)^h$ has Walsh support on level five over $\mathbf F_3$,
$p\equiv5\pmod3$, and
$h(S^c)\equiv h(S)+5-2d(S)\pmod6$, where $d(S)$ counts the
deletions from $S$ that change $t$. Put
$e=t-\chi_A$ over $\mathbf F_3$, with $\chi_A(S)=(-1)^r$.
An active input has $e=\chi_A$, all other inputs have $e=0$.

The cube adjacency operator on level $j$ multiplies by $n-2j$.
Thus the neighbor sum of $e$ equals $(n-10)e=0$ modulo three,
even before $p=5$ is known. At each triple this gives zero sum
of the three pair errors. Comparing triples obtained by adding
$i$ or $j$ to the same pair shows that the differences
$e(\{i,v\})-e(\{j,v\})$ for $v$ outside $i,j$ sum to zero in
any two distinct positions. They all vanish since there are at
least three positions and two is invertible. All pair errors
therefore agree. We have $p\equiv2$ and $n-p\equiv2\pmod3$,
so both colors occur and only zero is allowed for both
red-red and red-blue pairs.

Next $p\equiv5\pmod9$. To see this, fix a singleton $i$,
and let $a=[i\in A]$. Applying the [generating identity](quintets.md#recovering-lower-ranks)
to $t$ itself with this singleton gives
$$
 \sum_{U\subseteq X\setminus\{i\}}t(U\cup\{i\})z^{|U|}
 =(-1)^a(1-z)^{5-a}(1+z)^{b-1+a}.
$$
The corresponding polynomial for $\chi_A$ differs by a factor
$((1-z)/(1+z))^{p-5}$. Writing $w=(p-5)/3$, this factor
equals $1-2w z^3$ through degree three over $\mathbf F_3$,
also for negative $w$ by formal power series. Equality of
the coefficients of $z^3$ forces $3\mid w$.

For $j=3,5$ put $E_j(S)=\sum_{T\subseteq S,\ |T|=j}e(T)$
and let $\tau(r)=\sum_{\ell=0}^5\binom r\ell$.
Interpolation gives over $\mathbf F_3$
$$
 t(S)=\tau(r)+[3\mid k]E_3(S)+E_5(S).                 \tag{1}
$$
Indeed $\tau(r)$ is the degree-five truncation of
$\prod_{i\in A}(1+x_i)$ and agrees with $\chi_A$ through size
five. The multiplier on $E_3$ is $1-k^2$ modulo three, so the
right side has degree at most five and agrees through that size.

If $p\ne5$, we now have $p\ge14$. Since $n-p\equiv2\pmod3$, at
least two blue coordinates are available. Fix one blue and thirteen
reds. For $S$ consisting of the blue and any seven of these reds,
the eight predecessor signs sum to zero modulo three by (1).
In fact $\tau(6)=\tau(7)=0$ in the field, the size-seven
multiplier on $E_3$ is zero, and each five-set survives three
deletions. Thus $(8-2d)t(S)=0$, giving $d\equiv1\pmod3$.
By reflection, $F^c-F=0$ modulo seven at all these inputs,
where $F^c(S)=F(S^c)$.

Sum this degree-at-most-five polynomial over the seven-subsets
of the thirteen reds, fixing just the one blue outside the
thirteen. A degree-$j$ monomial occurs $\binom{13-j}{7-j}$
times, zero modulo seven for $1\le j\le5$ and one for $j=0$.
Consequently $F^c-F=0$ at the blue singleton. Yet $d=0$
there and $F^c=2^5 F=4F$ modulo seven, a contradiction.
This proves $p=5$.

## The one-red faces

The next two identities, through (2), use only $p=5$, the absence
of active pairs and four-sets, and $b\equiv2\pmod3$ under our degree
assumptions. In particular they also hold at $b=8,11$. Put
$\alpha=\chi_A e$, the indicator of activity, and
$H=\chi_A E_3$. Let $a,c$ denote the counts of active red
and active blue deletions. From (1), now with
$\tau(r)=\chi_A(S)$, counting the deletions preserving each
summand gives
$$
 c-a=(k-5)\alpha+\eta_k H\pmod3,\qquad
 (\eta_0,\eta_1,\eta_2)=(-1,1,0)
$$
with subscripts taken modulo three. Indeed the triple and
five-set multipliers in the predecessor sum are
$(k-3)[k\equiv1\bmod3]$ and $k-5$, respectively.
As $d=r-a+c$ on ordinary inputs and $d=s+a-c$ on active ones,
$$
 d-r=(5-2r)\alpha+(1-2\alpha)\eta_k H\pmod3.           \tag{2}
$$

For the rest of this note assume $b\ge14$. Work over $\mathbf F_7$ with
$$
 D_R(Y)=F^c(S)-2^{5-2r}F(S)
       =(2^{5-2d}-2^{5-2r})F(S).
$$
It vanishes exactly when $d\equiv r\pmod3$. Write $D_i$ for
the singleton red face $R=\{i\}$. By (2) this vanishes whenever
$s\equiv1\pmod3$. All $D_i$ have identical degree-five blue
coefficients since the corresponding coefficients in $F$ and
$F^c$ are independent of the red bits. Thus $D_i-D_j$ has
degree at most four. The [residue-class vanishing lemma](sign.md#vanishing-on-a-residue-class-of-layers)
at $b\ge14$ shows that all $D_i$ coincide.

For any polynomial $P$ of degree at most five on blocks of
three and eleven bits, write $P_{u,v}$ for its sum over inputs
of that composition. Then
$$
 P_{3,0}+2P_{1,6}-P_{3,7}=0\pmod7.                     \tag{3}
$$
For a monomial using $i,j$ bits of the blocks, the left side is
$$
 [j=0]+2\binom{3-i}{1-i}\binom{11-j}{6-j}
       -\binom{11-j}{7-j}.
$$
Take out-of-range binomials to be zero. For $0\le j\le5$
the two binomials with upper index $11-j$ have residues
$(0,0,0,0,0,6)$ and $(1,0,0,0,0,1)$ respectively.
When $j=5$ we have $i=0$, proving (3).

Fix any three blues as the first block, eleven others as the
second, and set all remaining blue bits to zero. Apply (3)
to $D_i$. Both larger layers have size one modulo three.
Therefore $D_i$ vanishes on every blue triple.

At $s=2$ on a single-red face, (2) says $D_i$ is nonzero
exactly when the triple is active. Thus all reds give the
same graph $K$ of active blue pairs on their one-red faces.
At $s=3$ on that face, (2) gives $H=0$. In other words the
activity indicator of any all-blue triple equals its number
of $K$-edges modulo three. An induced two-edge path is impossible,
so $K$ is a union of cliques, including isolated vertices.

At any blue pair the zero neighbor sum for $e$ says the number
of active all-blue triples containing the pair is congruent to
five times its edge indicator. For a pair inside a clique of
size $u\ge2$, exactly $b-u$ blue extensions are active, so
$u\equiv0\pmod3$. For a pair from different cliques of sizes
$u,v$ the count is $u+v-2$, so $u+v\equiv2\pmod3$. A nontrivial
clique cannot coexist with any other clique, and a single
nontrivial clique would have size $b\not\equiv0\pmod3$.
Hence $K$ is empty, excluding triple errors with zero or one red.

## The other triples

On one-red faces $H$ is now zero and (2) makes $D_i$ zero
everywhere. A degree-five blue coefficient $u$ in $F$ gives
the coefficient $-2u$ in $D_i$, so the blue degree drops to
four. On the zero-red face all inputs through size four are
ordinary, so $D_\varnothing$ vanishes identically. As in
[the blue-degree argument](sign.md#the-blue-degree-drops-to-three),
the identities for zero and one red now give blue degree at
most three in $F$, modulo seven.

Fix two reds. Mark a blue vertex when it forms an active triple
with them. For $Y$ let $g,u$ count its marked and unmarked
vertices. On this face $H=g$ modulo three. Formula (2) gives
$$
 d-r\equiv2\pmod3
 \quad\Longleftrightarrow\quad
 g\not\equiv0\pmod3,\quad u\equiv0\pmod3.              \tag{4}
$$
Indeed $5-2r=1$ so the two possible residues are
$\eta_k g$ and $1-\eta_k g$. Either equals two precisely when
both do. With $k=g+u+2$ this is the stated condition.

As $r=2$, (4) characterizes $F^c=F$ modulo seven. If there
are five marked vertices, restrict $J=F^c-F$ to just these
five blue bits. It vanishes on sizes one, two, four and five,
but is nonzero at the empty blue input. Degree at most three
gives $\sum_{|T|=3,T\subseteq Q}J(T)=J(\varnothing)$ on each
four-set $Q$. On the full five-set the same interpolation
gives $\sum_{|T|=3}J(T)=4J(\varnothing)$. Summing the first
identities counts each triple twice, giving
$5J(\varnothing)=8J(\varnothing)$, impossible.

If any marked vertex remains, select one and vary ten unmarked
bits, possible since $b\ge14$. Fix all other blue bits to zero.
The polynomial
$$
 P=(F^c-2F)(F^c-4F)
$$
has degree at most six. By (4) it is nonzero at the empty
input of these ten bits and vanishes when their size is one
or two modulo three. This contradicts the following identity
for layer sums of every degree-at-most-six polynomial in ten bits
over $\mathbf F_7$.
$$
 P_0+4P_1+4P_4+P_5+6P_7+3P_8=0.
$$
For a degree-$j$ monomial substitute $P_k=\binom{10-j}{k-j}$.
For $j=0,\ldots,6$ the resulting integer values are respectively
$1988,1078,588,322,175,91,42$, all divisible by seven.
Thus all triples with two reds are ordinary.

Finally at each red pair the number of active red triples
through the pair is zero or three, by the neighbor sum.
If any red triple is active, replacing one of its vertices
arbitrarily preserves activity, so all red triples are active.
On a four-red input all four deletions would then preserve
sign, giving $d=0$ and $D_R\ne0$. This contradicts $D_i=0$
on the complementary one-red face since reflection makes
$F^c=F$ there. This proves the result.
