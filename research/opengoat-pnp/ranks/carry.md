# Recovering the integers when 65 summands are possible

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [even degree theorem](ranks.md) with the same small-input hypothesis. This note proves the fixed split for $a=66,70$ and all $b$, and for $a=68$ when $b<204$. For $a=68$ and larger $b$ only the middle red rank can differ.

## A row with the first discrepancy

Take $a\in\{66,68,70\}$. We need integer recovery on the red ranks whose rows are standard modulo 63, starting at zero and proceeding up to but excluding the middle for $a=68$, or through all ranks for $a=66,70$.

The zero-red rank is exact by the [initial step](../higher/lift.md). This step uses the rank-zero and rank-one congruences in red and has no restriction on $a$. If there is a first nonstandard row, let $I$ be its red set, $i=|I|>0$, $m=a-i$, and put
$$
 f(Y)=2^{h(I\cup Y)-i},\quad P=f-1,\quad V=1/f-1
$$
on blue sets $Y\subseteq B$. Then $f$ takes powers of 64, $P$ is homogeneous of degree $m$ in the blue bits, and $2^{|Y|}V(Y)$ has degree at most $b-i$. The latter follows since all monomials of $G-2^{|Y|}$ involve at least $i$ red bits. Thus $V(2,\ldots,2)=0$ in its multilinear extension, by the [expansion about two](../advance/even16.md#expansion-about-twice-the-all-ones-vector).

For $m\le63$ we already have the [integer recovery lemma](../higher/lift.md). In the remaining range $64\le m\le69$ and $i\le6$, we first show
$$
 f(B)=1.
$$
Indeed $V\equiv-P$ modulo $63^2$ in the dyadic rationals. Hence $0\equiv P(2,\ldots,2)=2^m P(B)$ in that ring modulo $63^2$. Writing $f(B)=64^t$ gives $63\mid t$.

To bound $t$ take an inclusion-minimal blue set $W$ attaining the maximum $M$ of $f$. If $M>1$, every deletion is at most $M/64$. Homogeneity gives, for any blue $T$,
$$
 \sum_{x\in T} f(T\setminus\{x\})=m+(|T|-m)f(T).       \tag{1}
$$
Therefore $|W|\le64m/63\le71$. As $f(W)\le2^{|W|}$ and $f(B)\ge2^{-i}$, we have $-1\le t\le11$, so $t=0$. This conclusion also holds if $M=1$.

If $i<6$ all $f$ values are at least one. Each coefficient of $P$ equals $f(J)-1$ on an $m$-set $J$, so is nonnegative. Their sum $P(B)$ is zero, impossible for a nonstandard row. The only remaining case is $a=70,i=6,m=64$.

## A complete family of exceptional sets

We claim $M\le64$. Otherwise $M\ge4096$, and the preceding bound gives $|W|\le65$. Every superset $T$ of $W$ also has value $M$. Indeed by induction the $|T|-|W|$ deletions keeping $W$ have that value, and for $T$ strictly larger, (1) gives
$$
 f(T)\ge \frac{(|T|-|W|)M-64}{|T|-64}\ge (M-64)/2>M/64.
$$
This contradicts $f(B)=1$. Thus the only possible values are $1/64,1,64$.

Call a 64-set a block if $f\ne1$ there. Its contribution to $(64/63)P$ is $-1$ or $64$, respectively for $1/64$ and $64$. On any 65-set the sum of these contributions must be $-1,0$ or $64$. If it contains at least two blocks then it contains all 65, one positive and 64 negative.

Join blocks differing by one exchange. Each connected component consists of **all** 64-subsets of a set $C$. To see this, start from one block and enlarge a set $C$ all of whose 64-subsets are blocks. If a block in $C$ has an adjacent block using a new point $x$, all 64-subsets of its union with $x$ are blocks by the 65-set rule. This propagates to every adjacent 64-set inside $C$ because its 63-point intersection with the first block, together with $x$, is now a block. Any two 64-subsets of $C$ can be joined by exchanges within $C$. Thus all 64-subsets of $C\cup\{x\}$ are blocks, and the finite enlargement proves the claim.

There cannot be two components. Otherwise take an inclusion-minimal union $T$ of two blocks from different components. Every pair from different components inside $T$ must cover $T$. If two blocks in $T$ belong to one component on $C$, then $|T\cap C|\ge65$ and the intersection of all its 64-subsets is empty. A block from another component would have to contain every point of $T$ missed by any of them, impossible. Thus all blocks in $T$ come from different components. Their complements in $T$ are disjoint of size $d=|T|-64\ge2$, giving at most $(64+d)/d\le33$ blocks. With between two and 33 summands from $-1,64$, none of the required sums is possible.

## The reciprocal on the component

We have a single nonempty component on $C$, with $c=|C|$. Since $P(B)=0$, there are at least two blocks and $c\ge65$. For every $Y$ with $|Y\cap C|\ge65$, summing the balanced 65-set identities inside $Y\cap C$ gives $P(Y)=0$. For $|Y\cap C|<64$ it also vanishes. Thus $V$ depends only on $C$ and is supported on rank 64 there. Its extension satisfies
$$
 V(2,\ldots,2)=2^{64}(-1)^{c-64}\sum_{J\subseteq C,\ |J|=64}(1/f(J)-1).
$$
The sum is strictly positive. Since $\sum_J(f(J)-1)=0$, it is $\sum_J (f(J)-1)^2/f(J)$, with nonzero terms. This contradicts the required zero at two and proves the desired recovery.

## The middle for degree 68

With the lower ranks now exact, use the [path argument](paths.md) with half-degree 34. On the first upper red row the lower exponent bound remains $-5$, since $35<36$. At blue size 33 the upper bound on the source exponent remains five. The maximum estimate becomes
$$
 \sum_{j=0}^{34}\binom{2312}{j}3^j <64^{52}.
$$
Enlarging the destination range to $[-5,51]$ leaves exactly the same ten arrows. The largest coefficient bound in the no-carry step becomes $35<64$, and all later homogeneous degrees used in recovery are at most 34. The argument on the higher rows and the four roots applies unchanged. Thus only the middle red rank remains for arbitrary $b$, and if $b<204$ even this rank agrees exactly.

See [the arithmetic checks](paths.py) for the boundary calculations.
