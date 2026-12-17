# One end of the last small-input rank for unequal caps

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and the checks. This note has not undergone peer review or Lean verification.

Let $|X|=a+b$, $b=a+\delta$, $\delta\ge0$. Take integers $0\le h(S)\le |S|$ such that $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear degrees at most $a,b$ respectively. The red points $A$ have singleton exponent one. Write $B=X\setminus A$ and $r(S)=|A\cap S|$.

**Theorem.** To conclude $|A|=a$ and $h=r$ everywhere, it suffices to check $h(S)=r(S)$ for
$$
 |S|\le a-2,\qquad\text{or}\qquad |S|=a-1\ \text{and}\ r(S)\le R
$$
in either of the following ranges.

* For $b<2^{81}$ any row of the table applies.

| Maximum $\delta$ | Minimum $a$ | $R$ | $H$ | $K$ | $t_0$ |
|---:|---:|---:|---:|---:|---:|
| 5 | 140 | 100 | 29 | 43 | 27 |
| 7 | 144 | 100 | 31 | 45 | 27 |
| 12 | 268 | 183 | 72 | 86 | 27 |
| 25 | 358 | 228 | 90 | 131 | 81 |

* For an unbounded range take $T$ to be the least power of three greater than $\delta+1$, $M=T+1$, and $J$ the least positive integer with $b<2^{3^{2^{J-1}+J}}$. Put
$$
 L=JM+\delta+5,\qquad
 \ell=\left\lceil\frac{L+1}{3}\right\rceil+\lceil\log_2 L\rceil,\qquad
 H=2^\ell-1,\qquad R=45H.
$$
Require $a\ge48H$. For the table also define $T,M,L$ as above, using $J=2$.

For fixed $\delta$ the second range covers all sufficiently large $a$, with $R=O_\delta((\log\log b)^{M/3}\log\log\log b)$ by minimality of $J$. More generally $\delta=o(\log a/\log\log\log a)$ gives $\log R=o(\log a)$. This extension of the [equal-cap argument](edge.md) retains all inputs through size $a-2$ and requires no entirely red inputs of size $a-1$.

## 1. The color count and the first rows

