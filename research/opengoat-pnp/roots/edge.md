# Testing only the ends of the last small-input rank at equal caps

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and its arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $|X|=2a$ and suppose $h(S)$ is integral in $[0,|S|]$. Assume the multilinear degrees of $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ in the membership bits are at most $a$ each. Put $A=\{x:h(\{x\})=1\}$, $B=X\setminus A$, and $r(S)=|S\cap A|$. We call these points red and blue, respectively.

**Theorem.** Assume $a\ge140$. To conclude $|A|=a$ and $h(S)=r(S)$ everywhere, it suffices to check equality on the following inputs.

* Every set of size at most $a-2$.
* Of size $a-1$, only the sets consisting entirely of reds and the sets with at most $R$ reds.

Use $R=100$ for $140\le a<2^{81}$. For larger $a$ take the least integer $J\ge3$ such that
$$
                a<2^{\,3^{\,2^{J-1}+J}},
$$
and set
$$
 L=4J+5,\qquad \ell=L+\lceil\log_2 L\rceil,\qquad
 H=2^\ell-1,\qquad R=45H.
$$
In the first range set $J=2$ and $L=13$. The statement holds for both parities of $a$. There are no assumptions on complementary inputs. The theorem still assumes equality on every rank through $a-2$.

For example, once the singleton counts agree, the number of checks at size $a-1$ is
$$
 a+\sum_{i=0}^{R}\binom ai\binom a{i+1}.
$$
At $a=256$ this is less than one in a million of the full rank. In general $R=O((\log\log a)^4\log\log\log a)$ by the minimality of $J$, so this fraction tends to zero. In the large range $a\ge2R$. Indeed $2R<180L2^L$, while $a\ge2^{3^{2^{J-2}+J-1}}$. The exponent on this last power of two exceeds $2L+8$ at $J=3$ and at every subsequent step grows by a factor of at least three.

The [subsequent extension](extension.md) removes the pure red requirement on the last rank, also treating unequal caps. The two-degree interpolation developed below is used there.

## 1. Localizing the residue argument

