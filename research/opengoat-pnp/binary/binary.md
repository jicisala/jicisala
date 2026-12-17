# A binary divisibility test for red ranks

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

**Theorem.** Take $a\in\{72,74,76,78,80\}$ and any integer $b\ge0$. On the subsets of a set of size $a+b$, let $0\le h(S)\le |S|$ be integral. Assume the multilinear degrees of $F=2^h$ and $G=2^{|S|-h}$ in the membership bits are at most $a,b$. Call a coordinate red if its singleton exponent is one. Write $A$ for the reds, $B$ for the blues and $r(S)=|S\cap A|$.

Assume $h(S)=r(S)$ for all inputs of size strictly less than $a$. Then $|A|=a$, and the following hold.

* For $a=74,78$ we have $h=r$ everywhere.
* For $a=72,76,80$ we have $h=r$ off the middle red rank and also on that rank when $b<3a$. For arbitrary $b$ the middle values are invariant under complementing the reds alone or the blues alone.

The proof uses a divisibility test on one rank of the red cube. This test itself has no fixed degree limit. The [finite arithmetic](binary.py) applies it at the stated caps. The hypothesis on small inputs remains necessary for this argument.

## 1. A fact about functions on a single rank

Let $f$ be a function on the $k$-subsets of an $n$-set. A difference in a pair of distinct points $x,y$ sends $f$ to the function
$$
 (\Delta_{x,y} f)(T)=f(T\cup\{x\})-f(T\cup\{y\})
$$
on the $(k-1)$-sets avoiding both points. An order-$j$ difference uses $j$ disjoint pairs, with order zero meaning the function itself.

Over the field of two elements, if all differences of order $j+1$ vanish then $f$ is represented on that rank by a polynomial of degree at most $j$. Here and below polynomial representations use squarefree monomials. For $j=0$, vanishing of differences says that the function is constant since exchanges connect the rank.

To prove the assertion in general, induct on $n$. If $k\le j$ use indicators of $k$-sets. If $n-k\le j$ use indicators of omitted sets instead. Otherwise remove the last point $p$, represent the restriction with $p$ absent by induction, and subtract that polynomial on the whole rank. The remaining function vanishes with $p$ absent and still has zero differences of order $j+1$ because taking a pair difference lowers polynomial degree by at least one. Its part with $p$ present has zero differences of order $j$. Indeed for any such difference use one more pair consisting of $p$ and an unused point outside the fixed background and the $j$ pairs. Such a point exists since $n\ge k+j+1$. The terms with $p$ absent are zero. By induction the part with $p$ present has degree at most $j-1$. Multiply its representative by the bit of $p$ to finish.

## 2. An integer test for a binary array

Write $U_t f$ for the array on $(k+t)$-sets summing the values of $f$ on the $k$-sets inside. Suppose a zero-one array $N$ on the $k$-sets is nonzero and has greatest nonvanishing order of pair differences $j$ modulo two. Work with $k\le n/2$. Choose and fix those $j$ pairs, and put $d=k-j$. The resulting integer difference $g$ of $N$ is odd on **every** $d$-set of the remaining $n-2j$ points. Indeed it is nonzero somewhere modulo two and all its first differences are zero there.

Suppose $U_t N$ is divisible entrywise by $2^h$, $h\ge1$. Choose $u\ge0$ with $d+t+u\le n-2j$. We claim that for
$$
 b_0=v_2\binom{d+t}{t}+v_2\binom{d+t+u}{u}
$$
the following conditions are incompatible with this choice of $j$:
$$
 b_0<h,\qquad
 \left\lceil l/j\right\rceil+
 v_2\binom{d+t-l}{t}+v_2\binom{d+t+u-l}{u}>b_0
 \quad(1\le l\le\min(d,b_0j)).                    \tag{1}
$$
For $j=0$ the second condition is empty. In that case $N$ is identically one, so the claim follows by direct counting.

For $j>0$, use Section 1 to represent $N$ modulo two by a polynomial of degree at most $j$. Lift its coefficients to zero and one to get the integer polynomial $Q$. On the rank, $Q$ counts the chosen monomials taking value one. Thus
$$
 N=\frac{1-(-1)^Q}{2}=\sum_{r\ge1}(-2)^{r-1}\binom Qr.
