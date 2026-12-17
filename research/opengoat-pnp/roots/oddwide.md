# A range of odd caps via two congruences and the reciprocal on deleted sets

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the mathematical argument and the arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $a$ be odd, $89\le a\le2^{36}$, $b\ge0$, and $|X|=a+b$. Suppose each $S\subseteq X$ has an integer exponent $0\le h(S)\le |S|$ and the multilinear degrees of $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$ in the membership bits are at most $a,b$. Let $A$ consist of points with singleton exponent one, $B=X\setminus A$, and $r(S)=|S\cap A|$. We call the points of $A$ red and those of $B$ blue.

**Small-input hypothesis.** Assume $h(S)=r(S)$ whenever $|S|<a$.

**Theorem.** There are exactly $a$ reds. If a discrepancy exists, let $k$ be the least possible red count of such an input. Take the last applicable column in the table. Then $k\ge D$ and $b\ge a+L$.

| Lower threshold for $a$ | 89 | 189 | 217 | 301 | 341 | 391 | 611 | 731 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $D$ |16|18|19|20|22|23|25|26|
| $L$ |16|18|19|20|22|22|24|25|

Thus there is a fixed split for $b<a+L$. The first-rank estimate applies for arbitrary $b$. The proof uses a bounded number of rank calculations, independent of the number of blue coordinates. For $a\ge731$ only ranks through 340 are needed for the binary test.

## 1. An odd deletion sum fixes the red count