The [bound on red vertices](../higher/fourpoint.md#a-bound-on-red-vertices) applies since the pure red inputs agree through size $a-1$. It also applies after exchanging the two factors, since pure blue sets agree through that size. Thus both color counts are at most $a+1$. By [reflection and adjacency](../general/README.md#1-proof-of-the-reflection-lemma), $|A|\equiv a$ modulo three, which forces $|A|=|B|=a$.

Put $D=F-2^r$ and $\epsilon=(-1)^a$. Its only possible degrees are $a-1,a$. The polynomial $D(S)-\epsilon D(S^c)$ has degree at most $a-1$, since complementation cancels the top degree. It vanishes modulo 63 on the tested inputs by reflection, as each of their deletions is also correct. Every nonzero monomial of this difference modulo 63 must therefore have size $a-1$ and more than $R$ reds. On every red rank $k\le R$, meaning all sets with $k$ selected red points, we have
$$
                D(S)\equiv\epsilon D(S^c)\pmod{63}.            \tag{1}
$$
Moreover the degree-$(a-1)$ part of $D$ is zero as an integer on these ranks.

Write $g_k=a-2k$. For odd $a$, (1) implies the unordered pair of exponents at $S,S^c$ modulo six equals $\{k,a-k\}$, by uniqueness of the sums of two of $1,2,4,8,16,32$ modulo 63. For even $a$ the nonzero differences of two such powers determine the ordered pair, so $D=0$ modulo 63 whenever $3\nmid g_k$. These are the same two elementary residue tests as in [the small-input interpolation argument](../higher/powers.md#1-interpolation), used only in the indicated range.

## 2. A range of exact exponent residues

In the first range of the theorem put $K=43$, $H=29$. In the large range put $K=3H+1$. We show $D=0$ modulo seven at all red ranks $k<K$.

For a blue $(a-k)$-set $C$ let $z(I)$ on red $k$-sets be the degree-$a$ coefficient of $D$ at $I\cup C$. At red rank $k+t\le R$ the coefficient of $x_C$ in the blue variables is $U_tz$, summing entries on contained $k$-sets. There is no contribution of degree $a-1$ by Section 1. Suppose $z$ is nonzero modulo seven. A greatest-order nonzero [pair difference](odd77.md#2-incidence-tests) gives a nonzero constant on $d$-sets of $g_k+2d$ points for some $0\le d\le k$. If $t\le g_k$ and the rank $k+t$ vanishes modulo seven, then
$$
                        7\mid\binom{d+t}{t}.                  \tag{2}
$$
Indeed upper sums commute with the differences.

For odd $a$, a nonzero $z$ requires $3\nmid g_k$ and every rank with $3\mid g_k-2t$ vanishes modulo seven. For even $a$, a nonzero $z$ requires $3\mid g_k$ and every rank with $3\nmid g_k-2t$ vanishes modulo 63. Thus it suffices that for either prescribed nonzero residue $t$ modulo three we can violate (2) with $k+t\le R$ and $t\le g_k$.

* For $k\le42$ the [checker](edge.py) verifies that for each $d\le42$ both choices are possible among $1,2,7,14,49,50,56$. Here $k+t\le98$ and $2k+t\le140$.
* In the large range take the least power of seven exceeding $k$ and either that power or twice it. There is no base-seven carry on adding $d$. For $k\ge1$ we have $t\le14k$, $k+t\le45H$ and $2k+t\le48H\le a$. For $k=0$ the choices are one and two.

This proves the assertion by the coefficient expansion. In particular all rows $k<K$ vanish modulo 63 unless $3\mid g_k$, and throughout that range vanishing modulo three implies vanishing modulo 63. Indeed the only possible residues for $2^{-k}D$ there are zero and seven.

Use the [localized iteration with powers of three](allgaps.md) with $K$ as the endpoint of the modulo-seven range. We record why it works under the present weaker assumptions. For each $t=3^e$, $e\ge1$, put $R_t=K-(t-1)/2$ and $s=t/3$. The two conclusions are

1. for $k<R_s$ rows vanish modulo 63 unless $t\mid g_k$,
2. for $k<R_t$ with $t\mid g_k$ one has $U_s z=0$ modulo nine.

The base $t=3$ follows from the preceding paragraph and the rank $k+1$ test. The step from $t$ to $3t$ uses [the lower- and upper-sum identities](../ranks/ranks.md#counting-operators-on-red-subsets) in increasing order of $k<R_t$. A complementary coefficient on red rank $a-l$ is used only when the row at $l<k$ vanishes. This follows from (1) even when $a-l>R$. For the coefficient at $C$, a degree-$(a-1)$ term would require $k-1$ red points and is absent even in the complementary row. Thus all the coefficient identities used in [the induction](../ranks/ranks.md#iterating-powers-of-three) continue to hold. The proof of row vanishing uses only the two-residue test above and works for both signs in (1). The new second conclusion uses $k+t<R_t$ when $k<R_{3t}$, so it too uses only established rows.

In the first range take $t=27$, giving $R_t=30>H$. In the large range take the largest power of three at most $3H$, so $t>H$ and $R_t>H$. If a nonzero coefficient modulo 63 occurs at rank $k\le H$, its $z$ is nonzero modulo three and $t\mid g_k$. We have $U_1 z,U_3z,\ldots,U_{t/3}z$ zero modulo nine and $U_tz=0$ modulo three by composition, since $\binom t{t/3}$ has valuation one at three. The same pair-difference test as (2) now forces $d\ge3t-1$ for a residual rank $d\le k$. Indeed each of the ternary digits through the $t$ place must be two. There is room since $g_k\ge t$. This is impossible. Hence all rows through red rank $H$ agree modulo 63, or equivalently $h(S)\equiv r(S)$ modulo six there.

## 3. Excluding small first red ranks

Suppose the first exceptional integer row has $k$ red points. The zero-red row is exact by [the initial step](../higher/lift.md), since ranks zero and one agree modulo 63 and have only degree-$a$ discrepancies. We claim $k\ge L$.

In the large range the [dyadic rank induction](allgaps.md) applies through $H=2^\ell-1$. More explicitly, after $j$ steps every degree-$a$ coefficient with at most $2^{\ell-j}-1$ reds is divisible by $2^j$. For the next step consider a positive rank $r<2^{\ell-j-1}$ and put $t=2^{\ell-j-1}$. A coefficient of valuation exactly $j$ would require $r\ge j$ and $r\equiv j$ modulo six by Section 2. Every exponent at rank $r+t$ is at least $j$ by homogeneity on those rows, and hence at least $j+1$ since $6\nmid t$. Thus $U_t$ of the coefficient array divided by $2^j$ vanishes modulo two. The pair-difference test contradicts this since $d\le r<t$ and $t$ is a power of two. This proves the induction starting with $j=0$. If $k<L$, then $2^{\ell-k-1}\ge L>k$, so every coefficient at $k$ is divisible by $2^{k+1}$. A nonzero one has valuation at most $k$, impossible.

In the first range apply [the two-pass binary test through rank 29](odd77.md#the-two-binary-digits-needed-for-integer-recovery). Its hypotheses hold by Section 2, $a\ge140$ and the absence of degree-$(a-1)$ terms on all tested ranks. Thus the coefficients at rank one vanish and those through rank 13 are nonnegative. For $2\le k<L$ and a witnessing red set $I$, put $m=a-k$ and write
$$
       f(Y)=2^{h(I\cup Y)-k},\qquad P=f-1,\qquad V=1/f-1
       \qquad(Y\subseteq B).
$$
Here $P$ is homogeneous of degree $m$ and $f$ takes powers of 64. As in [the row identities](zeros.md#polynomial-identities-on-one-row), $V$ vanishes to order at least $k$ at the all-twos point. Since $63\mid P$, we have $V\equiv-P$ modulo $63^2$. Homogeneity transfers this vanishing to the all-ones point for $P$ modulo $63^2$. Thus $f(B)$ and all one-point deletions are powers of $2^{378}$, using the order of two modulo $63^2$. Every variable occurring in $P$ lowers $f(B)$ on deletion by at least $(1-2^{-378})f(B)$ by nonnegativity. The drops total $m(f(B)-1)$ and $m<2^{81}$. Thus fewer than $m+1$ variables occur. A single nonzero monomial would make $V$ a nonzero multiple of that monomial as well, impossible at the all-twos point. This proves the claim.

## 4. A two-coefficient interpolation

Now take a first exceptional red set $I$ with $k\ge L$ and use the same $m,f,P,V$. By minimality all discrepancy monomials need at least $k$ reds, so $P$ has only degrees $m-1,m$. Also $2^{|Y|}V(Y)$ has degree at most $a-k$ on the blue cube, by applying minimality to $G-2^{|S\cap B|}$. Consequently $V$ has order at least $k$ at the all-twos point by [expansion at two](zeros.md#polynomial-identities-on-one-row). If $m=0$ then $f$ is constant and this is already impossible.

For $W\subseteq B$ with $w=|W|<k-1$, the complement of $I\cup(B\setminus W)$ has size $m+w\le a-2$, where all exponents and their deletions are correct. Reflection gives
$$
                      63\mid P(B\setminus W).                \tag{3}
$$
Congruences here use dyadic rationals. We will show $3^{N_j}\mid P(B\setminus W)$ whenever $w<c_j$, with
$$
 c_j=k-1-4j,\qquad N_0=2,\qquad
 N_j=2N_{j-1}-\left\lfloor\log_3(3+4j/3)\right\rfloor .
$$
The base is (3). For the next step fix $w<c_j$, put $r=k-w$, and restrict to $B\setminus W$. The diagonals of $P,V$ there have the forms
$$
 p(z)=z^{m-1}(A_0+B_0(z-1)),\qquad
 v(z)=z^{m-1}(2-z)^r U(z),\qquad \deg U\le1,
$$
where $A_0=P(B\setminus W)$. Indeed the order at two loses at most $w$ by multilinearity, and both functions vanish on inputs smaller than $m-1$. Since $V+P=P^2/f$, its diagonal vanishes modulo $3^{2N_{j-1}}$ to order $c_{j-1}-w$ at one by interpolation in the deleted bits. Thus with $y=z-1$ we have
$$
 U(1+y)\equiv -(A_0+B_0 y)(1-y)^{-r}
        \pmod{3^{2N_{j-1}},y^{c_{j-1}-w}} .
$$
Take $t$ to be the greatest power of three strictly below $c_{j-1}-w-1$. Then $t\ge3$, and coefficients at $t,t+1$ both vanish on the left. Put $M_l=\binom{r+l-1}l$. The resulting system has matrix
$$
 \begin{pmatrix} M_t&M_{t-1}\\ M_{t+1}&M_t\end{pmatrix},
 \qquad \det=M_t M_{t-1}\frac{r-1}{t(t+1)} .
$$
On eliminating $B_0$ we may first divide the two elimination multipliers $M_t,M_{t-1}$ by their common power of three. Thus the valuation loss in solving for $A_0$ is
$$
\begin{aligned}
 v_3(\det)-\min(v_3(M_t),v_3(M_{t-1}))
   &=v_3(M_t)+\max(0,v_3(r-1)-v_3(t)).
\end{aligned}
$$
This uses $M_t/M_{t-1}=(r+t-1)/t$. As $t$ is a power of three, $v_3(M_t)=v_3(\lfloor(r-1)/t\rfloor+1)$ by the carry count. The extra term can be positive only when $(r-1)/t$ is an integer divisible by three, in which case the first valuation is zero. Since $3t\ge c_{j-1}-w-1=r-4j+2$, we have $1+(r-1)/t\le 3+4j/3$. The loss is at most the floor in the recurrence, proving the induction.

At $j=1$ the loss bound is one, and for $j\ge2$ it is at most $j-1$ since $3+4j/3<3^j$. Thus $N_j\ge2^{j-1}+j+1$ for $j\ge1$. As $c_J\ge4$, all $f(B\setminus W)$ for $|W|\le3$ are powers of the same base
$$
             Q=2^{\,2\cdot3^{N_J-1}}>a^2
$$
by the [order of two modulo powers of three](../general/recovery.md). Negative exponents are allowed.

## 5. Two deletions and the diagonal

For $T=B$ or $T=B\setminus\{v\}$ put $r=|T|-m$. Counting deletions in the two homogeneous parts of $P$ gives
$$
 \sum_{\{x,y\}\subseteq T} f(T\setminus\{x,y\})+
 \binom{r+1}{2} f(T)
 =r\sum_{x\in T} f(T\setminus\{x\})+\binom m2 .               \tag{4}
$$
Indeed a monomial has $r$ or $r+1$ unused points in $T$, and the identity for constants supplies the last term. Both sides are sums of equally many powers of $Q$, fewer than $Q$ since $\binom{|T|}2+\binom{r+1}2\le a^2$. By uniqueness of base expansion after a common shift, the two multisets coincide. Taking reciprocal discrepancies therefore gives (4) with $f$ replaced by $V$ and the constant term removed.

Consequently the full diagonal $v(z)$ of $V$ agrees to order at least four at one with a polynomial $W(z)$ supported on degrees $m-1,m$. In detail, choose a linear combination of two fixed monomials of these degrees matching $V(B)$ and its average after one deletion. The two survival counts $k+1,k$ are distinct, so this is possible. That combination satisfies the homogeneous form of (4) on every $T$. The equation at $B$ then matches the two-deletion averages, and summing it over the one-deletion inputs matches the three-deletion averages. These four averages determine the first four diagonal coefficients about one. Take $W$ to be the diagonal of the chosen combination.

The diagonal $v$ cannot vanish identically. Otherwise $V(B)=0$ and the sum of its one-deletion values is zero. All those reciprocal values are powers of $Q>a$, so their sum being $a$ forces each to equal one. Hence $P(B)=0$ and every one-deletion value of $P$ is zero. Its two-term diagonal is therefore zero. This contradicts the strictly positive uniform average of $P+V=P^2/f$ on the exceptional row.

Finally put $\mathcal D=z\,d/dz$. The polynomial
$$
                     (\mathcal D-m)(\mathcal D-m+1)v
$$
is nonzero, since otherwise $v$ itself would have only degrees $m-1,m$ and could not vanish to order $k\ge2$ at two. At zero the displayed polynomial has order at least $m+1$ by cancellation of those two degrees. At one it has order at least two by comparison with $W$, and at two it has order at least $k-2$. The sum of these orders is $a+1$, impossible for its degree at most $a$. This completes the proof.

## Checks

Run **python -B edge.py** and **python -B odd77.py** in this directory. The first repeats the finite parameter checks and tests the determinant arithmetic on small instances. The second verifies the two-pass binary computation cited in Section 3. The unbounded deductions are proved in the text.
