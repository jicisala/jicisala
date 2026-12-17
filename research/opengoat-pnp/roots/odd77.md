# Locating the first change at odd caps 49 through 77

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and its arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $a$ be odd, $49\le a\le77$, $b\ge0$, and $|X|=a+b$. For each $S\subseteq X$ let $h(S)$ be an integer in $[0,|S|]$. Suppose $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear degrees at most $a,b$ in the membership bits. Let $A$ be the red coordinates, those with singleton exponent one, $B=X\setminus A$, and $r(S)=|S\cap A|$.

**Small-input hypothesis.** Assume $h(S)=r(S)$ for $|S|<a$.

**Theorem.** We have $|A|=a$. If there is any discrepancy, let $i$ be the least number of reds in such an input. Then
$$
             a-2i\in\{3,9\},\qquad b\ge a+i.
$$
In particular there is a fixed split whenever $b<a+(a-9)/2$, including $a=49,b\le68$ and $a=77,b\le110$. The restriction on the first red rank holds for arbitrary $b$.

This extends the [odd-cap result through 47](odd.md). We use pair differences to test the gap 49 modulo seven and the larger gaps modulo nine. We also give a way to handle rows whose maximum might reach $2^{42}$.

## 1. The red count

By [small-input interpolation](../higher/powers.md#1-interpolation), $p=|A|\le a$, $p\equiv a\pmod3$, and
$$
 D=F-2^r=\sum_{|K|=a}d_K x_K,\qquad
 F(S)+F(S^c)\equiv 2^{r(S)}+2^{a-r(S)}\pmod{63}.
$$
Here $x_K$ is the product of the bits in $K$. The sums of unordered pairs from $1,2,4,8,16,32$ are distinct modulo 63 by binary expansion and the range $[2,64]$. Thus at red rank $k$, $D$ is zero or $c_k=2^{a-k}-2^k$ modulo 63. Call the latter a flip. The residues differ since $a$ is odd. All congruences with powers of two in denominators use odd moduli.

Suppose $p<a$. On the blue cube write $f=F$, $P=f-1$, $H=1/f$, with each function extended multilinearly. As $G=2^{|S|}H$ there, $H$ vanishes to order at least $|B|-b=a-p\ge3$ at the all-twos point by the [expansion at two](zeros.md#polynomial-identities-on-one-row). On that cube $H-1\equiv-2^{-a}P$ modulo 63 by the two possible values of $f$ modulo 63. Thus all first derivatives of $P$ vanish modulo 63 at the all-twos point and by homogeneity at the all-ones point. In particular $f(B)\equiv f(B\setminus\{v\})$ modulo 63 for each blue $v$.

Every coefficient of $P$ is nonnegative by its value at the corresponding $a$-set. Each variable occurring in $P$ therefore strictly decreases $f(B)$ on deletion and decreases it by at least $(63/64)f(B)$ since two has order six modulo 63. The total decrease is $a(f(B)-1)$. Thus fewer than $64a/63<a+2$ variables occur. The function $H$ depends on at most $a+1$ variables and equals one on all sets smaller than $a$. Its diagonal polynomial is consequently
$$
                    H(t,\ldots,t)=1+u t^a+v t^{a+1}.
$$
This cannot have a triple zero at two. The first two derivatives there would force $u=v=0$. This proves $p=a$, so $|B|=b$ and $D(S^c)\equiv-D(S)$ modulo 63.

## 2. Incidence tests

For a fixed blue $(a-k)$-set $J$ let $z(I)=d_{I\cup J}$ on red $k$-sets. Write $U_t$ for summation over subsets $t$ ranks below the target and $L_t$ for summation over supersets $t$ ranks above it. The coefficient of $x_J$ in a red $(k+t)$-row of $D$ is $U_tz$. We use the [incidence identities](../ranks/ranks.md#counting-operators-on-red-subsets)
$$
 L_sU_s z=\sum_{q=0}^s\binom{a-2k}{s-q}U_qL_qz,\qquad
 U_tU_s z=\binom{s+t}sU_{s+t}z
$$
for $k\le a/2$, interpreting unavailable lower ranks as zero.

Take the least red rank $k$ of a nonzero coefficient modulo seven or modulo 63, when one exists. Then $g=a-2k>0$ since the complement of its input must also contain a nonzero coefficient at this modulus. We have $L_qz=0$ for $1\le q\le k$ at the chosen modulus. Indeed all red rows at ranks less than $k$ vanish, hence so do their complements. The coefficient at $J$ in the complementary row to any red set $P$ of size less than $k$ is the sum of $z$ on sets disjoint from $P$. Inclusion-exclusion on subsets of a fixed $(k-q)$-set proves the claim.

We will use the following test over a prime field. For a nonzero array $z$ choose the greatest order $j$ of any nonzero iterated pair difference, allowing order zero. One difference compares sets obtained by adjoining either of two points to a common background. Iterated differences use disjoint pairs. Put $d=k-j$. The resulting function on $d$-sets of the remaining $a-2j=g+2d$ points is constant and nonzero by maximality and exchange connectivity. Differences commute with upper sums on the remaining points because terms selecting neither member of the pair cancel. Thus for $t\le g+d$,
$$
                 U_t z=0\quad\Longrightarrow\quad
                 \binom{d+t}{t}=0
                 \quad\text{in the field}.                  \tag{1}
$$
This test needs no lower sums.

## 3. Bounding the gaps

First work modulo seven. At the least nonzero rank $k$ choose $J$ witnessing nonvanishing. Then $3\nmid g$ by the formula for $c_k$. For $1\le s\le g$ with $3\mid g-2s$ the entire row of rank $k+s$ vanishes modulo seven. Thus $U_s z=0$ and the incidence identities give $7\mid\binom gs$. The [base-seven digit argument](odd.md#the-first-two-residue-tests) implies $g$ is a power of seven. Indeed the base-seven digit sum is congruent to $g$ modulo three. If this sum is two modulo three take $s$ to be one available power of seven. If it is one modulo three and greater than one take two available powers, allowing repetitions within the digit counts. Either choice gives $3\mid g-2s$ with $\binom gs$ a unit, by expanding $(1+x)^g$ modulo seven.

If $g=49$, then $k\le14$. But $U_{14}z=0$ since $49-28=21$ is divisible by three. In (1) $\binom{d+14}{14}$ is a unit for every $0\le d\le14$ since adding 14 entails no base-seven carry. This excludes 49. Hence all rows with gap greater than seven vanish modulo seven, also when no coefficient survives at that modulus.

Now let $i$ be the first red rank with a flipped coefficient, if any, and put $g=a-2i$. If $3\nmid g$ then $c_i$ is a unit modulo 63, so $g\le7$. Here $i>0$ and $a-i+1\le43$. Fix the blue part $J$ witnessing a flip and let $z$ now be the indicator of flipped red $i$-sets at $J$. We have $L_1z=0$ modulo 63 by division by $c_i$. But deleting one red point from a witness gives a positive lower count at most $a-i+1$, impossible.

Thus $3\mid g$. For each fixed blue part the coefficient array is now $7\cdot2^i z$ modulo 63 for the corresponding indicator $z$. We have $L_qz=0$ for $q>0$ modulo nine. Suppose $g>9$. Rank $i+1$ vanishes modulo 63 since its gap is greater than seven and its flip residue is a unit modulo seven. Consequently $U_1z=0$ modulo nine. Taking a nonzero $z$, the identity for $L_1U_1$ implies $9\mid g$. Also a positive upper count is at least nine, giving $i\ge8$. Thus $27\le g\le61$ and $i\le25$.

We next prove $U_3z=0$ modulo nine. The rows at $i+1,i+2,i+4$ vanish modulo 63 because their gaps exceed seven and are prime to three. Set $k=i+3$. For an arbitrary blue $(a-k)$-set take the array $z'$ of **coefficients** at red rank $k$, working modulo nine. We have $U_1z'=0$ from rank $k+1$. For a red $\ell$-set $P$ write $w_\ell(P)$ for the sum of $z'$ on sets disjoint from $P$. For $\ell<k$ only $\ell=i$ can contribute by complementation. At $\ell=i$ these sums are entries of $U_{g-3}z'$, so $(g-3)w_i=0$ by $U_{g-4}U_1z'=0$. Thus $3w_i=0$. Inclusion-exclusion gives
$$
 U_1L_1z'=\sum_{\ell<k}(-1)^\ell(k-\ell)U_{k-\ell}w_\ell=0\pmod9.
$$
It follows that $(g-6)z'=0$ modulo nine, so $z'=0$ modulo three. The contributions from rank $i$ also vanish modulo three because $3U_3z=U_2U_1z=0$ modulo nine. All other lower contributions vanish modulo 63. Thus rank $k$ vanishes modulo three, hence modulo 63 since $c_k$ is a unit modulo three. Taking the original blue coefficient proves $U_3z=0$ modulo nine.

Now $U_6U_3z=84U_9z$ gives $U_9z=0$ modulo three. Apply (1) to a nonzero indicator over the field of three elements, with $t=1,3,9$. In each case adding $t$ to $d$ must cause a base-three carry by the same binomial expansion argument. Thus the three low ternary digits of $d$ are all two, giving $d\ge26$. This contradicts $d\le i\le25$. The first flipped rank, if it exists, has gap three or nine.

## 4. Earlier rows over the integers

Suppose there is a discrepancy over the integers and let $k$ be its least red rank. A flipped coefficient already witnesses a discrepancy. We show $k$ itself has a flipped coefficient. Otherwise all coefficients up through $k$ vanish modulo 63. Also every row of rank less than 20 vanishes modulo 63 by Section 3.

At rank zero suppose a blue $a$-set has $F>1$. Its coefficient in $D$ is positive and odd. Adjoining one red point gives an odd value of $F$ greater than one, impossible, because the other contributions are nonnegative and even by the rank-one congruence. This proves the zero-red row exact by homogeneity. For $k>0$ and $a-k\le63$ the [integer recovery lemma](../higher/lift.md) applies directly.

It remains to consider $1\le k\le13$ with $m=a-k\ge64$. On an exceptional row with red part $I$ write
$$
 f(Y)=2^{h(I\cup Y)-k},\qquad P=f-1,\qquad V=1/f-1
 \qquad(Y\subseteq B).
$$
Then $P$ is homogeneous of degree $m$ by minimality. All values of $f$ are powers of 64. The [row identities](zeros.md#polynomial-identities-on-one-row) give order at least $k$ for $V$ at the all-twos point. Since $V+P=P^2/f$, we have $V\equiv-P$ modulo $63^2$. By homogeneity $f(B)\equiv1$ modulo $63^2$, so the exponent to base two is a multiple of 378. For $k\le5$ every value is at least one. A maximum greater than one has exponent at most $64m/63<378$ by the [minimal maximizer bound](zeros.md#three-zeros). Hence $f(B)=1$. Nonnegativity of the coefficients of $P$ then excludes any discrepancy.

If $k\ge6$, then $a\ge70$, so the first possible flipped rank is at least 31. We show that for every $r\le13$ all $d_K$ with $r$ reds are nonnegative. This restores the same argument with $f(B)$ for the remaining $k$. We include the finite test below.

### The two binary digits needed for integer recovery

We only use ranks up to $R=29$, so every exponent on rank $r\le R$ is congruent to $r$ modulo six. Write $L_r$ for a lower bound on these exponents and $Z_r$ for a lower bound on the two-adic valuation of nonzero coefficients $d_K$ at that rank. Start both at the least nonnegative residue of $r$ modulo six, with $Z_0=\infty$ by the initial step. At each rank $1\le r<R$ with $Z_r=s$ finite, fix a blue $(a-r)$-set $J$. The valuation of a nonzero coefficient is the smaller exponent in $2^{h(K)}-2^r$, thus congruent to $r$ modulo six and at most $r$. Let $N$ mark the red $r$-sets where that valuation is exactly $s$. Then
$$
              2^{-s}d_{I\cup J}\equiv\pm N(I)\pmod4
$$
with one sign throughout, positive if $s<r$ and negative if $s=r$. Indeed the two exponents differ by at least six and larger valuations exceed $s$ by at least six. For $1\le t\le R-r$, all coefficients on a red $(r+t)$-row of $D$ are divisible by $2^{L_{r+t}}$. Taking its coefficient at $J$ shows $U_tN=0$ modulo $2^h$ for $h=\min(2,L_{r+t}-s)>0$.

For clarity we give the part of the [binary valuation test](../binary/binary.md#2-an-integer-test-for-a-binary-array) that is needed here. If $N\ne0$, choose the greatest order $j$ of a nonzero pair difference modulo two, put $d=r-j$ and take such a difference over the integers. Its values on the remaining $d$-sets are odd by the exchange argument in Section 2. Modulo four this difference is represented by a polynomial of degree at most $j$ with odd constant and even nonconstant coefficients. Indeed by the [pair-difference representation lemma](../binary/binary.md#1-a-fact-about-functions-on-a-single-rank), $N$ is a polynomial of degree at most $j$ modulo two. Lift its coefficients to zero and one to get $Q$. On this slice the parity of $Q$ is $Q-2\binom Q2$ modulo four. The binomial is a sum of pairwise products of distinct monomials of $Q$, of degrees at most $2j$. Each pair difference lowers degree by one, giving the asserted representation, including $j=0$.

For $t\ge1,u\ge0$ with $t+u\le R-r$, define
$$
       w_l=\binom{d+t-l}{t}\binom{d+t+u-l}{u}.
$$
There are enough points after the differences, since $R-r\le a-2r$. Take the $j$ differences of $U_tN$ and sum over all $(d+t)$-subsets of one $(d+t+u)$-set in the remaining points. The result is zero modulo $2^h$ when $h>0$. A degree-$l$ monomial in the difference polynomial, if supported on this set, contributes its coefficient times $w_l$ by counting the two nested extensions. Thus either of the following tests rules out $j$.

* $h\ge1$ and $w_0$ odd.
* $h=2$, $w_0\equiv2$ modulo four and $w_l$ even for every $1\le l\le\min(j,d)$.

In both tests the odd constant has a contribution that cannot be canceled. If each $j=0,\ldots,r$ has a witness $(t,u)$ then $N=0$ and $Z_r$ increases by six, or becomes infinite if $s=r$. This holds for each fixed $J$.

Run two passes. In each pass test all $1\le r<R$ using the current $L$, then update $L_r$ by rounding $\min(r,Z_0,\ldots,Z_r)$ up to the next integer congruent to $r$ modulo six, allowing equality. Indeed $F=2^r+D$ on rank $r$ is divisible by two to at least that minimum. The [checker](odd77.py) obtains
$$
\begin{array}{c|rrrrrrrrrrrrr}
r&1&2&3&4&5&6&7&8&9&10&11&12&13\\\hline
Z_r\text{ after pass 1}&\infty&\infty&\infty&4&5&6&7&8&9&4&5&6&7\\
Z_r\text{ after pass 2}&\infty&\infty&\infty&\infty&\infty&\infty&\infty&8&9&10&11&12&13
\end{array}
$$
A negative coefficient at rank $r$ would have valuation less than $r$. This completes the nonnegativity proof and hence the integer recovery.

This proves that the least exceptional integer rank is the least flipped rank $i$ and in particular $20\le i\le37$.

## 5. The upper bound on the height

Use the same $f,P,V$ at a first exceptional red set of size $i$, now with $m=a-i\le43$. Here $f$ takes integral powers of eight, allowing negative exponents. As in the [three-zero argument](zeros.md#odd-degrees),
$$
             V\equiv-P/8\pmod{63},\qquad V\equiv-P\pmod{49}.
$$
Indeed $f\equiv1,8$ modulo 63 and $7\mid P$. The order of vanishing of $V$ at the all-twos point transfers to $P$ there modulo each modulus, and hence to $P$ at the all-ones point by homogeneity. Thus $f(B\setminus W)$ has exponent to base two divisible by 42 for $|W|<i$, by the orders six and 21.

We give the height argument also on any subcube $Y\subseteq C$ for $C\subseteq B$. If its maximum $M>1$ is attained on an inclusion-minimal $T$, write $s=|T|$. The [minimal maximizer bound](zeros.md#three-zeros) gives $m\le s\le\lfloor8m/7\rfloor\le49$ and $s-m\le6$. If $M\ge512$, every superset of $T$ inside $C$ still attains $M$. Indeed by induction on $u=|Y|-s\ge1$ the deletion identity gives
$$
 f(Y)=\frac{\sum_{x\in Y} f(Y\setminus\{x\})-m}{|Y|-m}
 \ \ge\ \frac{uM-m}{u+s-m}\ \ge\ \frac{M-43}{7}>M/8.
$$

Suppose the maximum on the entire cube is at least $2^{42}$. It equals $f(B)$ by propagation and is at most $2^{49}$ since $f(T)\le2^s$. Hence $M=2^{42}$, and each $f(B\setminus\{x\})$ is one or $M$ since its exponent is also a multiple of 42 and is at least $-i>-42$. The sum of the drops upon deletion is $m(M-1)$ by homogeneity. Exactly $m$ points give a drop. Call their set $E$.

For each $x\in E$ the maximum on $C=B\setminus\{x\}$ is at most 64, since a maximum of at least 512 would propagate to $C$, whose value is one. Therefore every blue $m$-set other than $E$ has value at most 64. If $f(E)<M$ it is at most $M/8$. Summing the degree-$m$ coefficients on $T$ would give
$$
             M=f(T)\le M/8+63\binom{49}{6}<M,
$$
since $s\le49$ and $s-m\le6$. Thus $f(E)=M$.

This equality contradicts $V(\mathbf 2)=0$ by a two-adic valuation argument. Write $V=\sum_{K\subseteq B}v_K x_K$. For $|K|<m$ we have $v_K=0$, since $f$ is one there. At size $m$, $v_K=1/f(K)-1$. Hence the contribution $2^m v_E=2^m(2^{-42}-1)$ to $V(\mathbf 2)$ has valuation exactly $m-42$, while each other size-$m$ term has valuation at least $m-6$ because $f(K)\le64$. For every $K$ of larger size the coefficient $v_K$ is an integer combination of values of $V$ by multilinear inversion. Each such value has denominator dividing $2^{42}$ because $f\le2^{42}$ is a power of two. Thus every larger term $2^{|K|}v_K$ has valuation at least $m+1-42$. After dividing the whole sum by $2^{m-42}$ the term at $E$ is odd and all others even. The sum cannot be zero.

Thus the maximum is less than $2^{42}$. It follows that $f(B\setminus W)=1$ whenever $|W|<i$.

Finally the [three-zero criterion](zeros.md#three-zeros) gives $b\ge m+2i=a+i$. Explicitly, the diagonal of $V$ has zeros of orders at least $m,i,i$ at zero, one and two respectively. Its value at $1/2$ is the uniform average of $V+P=P^2/f$, strictly positive, since the diagonal of $P$ vanishes identically by $P(B)=0$. This completes the proof.

## Arithmetic checks

Run **python -B odd77.py** with Python 3.10 or newer. The [checker](odd77.py) verifies the gap tests, binary tests, orders, bounds and endpoint arithmetic. It does not enumerate the Boolean tables or certify the algebraic deductions.
