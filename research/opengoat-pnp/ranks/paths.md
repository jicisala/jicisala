# The first row above half, up to degree 64

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the hypotheses of the [even degree theorem](ranks.md). Let $a=2m$ with $m$ **even** and $6\le m\le32$. Assume $h(S)=r(S)$ for every $|S|<a$. Let $f_R(Y)=2^{h(R\cup Y)-|R|}$ for red $R$ and blue $Y$.

**Conclusion.** For every $b$, $f_R=1$ whenever $|R|\ne m$. On the middle rank, $f_R(Y)$ is invariant under complementing $R$ alone and under complementing $Y$ alone. If $b<6m$ there is a fixed split. This extends the [earlier range](../advance/even16.md) to $a=36,40,44,48,52,56,60,64$.

## The possible powers

By the [even degree theorem](ranks.md), on every row outside the middle rank $f_R$ is a power of 64, allowing negative exponents. The [integer recovery lemma](../higher/lift.md) starting at zero reds recovers all rows below the middle. Indeed its homogeneous blue degree bound for each positive red rank $k$ is $a-k\le63$.

Take $|R|=m+1$. Put $f=f_R=64^t$ and $P=f-1$. From the homogeneous formula for $D$ and agreement below the middle, $P$ has degree at most $m$ in blue variables and vanishes through size $m-2$. We claim
$$
 -5\le t\le47.
$$
The lower bound uses $|R|\le33$. As in the [maximum argument](../advance/even16.md#the-first-upper-row), an inclusion-minimal set attaining the maximum of $f$ has size at most $2m^2\le2048$. This follows by bounding the endpoint derivative of the Bernoulli average by $m^2$ times its maximum, while deleting any selected point reduces the value by at least a fraction $63/64$. Each coefficient on $j$ bits has magnitude at most $3^j$ since $f(Y)\le2^{|Y|}$. Hence
$$
 \max f\le \sum_{j=0}^{32}\binom{2048}{j}3^j<2^{285}<64^{48}.
$$

Every monomial of $G-2^{|Y|}$ involves at least $m$ red bits. Thus $2^{|Y|}(1/f-1)$ has blue degree at most $b-m$. If $b<m$, this degree bound gives zero on all rows and proves the result immediately. Otherwise the [expansion at the vector of twos](../advance/even16.md#expansion-about-twice-the-all-ones-vector) shows that $1/f-1$ has no terms of degree below $m$ about that vector. Since $P\equiv0$ modulo 63, we have $1/f-1\equiv-P$ modulo $63^2$ in the dyadic rationals. Therefore $P$ modulo $63^2$ is homogeneous of degree $m$ about the vector of twos and
$$
 P(1-x)\equiv 2^{-m}P(-2x)\pmod{63^2}.
$$
Here $x$ is the blue membership vector and both polynomial evaluations use multilinear extensions.

Consequently $t(B\setminus Y)=0$ for $|Y|<m-1$, using $64^t\equiv1+63t$ modulo $63^2$ and the height bound. For $|Y|=m-1$ we get
$$
 t(Y)+2t(B\setminus Y)\equiv0\pmod{63}, \qquad -5\le t(Y)\le5.
$$
Indeed $P(-2x)=(-2)^{m-1}P(x)$ on these inputs and $6t(Y)\le |Y|$.

## Distinct exponents on each extension

The polynomial $H(x)=f(1-x)-f(x)$ has degree at most $m-1$ since $m$ is even. It vanishes below rank $m-1$, so is homogeneous. Each nonzero coefficient on an $(m-1)$-set $Y$ has the form
$$
 64^{v}-64^u,\qquad (u,v)=(t(Y),t(B\setminus Y)).
$$
Represent this coefficient by an arrow $u\to v$. Each source has just one possible destination in the height range. The complete list of nontrivial arrows is
$$
 -5\to34,\ -4\to2,\ -3\to33,\ -2\to1,\ -1\to32,\ 
 1\to31,\ 2\to-1,\ 3\to30,\ 4\to-2,\ 5\to29.
$$
All destinations are distinct. The graph is a union of paths, with no cycles.

On a blue $m$-set, the sum of at most $m$ such differences, one per deletion, equals a single difference of powers of 64. This equality holds coefficient by coefficient in the powers of 64. Indeed move all terms to one side and multiply by $64^5$. Each integer coefficient has magnitude at most $m+1\le33<64$, so reduction modulo 64 and successive division force all coefficients to vanish.

Thus in the multiset of arrows, indegree minus outdegree is zero except possibly for one $+1$ and one $-1$. On disjoint directed paths this permits at most one occurrence of each arrow. To see this, sum the balances along an initial segment of any path. The negative sum equals the multiplicity of its outgoing arrow.

Fix any blue $(m-2)$-set $W$. Its one-point extensions have coefficients summing to zero by comparing $x_W$ in $H(1-x)=-H(x)$. Any two distinct extensions lie in the same $m$-set. Therefore each arrow occurs at most once among **all** these extensions. There are at most ten arrows, so the same calculation modulo 64 shows that all balances are zero. A union of paths with zero balances is empty.

This proves $H=0$. Since no nonzero $u$ has $v=u$, $P$ also vanishes on blue $(m-1)$-sets. Now $P$ is homogeneous in blue of degree $m$. The minimal-union argument of the [recovery lemma](../higher/lift.md) permits at most one nonzero coefficient. Such a coefficient would give a nonzero coefficient at all blue bits in $2^{|Y|}(1/f-1)$, which has degree at most $b-m$. Thus $f=1$.

## Finishing

The [higher and middle row argument](../advance/even16.md#higher-and-middle-rows) now applies. Specifically, for every $Y$ and red $(m+1)$-set $U$,
$$
 \sum_{I\subset U,\ |I|=m} f_I(Y)=m+1.
$$
Indeed coefficients with red part $U$ are zero by agreement at blue size $m-1$. Summing this identity removes the combined contribution of the middle coefficients on all higher red ranks. Each first remaining exceptional higher row would have a homogeneous discrepancy in blue of degree at most $m-2$, so the same minimal-union and full blue coefficient tests exclude it. Complementation in red preserves the middle values by top-degree cancellation. On complements of blue sets smaller than $m$ the middle values are powers of 64 by the reflection congruence. They are bounded by $m+1<64$, hence are at most one, so their sum forces equality everywhere on these complements. Top-degree cancellation now gives blue complement symmetry as well.

Finally the [four-root proof](../advance/even16.md#four-roots) applies without change. The Bernoulli average of the nonnegative sum $\sum_{|I|=m}(f_I-1)^2/f_I$ has degree at most $b$ and zeros of multiplicities at least $m,m,2m,2m$ at $0,1,2,-1$ respectively. Thus it is identically zero for $b<6m$, giving the fixed split. For larger $b$ these arguments leave open the possibility of a deviation on the middle rank.

[Short arithmetic verification](paths.py)