$$
The sum is finite since $Q$ is bounded. Each binomial is a sum of products of $r$ distinct chosen monomials, of degree at most $rj$. Taking the $j$ pair differences leaves degree at most $(r-1)j$. Consequently in this representation of $g$, every coefficient of degree $l>0$ is divisible by $2^{\lceil l/j\rceil}$. The constant term is odd because $g$ is odd on the rank. Terms of degree greater than $d$ can be discarded.

Pair differences commute with $U_t$ in the sense that the difference of $U_tN$ is $U_tg$ on the remaining coordinates. In one pair the subsets using neither point cancel and all others correspond to subsets of the smaller rank. Now sum $U_tg$ over the $(d+t)$-sets within a fixed $(d+t+u)$-set. The result is divisible by $2^h$. A degree-$l$ monomial supported in the fixed set contributes its coefficient times
$$
 \binom{d+t-l}{t}\binom{d+t+u-l}{u}.
$$
This first counts $d$-sets containing its support within each intermediate set, then counts the intermediate sets containing its support. The constant term has valuation $b_0$. All other terms have greater valuation by (1), including $l>b_0j$ by the coefficient bound alone. This proves the claim.

For example, take $k=13,j=2,t=u=2,h=2$. The constant multiplier is $\binom{13}2\binom{15}2=78\cdot105$. At $l=1,2$ the two respective multipliers are $66\cdot91$ and $55\cdot78$. The latter are even and the corresponding coefficients are even. Hence the sum cannot vanish modulo four.

## 3. Applying the test to red rows

By the [even degree theorem](../ranks/ranks.md), $|A|=a$ and $h(S)\equiv r(S)$ modulo six except possibly at $r(S)=a/2$ when $4\mid a$. The small-input hypothesis gives the exact homogeneous formula
$$
 D=F-2^r=\sum_{|K|=a}d_K x_K,\qquad d_K=2^{h(K)}-2^{r(K)}.
$$
Coefficients with no red points vanish by the [initial step](../higher/lift.md). Indeed the one-red coefficients are even and nonnegative, so adding one red to a hypothetical exceptional blue $a$-set would give an odd power of two larger than one.

Let $L_r$ be a proved lower bound for the exponent on every input with $r$ reds. Let $Z_k$ be a proved lower bound for the valuation of every nonzero $d_K$ at red rank $k$. Initialize both to the least nonnegative residue of the rank modulo six, except for the possible middle exception, where we use zero. Set $Z_0$ to infinity. In the computation $a+1$ represents infinity.

To increase $Z_k=s$ for $1\le k<a/2$, fix the blue part $J$ of size $a-k$. Use the array $z(I)=d_{I\cup J}$ on red $k$-sets. Its entries have valuations at least $s$ and the nonzero valuations are congruent to $k$ modulo six, since each is the smaller of the two exponents. We always have $s\equiv k$ modulo six when finite. It follows that
$$
 2^{-s}z\equiv \epsilon N\pmod {64},\qquad \epsilon=\begin{cases}1&s<k,\\-1&s=k,\end{cases}
$$
for the zero-one array $N$ marking entries of valuation exactly $s$. Unmarked entries give zero modulo 64. More explicitly, if $h(K)<k$ the difference after division is $1-2^{k-h(K)}$, whereas if $h(K)>k$ it is $2^{h(K)-k}-1$. At fixed $k,s$ only one of these two cases can occur among the marked entries.

The coefficient of the blue monomial $x_J$ in the row at a red $(k+t)$-set is $(U_t z)$ there. Since $L_{k+t}\le k+t$, all values of $D$ on that row are divisible by $2^{L_{k+t}}$, hence so is this coefficient. Therefore $U_t N$ vanishes modulo $2^h$ with $h=\min(6,L_{k+t}-s)$ whenever this is positive.

For each $j=0,\ldots,k$ look for a certificate (1) with $1\le t$, $t+u\le a-2k$. These bounds suffice for the size condition above. If there is a certificate for every $j$, the array $N$ is zero for every fixed $J$. Thus $Z_k$ can be increased by six or set to infinity if $s=k$. If there are no blue sets of size $a-k$, the bound is vacuous and still correct.

