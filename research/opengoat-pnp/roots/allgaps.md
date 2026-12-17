# A fixed split for every fixed degree gap, eventually in either parity

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the arguments and arithmetic checks. This research note has not undergone peer review or Lean verification.

Take integers $a\ge82$, $b\ge0$ and $|X|=a+b$. For $S\subseteq X$ suppose the exponent $0\le h(S)\le |S|$ is integral and the multilinear degrees of $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ in the membership bits are at most $a,b$. Color the points with singleton exponent one red, all others blue. Let $A,B$ be these classes and $r(S)=|S\cap A|$.

**Small-input hypothesis throughout.** Assume $h(S)=r(S)$ whenever $|S|<a$. A fixed split means $|A|=a$ and $h=r$ everywhere.

**Theorem.** In both parities the following hold.

1. There are exactly $a$ red points. With $H=\lfloor(a-1)/4\rfloor$ we have $h\equiv r\pmod6$ whenever $\min(r,a-r)\le H$. If there is any discrepancy over the integers, its least red rank $k$ satisfies $a<8k2^{\lceil(k+2)/3\rceil}$ and $b\ge a$.
2. For each fixed integer $\delta$, there is a fixed split for $b=a+\delta$ and all sufficiently large $a$. More generally the conclusion holds eventually for $0\le\delta=o(\log a/\log\log\log a)$. Section 5 gives an explicit sufficient threshold independent of the finite calculations.
3. There is a fixed split for **all** $a\ge82$ and $b<a+16$, and for **all** $a\ge2397$ and $b<a+43$. For even $a$ the stronger thresholds in Section 6 also apply.

The results are conditional on the small inputs. They do not address arbitrary errors among those inputs or prove the unrestricted OpenGoat conjecture.

## 1. A common range of congruence