Put $p=|A|$. By [small-input interpolation](../higher/powers.md#1-interpolation), $p\le a$, $p\equiv a$ modulo three and
$$
 D_F=F-2^r=\sum_{|K|=a} d_K x_K,\qquad
 F(S)+F(S^c)\equiv 2^{r(S)}+2^{a-r(S)}\pmod{63}.
$$
Here $x_K$ is the product of the membership bits in $K$.

Suppose $p<a$. On the blue cube write $f=F$. Then $f-1$ is homogeneous of degree $a$ and its coefficients are nonnegative by evaluation at the blue $a$-sets. The multilinear extension $H$ of $1/f$ vanishes at the all-twos point to order at least $|B|-b=a-p\ge3$ by [expansion at two](zeros.md#polynomial-identities-on-one-row). Thus $f$ cannot be constant and $f(B)>1$. By homogeneity,
$$
             \sum_{x\in B} f(B\setminus\{x\})=a+(|B|-a)f(B).
$$
The right side is odd. Some summand is therefore one. By nonnegativity $f$ equals one everywhere with that bit absent, so $H=1+x_x Q$ with $Q$ independent of that bit. At the all-twos point $H=0$ forces the corresponding first derivative to be $-1/2$, a contradiction. This proves $p=a$. The parity argument itself has no upper cutoff on odd $a$.

The sums of unordered pairs from $1,2,4,8,16,32$ are distinct modulo 63 by their binary representations and the range $[2,64]$. Thus on red rank $j$ the discrepancy $D_F$ is either zero or $c_j=2^{a-j}-2^j$ modulo 63. Call the latter a flip. The two outcomes are distinct since $a$ is odd. Also $D_F(S^c)\equiv-D_F(S)$ modulo 63.

## 2. How far the two congruences reach

Define
$$
 K_7(a)=\frac{a-G_7(a)}{2},\qquad
 G_7(a)=\max\{7^e:e\ge0,\ 3\cdot7^e-2\le a\}.
$$
We claim that all rows of red rank below $K_7(a)$ vanish for $D_F$ modulo seven. In particular $K_7(a)\ge(a-1)/3$.

Use the [incidence and pair-difference tests](odd77.md#2-incidence-tests). At the first red rank $j$ of a nonzero coefficient modulo seven, if one exists, fix a blue $(a-j)$-set witnessing it. Denote the array of coefficients on red $j$-sets with that blue part by $z$. Write $U_t,L_t$ for summing entries on subsets and supersets $t$ ranks away, respectively. The gap $g=a-2j$ is positive and all $L_t z$ with $t>0$ vanish by complementation and inclusion-exclusion. The [base-seven argument](odd77.md#3-bounding-the-gaps) gives $g=7^e$. Indeed $3\nmid g$ and $U_s z=0$ if $1\le s\le g$ and $3\mid g-2s$, forcing $7\mid\binom gs$ by $L_sU_s$. If the base-seven digit sum exceeds one, choosing one or two of the available powers of seven gives such an $s$ with $\binom gs$ a unit.

Take a nonzero pair difference of greatest order $j-l$ modulo seven. It gives a nonzero constant on $l$-sets of $g+2l$ remaining points. For each $0\le v<e$ we have $U_{2\cdot7^v}z=0$. Pair differences commute with the upper sums, so
$$
                  7\mid\binom{l+2\cdot7^v}{2\cdot7^v}.
$$
This forces digit $v$ of $l$ to be at least five by the base-seven carry test. In particular $7^v\le l$. Differences also commute with lower sums, since terms using both members of a pair cancel. Thus $L_{7^v}z=0$ gives
$$
                   7\mid\binom{g+l+7^v}{7^v}.
$$
Digit $v$ of $g+l$, hence of $l$, is six. Thus $j\ge l\ge g-1$ and $a\ge3g-2$, proving the claim. The carry tests here and below follow by expanding $(1+x)^N$ modulo a prime $p$ with $(1+x)^p=1+x^p$.

In our range $K_7\ge41$. We also claim that all rows below rank $q$ vanish modulo 63, where $q=35$ for $89\le a\le95$ and $q=26$ otherwise. Suppose the first flipped coefficient has rank $i<q$. Then $g=a-2i>9$ and $3\mid g$, since $i<K_7$. For a witnessing blue part use the zero-one indicator $z$ of flips on the red $i$-sets. We have
$$
           9\mid g,\qquad L_tz=0\ (1\le t\le i),\qquad
           U_1z=U_3z=0\pmod9 .
$$
These are exactly the local deductions in [the earlier gap proof](odd77.md#3-bounding-the-gaps). The hypotheses needed there hold because $i+4<K_7$, so ranks $i+1,i+2,i+4$ vanish modulo 63 by their flip residues being units modulo seven. In particular the $U_1$ identity first gives $9\mid g$ and then $g\ge27$. As $U_6U_3=84U_9$, also $U_9 z=0$ modulo three. If $j$ is the greatest nonzero order of a pair difference modulo three, the carry tests at $1,3,9$ give $i-j\equiv26$ modulo 27. This already excludes $i<26$.

For $89\le a\le95$ the remaining possibility has $g=27$, $i-j=26$, $j\le8$. Let $j'$ be the greatest order of a difference nonzero modulo nine, using order zero if needed. Then $j'\ge j$. By [pair-difference representation](cap25.md#2-a-small-degree-extension-from-one-rank) a degree-at-most-$j$ polynomial $Q$ represents $z$ on its rank modulo three. Lifting its coefficients to integers, $Q^3$ represents $z$ modulo nine since $z$ is binary. Hence $j'\le3j$.

If $j'=j$, the resulting constant on 26-sets modulo nine is a unit, impossible since $L_9 z=0$ and $\binom{62}9\equiv6$ modulo nine. If $j'>j$, the resulting constant modulo nine is divisible by three and nonzero. Divide this difference by three and work modulo three. The equations for $U_1,U_3$ give $i-j'\equiv8$ modulo nine. With $i-j'<26$ this leaves 8 or 17. At 17 the lower sum $L_9$ has multiplier $\binom{53}9$, a unit modulo three. Thus $i-j'=8$, forcing $j'=j+18>3j$. This proves the second claim.

## 3. The binary calculation with two possible step sizes

We prove that $Z_1$ is infinite and $Z_r\ge r$ for $1\le r<D$, where $Z_r$ bounds the two-adic valuation of each nonzero $d_K$ with $r$ reds. Infinity means there is no such coefficient. This part uses the [binary valuation test](../binary/binary.md#2-an-integer-test-for-a-binary-array) on a red rank.

For the 50 odd caps $89\le a\le187$, put $n=a$ and use all ranks $0\le r\le a$. The allowed exponent residues $T_r$ modulo six are contained in $\{r,a-r\}$ reduced modulo six. Use the singleton $\{r\bmod6\}$ if $\min(r,a-r)<q$ or if $\min(r,a-r)<K_7$ and $3\nmid a-2r$. This uses Section 2 and complementation. Test coefficient ranks $1\le r<K_7$.

For each larger threshold $a_0$ only ranks through $R$ are used, with the following parameters.

| $a_0$ |189|217|301|341|391|611|731|
|---|---:|---:|---:|---:|---:|---:|---:|
| $R$ |69|83|125|145|170|280|340|

For every $a\ge a_0$ we have $K_7(a)>R$. Indeed if $G_7>R+1$ then $K_7\ge G_7-1>R$. Otherwise $2R+2+G_7\le a_0$ by the table. Set $n=2R+1\le a$. Take $T_r=\{r\bmod6\}$ for $r<26$ or $3\nmid a-2r$, and $T_r=\{r,r+3\}$ reduced modulo six otherwise. Test $1\le r<R$ and run separately for each possible residue of $a$ modulo three. Here $n$ only limits the size of the tests. The actual red ground set still has size $a$ and at rank $r$ the fixed blue part has size $a-r$.

Here are the update rules in both calculations. Initialize $Z_r$ and a lower bound $L_r$ on all exponents at rank $r$ to $\min T_r$. Set $Z_0$ to infinity by [the zero-red argument](../higher/lift.md), which uses only agreement modulo 63 at ranks zero and one. On a tested rank $r$, the exponents are congruent to $r$ modulo $p=6$ for a singleton $T_r$ and modulo $p=3$ otherwise. For finite $Z_r=s$ fix a blue part $J$ and mark the red $r$-sets where the coefficient has valuation exactly $s$, giving an array $N$. Then
$$
                2^{-s}d_{I\cup J}\equiv \pm N(I)\pmod{2^p}.
$$
Indeed the valuation is the smaller of two exponents congruent modulo $p$. The sign on marked entries is positive if $s<r$, negative if $s=r$, and larger valuations are at least $s+p$.

The coefficient at $J$ in the row of rank $r+t$ gives $U_tN=0$ modulo $2^h$ when $h=\min(p,L_{r+t}-s)>0$. For each possible highest nonzero difference order $j$ of $N$ modulo two, the checker tries the [integer test, equation (1)](../binary/binary.md#2-an-integer-test-for-a-binary-array) with $t\ge1$, $u\ge0$, $t+u\le n-2r$ and $r+t$ in the available range. Explicitly, put $d=r-j$ and
$$
              M_l=\binom{d+t-l}t\binom{d+t+u-l}u,\qquad b_0=v_2(M_0).
$$
The test excludes $j$ if $b_0<h$ and $2^{b_0+1}$ divides $2^{\lceil l/j\rceil}M_l$ for $1\le l\le\min(d,b_0j)$, with no second condition when $j=0$. Indeed the chosen difference of $N$ has a representative with odd constant and coefficients of degree $l>0$ divisible by $2^{\lceil l/j\rceil}$ by the cited lemma. After the upper sum and a further sum over $u$ extra points the constant cannot cancel. The extra points only aggregate the already established congruences at rank $r+t$.

If all $j=0,\ldots,r$ are excluded, $Z_r$ increases by $p$ or becomes infinite if $s=r$. After each pass, round $\min(r,Z_0,\ldots,Z_r)$ up to the least integer whose residue belongs to $T_r$ to obtain the next $L_r$. This is valid by the homogeneous formula for $F-2^r$. The [checker](oddwide.py) verifies the asserted bounds within fourteen passes and repeats each successful valuation comparison with exact binomial coefficients. No inference uses a failure to find a witness.

## 4. The first exceptional integer row

Suppose some integer value differs from the fixed split and take an exceptional red set $I$ of least size $k$. By Section 3 and the initial step $k\ge2$. Put
$$
 m=a-k,\qquad f(Y)=2^{h(I\cup Y)-k},\qquad
 P=f-1,\qquad V=1/f-1,\qquad Y\subseteq B.
$$
As in [the row identities](zeros.md#polynomial-identities-on-one-row), $P$ is homogeneous of degree $m$ and $V$ has order at least $k$ at the all-twos point. Each $f$ is either one or $2^{a-2k}$ modulo 63. Hence $V\equiv-2^{2k-a}P$ modulo 63. By homogeneity this gives
$$
              f(B\setminus W)\equiv1\pmod{63}\qquad(|W|<k).     \tag{1}
$$
All odd-modulus congruences permit dyadic denominators. If $k<K_7$, we also have $7\mid P$, so $V+P=P^2/f$ gives $V\equiv-P$ modulo 49. Then (1) holds modulo 49 as well. The orders of two modulo 63 and 49 are six and 21, so these top values of $f$ are powers of $2^{42}$, allowing negative exponents.

If $k<D$, then $k<K_7$ and the degree-$m$ coefficients of $P$ are nonnegative by $Z_k\ge k$. For each variable used, deleting it from $B$ lowers $f(B)$ by at least $(1-2^{-42})f(B)$. The drops total $m(f(B)-1)$. Thus fewer than $m+1$ variables occur, since $m\le2^{36}$. There could be only one nonzero coefficient. But then $V$ is also a nonzero multiple of that single monomial, contradicting $V(\mathbf2)=0$. This proves $k\ge D$.

The diagonal $v(z)=V(z,\ldots,z)$ is nonzero. Otherwise $v(1)=0$ gives $P(B)=0$ and hence $P(z,\ldots,z)=0$, whereas $v(1/2)$ must then be the strictly positive average of $V+P=P^2/f$ on the cube. Since $v$ has zeros of orders at least $m,k$ at zero and two, $b\ge a$.

## 5. Lifting the congruence on deleted sets

Assume for contradiction that $\delta=b-a<L$. We will show that for $0\le w\le\delta+1$ there is a choice $M_w\in\{42,54\}$ such that all values $f(B\setminus W)$ with $|W|=w$ are powers of $2^{M_w}$. In this step suppose $k\ge\delta+2$. The remaining boundary $k=\delta+1$ will be treated separately. For $k<K_7$ the result already follows from Section 4.

For $k\ge K_7$ put $r=k-w$. On the subcube with $W$ deleted take the diagonal $v_W$ of $V$ and put $p_W=P(B\setminus W)$. Its degree is at most $b-w$. The order at two decreases by at most $w$ by multilinearity. Thus
$$
         v_W(z)=z^m(2-z)^r U(z),\qquad \deg U\le\delta.
$$
By (1), $V+P=P^2/f$ vanishes modulo $63^2$ on all sets obtained by fewer than $r$ additional deletions. Therefore $v_W(z)+p_W z^m$ vanishes to order at least $r$ at one modulo $63^2$, by multilinear inversion in the deleted bits. Writing $z=1+y$ gives
$$
       U(1+y)\equiv-p_W(1-y)^{-r}\pmod{63^2,y^r}.
$$
Division by $z^m$ here uses its unit constant at $y=0$. All polynomial coefficients are dyadic since the factors removed from $v_W$ have unit leading coefficients. It follows that
$$
                63^2\mid p_W\binom{r+t-1}{t}\qquad(\delta<t<r).  \tag{2}
$$

We claim some $t$ in (2) gives a unit modulo three or modulo seven, with the choice independent of $W$ at fixed $w$. In the ranges $a<217$, $217\le a<611$, $a\ge611$ respectively we have
$$
        (\delta\le17,\ r\ge23),\quad
        (\delta\le21,\ r\ge62),\quad
        (\delta\le24,\ r\ge145)
$$
by $k\ge K_7$ and the bounds in Sections 2–3. The checker tests $r\le7\delta+1$ directly. For larger $r$, take a prime $p=3$ or 7 and the smallest power $P_0$ of $p$ with $P_0\ge r$. If $P_0>r+\delta$, there is an eligible $t$ with no carry on adding $t$ to $r-1$ in base $p$. Indeed $Q=P_0/p$ satisfies $\delta<Q<r$. If the leading digit of $r-1$ is below $p-1$ take $t=Q$. Otherwise take $t=P_0-r$, the digitwise complement of $r-1$, which lies strictly between $\delta$ and $r$. This proves the claim because in each indicated range the interval $[r,r+\delta]$ cannot contain both a power of three and a power of seven. The checker compares just the two short power lists through $2^{36}+24$.

For a unit modulo three, (2) gives $81\mid p_W$, hence exponent divisible by 54. For a unit modulo seven it gives $49\mid p_W$, hence exponent divisible by 42 using (1). This proves the promised statement.

## 6. Deletion counts and a derivative

Let $k\ge\delta+2$ and take $T=B\setminus W$ with $w=|W|\le\delta$. Write $f(T)=2^u$ and $s=M_{w+1}$. The homogeneous deletion identity is
$$
       \sum_{x\in T}f(T\setminus\{x\})=m+(|T|-m)2^u.             \tag{3}
$$
We first check that $s\mid u$ even if the two adjacent bases differ. Otherwise reducing (3) modulo $2^s-1$ gives
$$
           \frac{2^s-1}{2^{\gcd(s,u)}-1}\ \mid\ |T|-m .
$$
The divisor exceeds $2^{36}$ since $u$ is a multiple of the other exponent in $\{42,54\}$. For $s=42$ the gcd is at most six and for $s=54$ it is at most 18. Here $|T|-m=k+\delta-w$ is positive. If there is any flip on this row then $k<a/2$ by complementation and minimality, so $|T|-m<2^{36}$. If there is no flip then $63\mid P$ on the whole row, so $V\equiv-P$ modulo $63^2$ and the same transfer as (1) makes every top exponent divisible by 378, already a multiple of both 42 and 54.

Both sides of (3) are now sums of $|T|<2^{42}$ powers of the same base $2^s$. Uniqueness of the base expansion, shifting away any negative exponents, forces the multiset on the left to consist of $m$ ones and $|T|-m$ copies of $f(T)$. Taking reciprocal discrepancies gives
$$
         \sum_{x\in T}V(T\setminus\{x\})=(|T|-m)V(T).
$$
Consequently $v(z)$ agrees with $V(B)z^m$ to order at least $\delta+2$ at one. Indeed the average of $V$ after $w\le\delta+1$ deletions is $V(B)\binom{b-m}w/\binom bw$ by iteration. These are precisely the corresponding averages of $V(B)$ times any fixed degree-$m$ monomial. In the diagonal expansion at $z=1$ the first $\delta+2$ coefficients depend only on those averages.

The polynomial $zv'(z)-mv(z)$ therefore vanishes to orders at least $m+1,\delta+1,k-1$ at zero, one and two respectively. It is nonzero since $v$ is nonzero and cannot be a single degree-$m$ monomial by its zero at two. Its degree is at most $b$ while the required orders sum to $a+\delta+1=b+1$. This is impossible.

Finally if $k=\delta+1$ then $k=D=L$, so $a\le390$, $k\le22$ and $k<q$. Hence $63\mid P$ everywhere and all top exponents are multiples of 378 as above. They are at least $-k$ and at most $64m/63<378$ by [the minimal maximizer estimate](zeros.md#three-zeros) for powers of 64, using $m\le340-16$ or $m\le390-22$ according to the table. Thus $f(B\setminus W)=1$ for every $|W|<k$. The [three-zero criterion](zeros.md#three-zeros) gives $b\ge a+k$, also impossible. Since $k\ge D\ge L>\delta$ this exhausts the cases.

## Reproduction

Run **python -B oddwide.py** with Python 3.10 or later. The [checker](oddwide.py) uses only the standard library. It verifies the two finite rank calculations, the small binomial exceptions, the prime-power comparisons, the mixed-base divisors and the numerical cutoffs. It does not formalize the algebraic proof or enumerate the original Boolean tables.