After updating $Z$ we can increase $L_r$. Away from the middle exception put
$$
 c=\min(r,Z_0,\ldots,Z_r).
$$
By the formula for $D$, $F$ is divisible by $2^c$. Round $c$ up to the smallest integer congruent to $r$ modulo six. This is a valid new lower bound for $h(S)$ and is at most $r$.

The [checker](binary.py) repeats these steps. The counts of successful $Z$ increases for $a=72,74,76,78,80$ are respectively $39,39,40,41,41$. In all cases the resulting $Z_1,\ldots,Z_{11}$ are infinite and
$$
 (Z_{12},Z_{13},Z_{14},Z_{15},Z_{16})=(12,13,14,15,10).
$$
No conclusion depends on failure to find a certificate. Only successful increases are used.

## 4. Recovering integers

Proceed in increasing red rank, stopping below the middle when $4\mid a$. At a first exceptional red set $I$ of size $i>0$, $f(Y)=2^{h(I\cup Y)-i}$ takes powers of 64 and $P=f-1$ is homogeneous of degree $m=a-i$ in the blue variables. If $m\le63$ use the [integer recovery lemma](../higher/lift.md).

Otherwise $i\le16$. The [maximum and full-set argument](../ranks/carry.md#a-row-with-the-first-discrepancy) still gives $f(B)=1$. In detail, $1/f-1$ vanishes at the vector of twos because the degree of $2^{|Y|}(1/f-1)$ is at most $b-i$. Modulo $63^2$ this reciprocal discrepancy is $-P$. Homogeneity gives $P(B)=0$ modulo $63^2$, so $f(B)=64^t$ with $63\mid t$. An inclusion-minimal maximizer has size at most $64m/63\le64\cdot79/63$ by the deletion identity, and $f(Y)\le2^{|Y|}$. Hence $-2\le t\le13$.

For $i\le15$ no $d_{I\cup J}$ is negative since a negative coefficient would have valuation below $i$. So the sum of the nonnegative coefficients of $P$ is zero, impossible for an exceptional row. The only remaining possibility is $a=80,i=16,m=64$. The bound $Z_{16}=10$ ensures $f(J)\ge1/64$ at blue size 64. In fact $P$ has coefficients in $(1/64)\mathbb Z$, so the same lower bound holds everywhere by positivity. The [complete family argument](../ranks/carry.md#a-complete-family-of-exceptional-sets) now applies verbatim. It uses only blue degree 64, this lower bound, $f(B)=1$ and the reciprocal zero. This rules out the last possibility.

## 5. The middle when the half-degree is even

For $a=72,76,80$, repeat the [first upper row proof](../ranks/paths.md) with half-degree $m=36,38,40$. The estimate at the maximum becomes
$$
 \sum_{j=0}^{40}\binom{3200}{j}3^j<64^{62}.
$$
The lower exponent bound is $-6$ since $m+1\le41$. Thus the powers $64^v$ on this row have $-6\le v\le61$, so $v\equiv0$ modulo 63 still forces $v=0$.

The possible nonzero arrows from blue sets of size $m-1$ to their complements satisfy $-6\le u\le6$, $-6\le v\le61$, $u+2v\equiv0$ modulo 63. The [check](binary.py) gives fourteen arrows in this enlarged range. Some sources can now have two outgoing arrows. Each destination has at most one incoming arrow and along arrows staying in the source range the absolute value strictly decreases. There is no directed cycle, so the underlying graph is a forest. Indeed an undirected cycle with indegree at most one would be directed.

On an $m$-set the signed coefficients in the base-64 argument have magnitudes at most $41<64$, hence all vertex balances are zero apart from at most one source and one sink of unit weight. Removing any edge of a tree and summing the balances on one side shows its multiplicity is at most one. Over the extensions of an $(m-2)$-set there are therefore at most fourteen arrows. Their balances are zero by the same no-carry argument and antisymmetry, forcing all multiplicities zero. The rest of the proof for the higher ranks is unchanged since the homogeneous blue degrees are at most 40 and $m+1<64$. The [four-root argument](../advance/even16.md#four-roots) gives exact agreement on the middle rank whenever $b<6m$.