The [red-count bound](redgap.md) with parameter two gives $p=|A|\le a$. Suppose $p<a$, so $a-p\ge3$ by reflection. For odd $a$ the [odd deletion sum](oddwide.md#1-an-odd-deletion-sum-fixes-the-red-count) rules this out. It uses only that $F-1$ on the blue cube is homogeneous of degree $a$ with nonnegative coefficients, which follows from the assumed tests, and that $1/F$ on that cube has order at least $a-p$ at two.

For either parity put $\epsilon=(-1)^a$. The difference
$$
 F(S)-\epsilon F(S^c)-2^{r(S)}+\epsilon 2^{a-r(S)}
$$
has degree at most $a-1$. If $p<a$ the last two terms separately have that degree bound. Otherwise their top terms cancel. By reflection this difference vanishes modulo 63 on the tested inputs, hence on every row with $r\le R$ by interpolation.

For even $a$ and $p<a$, some entirely blue $a$-set has $F\not\equiv1$ modulo 63, since otherwise the blue restriction is constant modulo three but has [no constant Walsh term](../higher/powers.md#1-interpolation). The [even red-count proof](../ranks/ranks.md#setup) needs only the identity above at red ranks zero and one. Indeed uniqueness of nonzero differences forces $6\mid a$. If $p>0$, row one is then standard modulo 63, contrary to the coefficient at the exceptional blue set there. The degree-$(a-1)$ part of $F-2^r$ is absent on both rows. If $p=0$, the [intersecting-family argument](../higher/powers.md#2-the-case-of-no-red-vertices) gives value one on the complement of the exceptional set, again impossible. Thus $p=a$ and $|B|=b$.

We now have $h\equiv r$ modulo six on red ranks through $H$ by [the local incidence proof](edge.md#2-a-range-of-exact-exponent-residues). The number of blue variables there is immaterial. For a fixed blue $(a-i)$-set, the coefficient on a red $(i+u)$-row is the upper sum $U_u$ of the degree-$a$ array, since a degree-$(a-1)$ term would need $i-1$ red points and is absent for $i\le R$. This applies on complementary rows as well. In the unbounded range use $K=3H+1$ and the largest power $t_0$ of three at most $3H$, as in that proof. The bound $a\ge48H$ supplies all required points.

For the table the modulo-seven test at $i<K$ needs two choices $u$ with different nonzero residues modulo three, $i+u\le R$, $2i+u\le a$, and no base-seven carry in $d+u$ for the residual rank $d\le i$. In the first two lines take 49 and 50, replacing 50 by 56 if the units digit of $d$ is six. In that case the next digit is at most five since $d\le44$. In the last two lines take 49 and 98 since $d\le130$. In each line $K-(t_0-1)/2>H$ and $3t_0-1>H$, as needed for the modulo-nine iteration and the final digit test.

## 2. The first exceptional row

Let $k$ be the least red count at which an integer discrepancy occurs. The [zero-red argument](edge.md#3-excluding-small-first-red-ranks) applies unchanged. In the unbounded range $k\ge L$. Indeed [the binary induction](allgaps.md#2-a-binary-bound-without-a-size-cutoff) gives valuation at least $3j-1$ for degree-$a$ coefficients on ranks through $2^{\ell-j}-1$ for $1\le j\le\ell$. It uses only homogeneity on ranks through $H$, their exponent residues, and upper sums there. With $j=\lceil(L+1)/3\rceil$ this excludes $k<L$, as a witnessing coefficient there has valuation at most $k$.

Write $I$ for a first exceptional red set, $m=a-k$, and on $Y\subseteq B$ put
$$
 f(Y)=2^{h(I\cup Y)-k},\qquad P=f-1,\qquad V=1/f-1 .
$$
By minimality $P$ has only degrees $m-1,m$ and $2^{|Y|}V(Y)$ has degree at most $b-k$. So $V$ has order at least $k$ at the all-twos point. A constant $P$ is impossible, settling $m=0$.

In the table we first show $k\ge\delta+2$. In the first three lines the [two-pass check](odd77.md#the-two-binary-digits-needed-for-integer-recovery) gives vanishing at rank one and nonnegative coefficients through rank 13. In the last line the [binary calculation](oddwide.md#3-the-binary-calculation-with-two-possible-step-sizes) gives the same assertions through rank 26 for nonnegativity. Use the singleton residue set $\{i\bmod6\}$ at every $i\le90$, with test size $181\le a$. Both checks apply since the tested rows have no degree-$(a-1)$ terms. To reproduce, run in this directory

~~~sh
python -B odd77.py
python -B -c "import oddwide as o; o.passes(181,[{i%6} for i in range(91)],90,27)"
~~~

For $2\le k\le H$, $P$ is homogeneous of degree $m$ and $63\mid P$ everywhere as a dyadic rational. Thus $V\equiv-P$ modulo $63^2$. As in [integer recovery](edge.md#3-excluding-small-first-red-ranks), homogeneity transfers the order at two to one, giving powers of $2^{378}$ for $f(B\setminus W)$ whenever $|W|<k$. If $k<\delta+2$, then $k$ lies in the nonnegative range. The sum of the drops on deletion is $m(f(B)-1)$, and each variable used causes a drop at least $(1-2^{-378})f(B)$. Since $m<2^{81}$, at most $m$ variables occur. A single nonzero monomial is impossible by $V(\mathbf 2)=0$. This proves $k\ge\delta+2$.

If still $k\le H$, for $C=B\setminus W$, $|W|\le\delta$, homogeneity gives
$$
 \sum_{x\in C}f(C\setminus\{x\})=m+(|C|-m)f(C).
$$
Both sides are sums of fewer than $2^{378}$ powers of $2^{378}$, allowing negative exponents. Uniqueness after a common shift gives the same identity with $f$ replaced by $V$ and the additive constant removed. Averaging over each deletion level shows that the diagonal $v(z)$ of $V$ agrees with $V(B)z^m$ to order $\delta+2$ at one. Indeed the first $\delta+2$ deletion averages agree with those for a degree-$m$ monomial of weight $V(B)$, determining that many Taylor coefficients. If $v$ vanished identically then $P(B)=0$ and the diagonal of $P$ would vanish too, contrary to the positive uniform average of $P+V=P^2/f$. Thus $(z\,d/dz-m)v$ is nonzero by the root at two. Its orders at zero, one and two are at least $m+1,\delta+1,k-1$ respectively, summing to $b+1$, impossible.

Consequently in the table $k>H$, hence $k\ge L$ by the bounds in each line.

## 3. Two adjacent degrees

In both ranges $k\ge L$. Follow [the two-coefficient interpolation](edge.md#4-a-two-coefficient-interpolation) with
$$
 c_j=k-1-jM,\qquad N_0=2,\qquad
 N_j=2N_{j-1}-\lfloor\log_3(3+4j/3)\rfloor .
$$
The initial congruence $63\mid P(B\setminus W)$ for $w=|W|<k-1$ still follows from reflection since the complementary input has size $m+w\le a-2$. For $w<c_j$, set $r=k-w$. The restricted diagonal of $V$ now has the form
$$
 z^{m-1}(2-z)^r U(z),\qquad \deg U\le b-w-(m-1)-r=\delta+1.
$$
Take the greatest power $t$ of three strictly below $c_{j-1}-w-1$. This gives $t\ge T$ since $c_{j-1}-w-1\ge M=T+1$. Thus the coefficients at $t,t+1$ of $U(1+y)$ vanish, giving exactly the same two equations and determinant as in the cited proof. Since $3t\ge r-2-(j-1)M$, the valuation loss there is bounded by the floor of the logarithm to base three of
$$
 1+\frac{r-1}{t}\ \le\ 4+\frac{1+(j-1)M}{t}
 \ \le\ 3+\frac{4j}{3},
$$
using $M=T+1$ and $T\ge3$. This proves $3^{N_j}\mid P(B\setminus W)$ for $w<c_j$ by induction. Since $c_J\ge\delta+4$ and $N_J\ge2^{J-1}+J+1$, the values of $f$ through $\delta+3$ deletions are powers of the common base $Q=2^{2\cdot3^{N_J-1}}>b^2$.

Use [the two-deletion identity](edge.md#5-two-deletions-and-the-diagonal) on every $C=B\setminus W$ with $w\le\delta+1$, putting $r'=|C|-m$. Each side has $\binom{|C|}2+\binom{r'+1}2\le b^2$ terms, so the reciprocal identity follows as before. Match the first two deletion averages of $V$ by two monomials of degrees $m-1,m$. Averaging the identity on each successive level $w$ determines the average at $w+2$ from the preceding two. Thus $v$ agrees to order $\delta+4$ at one with the diagonal of this combination. The nonvanishing argument in the same reference uses only the first two averages and $Q>b$. Hence for $\mathcal D=z\,d/dz$ the nonzero polynomial
$$
 (\mathcal D-m)(\mathcal D-m+1)v
$$
has orders at least $m+1,\delta+2,k-2$ at zero, one and two. Their sum is $b+1$, contradicting degree at most $b$ and proving the theorem.


The [arithmetic checker](extension.py) tests the low-rank witnesses, parameter bounds and last binary calculation for the table. Run **python -B extension.py** and **python -B odd77.py** in this directory. The [red-count checks](redgap.py) and [determinant checks](edge.py) are separate.