Write $x_K$ for the product of the membership bits in $K$. By [interpolation](../higher/powers.md#1-interpolation), [the even red count](../ranks/ranks.md#setup) and [the odd deletion argument](oddwide.md#1-an-odd-deletion-sum-fixes-the-red-count),
$$
 |A|=a,\qquad D=F-2^r=\sum_{|K|=a} d_K x_K,\qquad
 D(S)\equiv(-1)^a D(X\setminus S)\pmod{63}.
$$
Here $d_K=D(K)$. For even $a$ the [even-rank theorem](../ranks/ranks.md) gives $D=0$ modulo 63 off the middle rank. Throughout, a zero row at red set $I$ means zero on $I\cup Y$ for **every** $Y\subseteq B$, in the indicated ring.

Suppose $a$ is odd. Set
$$
 G_7=\max\{7^e:e\ge0,\ 3\cdot7^e-2\le a\},\qquad K_7=(a-G_7)/2,\qquad g_i=a-2i.
$$
The [modulo-seven argument](oddwide.md#2-how-far-the-two-congruences-reach) gives zero rows modulo seven at every $i<K_7$. Only the first claim of that section is used. It has no upper size cutoff. Indeed a first surviving coefficient would force $g_i$ to be a power of seven and $i\ge g_i-1$ by the upper and lower sums there, hence $g_i\le G_7$. By uniqueness of unordered sums of two powers among $1,2,4,8,16,32$ modulo 63, at rank $i$ the only alternatives for $2^{-i}D$ are $0,2^{g_i}-1$. Below $K_7$ this leaves zero unless $3\mid g_i$, and then the alternatives are $0,7$. Thus vanishing modulo three suffices there.

We localize the [iteration with powers of three](../ranks/ranks.md#iterating-powers-of-three). For $t=3^e$, $e\ge1$, put $s=t/3$ and $R_t=K_7-(t-1)/2$, with $R_1=K_7$. For fixed blue $J$ of size $a-i$ use the array $z(I)=d_{I\cup J}$ on red $i$-sets. Let $U_q,L_q$ sum entries on subsets and supersets $q$ ranks away. We claim both of the following.

* For $i<R_s$ the rows vanish modulo 63 unless $t\mid g_i$.
* For $i<R_t$ one has $U_s z=0$ modulo nine.

The first for $t=3$ was just proved. The first implies the second for the same $t$. Indeed if $t\nmid g_i$, then $z$ is zero. Otherwise $i+s<R_s$ and $t\nmid g_{i+s}$. Take the coefficient of $x_J$ at rank $i+s$.

To obtain the first claim for $3t$, work upwards in $i<R_t$ and consider $v_3(g_i)=e$. For an $\ell$-set $P$ put $w_\ell(P)=\sum_{I\cap P=\varnothing}z(I)$. This is the coefficient at $J$ in the row with red part $A\setminus P$. Use the [counting identities](../ranks/ranks.md#counting-operators-on-red-subsets)
$$
 L_sU_s z=\sum_{q=0}^s\binom{g_i}{s-q}U_qL_q z,\qquad
 U_qL_q z=\sum_{\ell=0}^{i-q}(-1)^\ell\binom{i-\ell}{q}U_{i-\ell}w_\ell .
$$
For $1\le q\le s$ the second sum can only receive terms with $3t\mid g_\ell$, by complementation and the increasing-rank induction. For $u=i-\ell$ we have $v_3(u)=v_3(g_i+u)=e$, since $g_\ell=g_i+2u$. Composing $U_s z=0$ with $U_{g_i+u-s}$ gives $\binom{g_i+u}{s} w_\ell=0$ modulo nine after complementation. The binomial has valuation one, so $3\mid w_\ell$. Also $3\mid\binom uq$. Both computations use $v_3\binom nq=v_3(n)-v_3(q)$ for $1\le q\le 3^{v_3(n)}$, by cancelling the factors in the product. Thus all $q>0$ terms vanish modulo nine, including the empty sums for $q>i$. Now $\binom{g_i}s z=0$ modulo nine, so $3\mid z$ and $63\mid z$.

An earlier surviving coefficient array $z_\ell$ contributes $U_u z_\ell$ on this red rank. The second claim gives $\binom us U_u z_\ell=0$ modulo nine, so this contribution vanishes modulo three as well. This proves vanishing of the entire row modulo three, hence modulo 63. The induction is complete.

If a first nonzero rank modulo 63 occurs at $i<K_7$, put $g=g_i$. Then $3\mid g$. If $g\le3G_7/2$, rounding down to a multiple of three gives $g\le3(G_7-1)/2\le(a-1)/2$. Thus $i\ge(a+1)/4$. Otherwise choose the largest power $t$ of three strictly less than $g-G_7$. It is at least three since $G_7\ge7$. Now $i<R_t$, so $3t\mid g$. Also $3t\ge g-G_7>g/3$. Since $g$ is odd, $g=3t$.

For a witnessing blue part $J$ the array $z$ is nonzero modulo three, by the two alternatives above and minimality. We have $U_1z=U_3z=\cdots=U_{t/3}z=0$ modulo nine and $U_tz=0$ modulo three, the last by $U_{2s}U_s=\binom{3s}s U_{3s}$ with multiplier of valuation one. Take a nonzero [pair difference](odd77.md#2-incidence-tests) of greatest order $j$ modulo three. Each difference subtracts the two choices of one member of a disjoint pair, removing both points. Maximality gives a nonzero constant on subsets of size $d=i-j$ of $a-2j=2d+g$ remaining points, since single exchanges connect a rank. Differences commute with $U_l$, so $3\mid\binom{d+l}l$ for every power of three $l$ through $t$. There is room since $l\le g$. By the base-three carry test every digit of $d$ through the $t$ place is two. Hence $i\ge d\ge3t-1=g-1$ and $i\ge(a-1)/3$.

As $K_7\ge(a-1)/3$, this proves the claimed range in every case, using complementation at the other end and the order six of two modulo 63.

## 2. A binary bound without a size cutoff

At rank zero all $d_K$ vanish over the integers. Indeed a nonzero coefficient there would be positive and odd. Adjoining one red point adds only even nonnegative degree-$a$ contributions, by the rank-one congruence, giving an odd power of two larger than one.

Take $\ell$ maximal with $2^\ell-1\le H$. Use $C_0=0$. For $0\le j<\ell$ take $t=2^{\ell-j-1}$, let $c_j$ be the least positive residue of $-t$ modulo six and set $C_{j+1}=C_j+c_j$. We claim
$$
       2^{C_j}\mid d_K \quad\text{whenever}\quad r(K)\le2^{\ell-j}-1.
$$
The base is immediate. Suppose that at some rank $0<r<t$ a coefficient has valuation below $C_{j+1}$. Choose the minimum valuation $s$ at that rank. Then $C_j\le s<C_j+c_j$, and $s=\min(r,h(K))\le r$ for a witness, giving $r\equiv s\pmod6$. At rank $r+t\le2^{\ell-j}-1$, the homogeneous formula gives $2^{C_j}\mid F$ on the entire rank since $r+t\ge C_j$. Its exponents are congruent to $s+t$ modulo six. Any such exponent at most $s$ would be at most $s-c_j<C_j$. Thus $2^{s+1}\mid F$ on that rank. For a witnessing blue part $J$ of size $a-r>0$, extracting its monomial gives $U_t(z/2^s)=0$ modulo two.

Take a greatest nonzero pair difference of $z/2^s$ modulo two. As in Section 1, this yields a nonzero constant on $d$-sets with $0\le d\le r$, forcing $\binom{d+t}t$ even. There is room for the upper sum since $2r+t\le a$. But $d<t$ and $t$ is a power of two, so the binomial is odd. This proves the claim.

The costs alternate between two and four until the final cost five, so $C_j\ge3j-1$. If $k$ is the first red rank of any integer discrepancy, a coefficient with exactly $k$ reds is nonzero by homogeneity and multilinear inversion on each row. Its valuation is at most $k$. Take $j=\lceil(k+2)/3\rceil$, so $C_j>k$ if $j\le\ell$. Thus $k\ge2^{\ell-j}$, also trivial if $j>\ell$. Consequently
$$
               a\le4(H+1)<8\cdot2^\ell\le8k2^{\lceil(k+2)/3\rceil}\le16k2^k.      \tag{1}
$$

## 3. Lifting near the full blue set

Fix a first exceptional red set $I$ of size $k>0$ and put
$$
 m=a-k,\qquad f(Y)=2^{h(I\cup Y)-k},\qquad P=f-1,\qquad V=1/f-1
 \quad(Y\subseteq B).
$$
Use the multilinear extensions of these tables separately. By the [row identities](zeros.md#polynomial-identities-on-one-row), $P$ is homogeneous of degree $m$ and $V$ vanishes to order at least $k$ at the all-twos point. The latter follows because $2^{|Y|}V(Y)$ has degree at most $b-k$ on this row. Also $V$ vanishes to order at least $m$ at zero.

The diagonal $v(z)=V(z,\ldots,z)$ is nonzero. Otherwise $v(1)=0$ would give $P(B)=0$ and hence a zero diagonal for $P$, whereas the uniform average of $V+P=P^2/f$ on the cube is positive. The average equals the sum of the diagonals at $1/2$. The zeros at zero and two therefore give $b\ge m+k=a$. Write $\delta=b-a\ge0$.

For $W\subseteq B$ put $w=|W|$ and $p_W=P(B\setminus W)$. We always have
$$
                         63\mid p_W\quad(w<k),                 \tag{2}
$$
since the complementary input has size $m+w<a$ and we can use reflection. This includes the even middle rank. Congruences with odd moduli are in the dyadic rationals. If $k\le H$, or if $a$ is even and $k\ne a/2$, we have $63\mid P$ everywhere on the row. Then $V\equiv-P$ modulo $63^2$ by $V+P=P^2/f$. Transferring the order at two to one by homogeneity of $P$ gives $63^2\mid p_W$ for $w<k$ by the same row identities. In that case the top values $f(B\setminus W)$ are powers of $2^{378}$, since two has order 378 modulo $63^2$.

Suppose $3^N\mid p_W$ for all $w<c$ with $c\le k$. For any such $W$ put $r=k-w$ and let $v_W$ be the diagonal of $V$ with the bits in $W$ fixed to zero. This restriction loses at most $w$ orders at two by multilinearity. Thus
$$
        v_W(z)=z^m(2-z)^r U(z),\qquad \deg U\le b-w-m-r=\delta .
$$
The quotient is dyadic because the factors removed have unit leading coefficients. By $V+P=P^2/f$ all inputs with fewer than $c-w$ further deletions give zero for $V+P$ modulo $3^{2N}$. Inverting in the deleted bits makes the diagonal vanish to order at least $c-w$ at one in that ring. With $z=1+y$, division by the units $z^m,(1-y)^r$ gives
$$
 U(1+y)\equiv-p_W(1-y)^{-r}\pmod{3^{2N},y^{c-w}} .
$$
Comparing coefficients yields
$$
         3^{2N}\mid p_W\binom{r+t-1}{t}\qquad(\delta<t<c-w).       \tag{3}
$$

Fix any power $T$ of three strictly greater than $\delta$. Start with $N_0=2$ by (2), or $N_0=4$ in the strengthened case. For $j\ge1$ set
$$
 N_j=2N_{j-1}-\lfloor\log_3(j+2)\rfloor .
$$
We claim $3^{N_j}\mid p_W$ whenever $w<k-jT$. Take $c=k-(j-1)T$ and the largest power $t$ of three strictly less than $c-w$. Then $t\ge T$ and $r\le3t+(j-1)T\le(j+2)t$. Factoring the binomial, or counting carries on adding $t$ to $r-1$, gives
$$
 v_3\binom{r+t-1}{t}=v_3\left(\left\lfloor\frac{r-1}t\right\rfloor+1\right)
 \le\lfloor\log_3(j+2)\rfloor .
$$
Indeed in the product of the $t$ consecutive numerators, the only multiple of $t$ is $t\lceil r/t\rceil$, and all smaller powers occur with the same counts as in $t!$. Equation (3) proves the claim. For $j\ge1$ we have $N_j\ge2^{j-1}+j+1$ by induction, using $N_1\ge3$ and $\lfloor\log_3(j+2)\rfloor\le j-1$ for $j\ge2$.

In particular when $k\ge jT+\delta+2$, for every $w\le\delta+1$ the values $f(B\setminus W)$ are integral powers, possibly negative, of the common base
$$
               Q=2^{\lambda},\qquad \lambda=2\cdot3^{N_j-1}.   \tag{4}
$$
Here two has order $2\cdot3^{N-1}$ modulo $3^N$, since cubing raises $v_3(4^{3^i}-1)$ by exactly one at each step.

## 4. When a common base excludes a discrepancy

It suffices that for $w\le\delta+1$ all the indicated values are powers of some integer $Q>b$. As in the [deletion argument](oddwide.md#6-deletion-counts-and-a-derivative), take $Y=B\setminus W$ with $w\le\delta$. Homogeneity gives
$$
             \sum_{x\in Y} f(Y\setminus\{x\})=m+(|Y|-m)f(Y).
$$
Both sides are sums of $|Y|<Q$ powers of $Q$. Shifting away negative exponents, uniqueness of base-$Q$ expansion gives equal multisets. Taking reciprocal discrepancies therefore gives
$$
             \sum_{x\in Y} V(Y\setminus\{x\})=(|Y|-m)V(Y).
$$
Averaging over deletions up to $w=\delta+1$ now gives the averages $V(B)\binom{b-m}w/\binom bw$, exactly those of $V(B)$ times a fixed degree-$m$ monomial. The diagonal is the sum over deletion sizes of these averages times $\binom bw z^{b-w}(1-z)^w$. Hence $v(z)-V(B)z^m$ vanishes to order at least $\delta+2$ at one.

The polynomial $zv'(z)-mv(z)$ is nonzero because $v$ is nonzero and vanishes at two. Its orders at zero, one and two are at least $m+1,\delta+1,k-1$, respectively. They sum to $b+1$, impossible for degree at most $b$.

## 5. A threshold for any gap

Assume $\delta\ge0$. Take $T=3^u$ least with $T>\delta$, and set
$$
 K=\max\left(7,\, T(3+\lceil\log_2(u+1)\rceil)\right).
$$
A sufficient condition for a split is
$$
                     a\ge8(K-1)2^{\lceil(K+1)/3\rceil}.          \tag{5}
$$
Indeed a counterexample would give $k\ge K$ by (1). Put $n=\lfloor k/T\rfloor$ and $j=n-2\ge1$. We have $k-jT\ge2T\ge\delta+2$ and
$$
 N_j-1\ge2^{n-3}+n-2\ge u+n-1>\log_3 k,
$$
since $k<(n+1)3^u$ and $3^{n-1}>n+1$ for $n\ge3$. Equation (4) gives $\lambda>2k$. But
$$
       b<16k2^k+k<4^k \qquad(k\ge7,\ \delta\le k),
$$
by (1) and induction from seven. Section 4 gives the contradiction. This works for every fixed gap, with negative gaps already excluded for a discrepancy. If $\delta=o(\log a/\log\log\log a)$ is nonnegative, then $T\le3\delta+1$, $u=O(\log\log a)$ and $K=o(\log a)$. Thus (5) holds eventually as well.

## 6. Explicit ranges with smaller thresholds

For even $a$ use the last applicable column.

| $n$ |82|90|102|138|150|178|202|302|370|406|424|600|734|960|1200|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $D$ |16|18|20|22|24|27|28|32|34|35|36|40|42|43|44|
| $L$ |16|17|19|21|23|26|27|31|33|34|35|39|41|42|43|

We claim $k\ge D$ for any counterexample and a fixed split for $b<a+L$. For odd $a\ge2397$ use the last column as well. In these cases we have agreement modulo 63 on ranks through $n/2-1$, by the even theorem or $H\ge599$ in the odd case.

**Finite computation.** Use the [binary valuation test](oddwide.md#3-the-binary-calculation-with-two-possible-step-sizes) with singleton residue sets $\{r\bmod6\}$ for $0\le r\le n/2-1$. Run the updates at $1\le r<n/2-1$. The red ground set has size $a\ge n$ and the blue monomials at rank $r$ have size $a-r$. Every test uses $2r+t+u\le n$ and an available rank $r+t$, so no rank outside the stated interval is assumed correct. The [checker](allgaps.py) calls [the exact binomial replay](oddwide.py) for all columns. It proves that rank one has no nonzero coefficients and that every nonzero coefficient of red rank $1\le r<D$ has valuation at least $r$.

Suppose $k<D$. Then $2\le k\le43$ and the degree-$m$ coefficients of $P$ are nonnegative, since a negative one would give valuation below $k$. Also $k<n/2$ so the top values for zero and one deletion are powers of $2^{378}$. Every variable used lowers $f(B)$ on deletion by at least $(1-2^{-378})f(B)$. The drops sum to $m(f(B)-1)$. Since $m\le a<16\cdot43\cdot2^{43}<2^{377}$ by (1), fewer than $m+1$ variables occur. Only one monomial is possible. Then $V$ is a nonzero multiple of it, contradicting vanishing at two. This proves $k\ge D$.

Assume now $0\le\delta<L$.

**Even $82\le a<1200$.** For $k\ne a/2$ and $k\ge\delta+2$ apply Section 4 with $Q=2^{378}$. The only boundary $k=\delta+1$ has $a\le88$, $k=16$ and $\delta=15$. The entire row takes powers of 64 for $f$. By the [minimal maximizer estimate](zeros.md#three-zeros), all exponents of $f$ are between $-k$ and $64m/63<378$. Thus for $w<k$ the top powers of $2^{378}$ must be one. The [three-zero criterion](zeros.md#three-zeros) gives $b\ge a+k$, a contradiction.

For $k=a/2$ put $\delta_0=L-1$, take $T$ the least power of three greater than $\delta_0$ and fix $w\le\delta+1$. Then $r=k-w\ge n/2-\delta_0-1$. For $r>T$ choose the largest power $t$ of three below $r$. This gives $\delta<t<r$ and $v_3\binom{r+t-1}t\le1$ since $r\le3t$. For the remaining short intervals $n/2-\delta_0-1\le r\le T$ the checker finds a $t$ with $\delta_0<t<r$ and the same valuation bound. Thus (3) with $c=k,N=2$ gives $27\mid p_W$. Use Section 4 with $Q=2^{18}>b$.

**Even $a\ge1200$ or odd $a\ge2397$.** Here $k\ge44$ and $\delta\le42$, so $b<4^k$ as in Section 5. Through $k=599$ the entire row agrees modulo 63. For $44\le k\le124$ use $Q=2^{378}$. For $125\le k\le599$ take $T=81$ and one lift from $N_0=4$ to $N_1=7$. We have $k-81\ge44$ and $\lambda=1458>2k$. For $k\ge600$ use $N_0=2$ and $j=\lfloor(k-44)/81\rfloor\ge6$. Then $k-jT\ge44$, $N_j\ge j+3$ and
$$
          3^{N_j-1}\ge3^{j+2}>81j+124\ge k .
$$
The strict inequality follows by induction from $j=6$. In each case Section 4 applies.

**Remaining odd caps.** For $83,85,87$ the [earlier odd argument](odd87.md) gives the required $b<a+16$. For odd $89\le a<2397$ this is already within the [previous finite range](oddwide.md). This finishes the proof.

## Reproduction

Run **python -B allgaps.py** in this directory with Python 3.10 or newer and the adjacent [oddwide.py](oddwide.py). The program checks the 15 finite rank calculations, short middle intervals and scalar cutoffs. To repeat the earlier odd computations use [odd87.py](odd87.py) and [oddwide.py](oddwide.py) with their linked dependencies. The calculations check finite steps only. The infinite ranges follow from the arguments above.
