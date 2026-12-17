# Testing a small part of each of several consecutive ranks

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $b=a+\delta$ with $\delta\ge0$, $|X|=a+b$, and $0\le h(S)\le |S|$ integral. Suppose the multilinear degrees of $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ in membership bits are at most $a,b$, respectively. Call the points of $A=\{i:h(\{i\})=1\}$ red and the other points blue. Write $B=X\setminus A$ and $r(S)=|A\cap S|$.

**Theorem.** Fix an integer $q\ge1$. To conclude $|A|=a$ and $h=r$ everywhere it suffices to check $h(S)=r(S)$ on the following inputs, with the parameters below.

* All inputs of size less than $a-q$.
* On each of the $q$ sizes $a-q$ through $a-1$, just the inputs with at most $R$ red points.

For $b<2^{81}$ one may use any applicable row of this table.

| Minimum $a$ | Maximum $q+\delta$ | $R$ | $H$ | $K$ | $t_0$ |
|---:|---:|---:|---:|---:|---:|
| 140 | 2 | 100 | 29 | 43 | 27 |
| 358 | 8 | 228 | 90 | 131 | 81 |
| 660 | 26 | 379 | 241 | 282 | 81 |

For example if $a=b=1000$ and both colors have size 1000, the prescribed portion on sizes 974 through 999 combined is
$$
 \frac{\sum_{n=974}^{999}\sum_{i=0}^{379}\binom{1000}i\binom{1000}{n-i}}
      {\sum_{n=974}^{999}\binom{2000}n}
 \ \approx\ 1.724\cdot10^{-23}.
$$
This fraction concerns only these 26 sizes. The theorem retains the full tests on smaller inputs.

**Unbounded range.** Use the least power $T$ of three strictly above $\delta+q$, and the least positive integer $J$ satisfying
$$
             2^{\,2\cdot 3^{\,2^{J-1}+J}}>(2b)^{q+1}.
$$
Set
$$
 M=T+q,\qquad L=JM+\delta+3q+2,\qquad
 \ell=\left\lceil\frac{L+1}3\right\rceil+\lceil\log_2 L\rceil,\qquad
 H=2^\ell-1,\qquad R=45H.
$$
It is sufficient that $a\ge48H$ and $a\ge19(q+1)$. For the table use the same $T,M,L$ with $J=3$ and the listed $H,R$.

In particular for each fixed $q,\delta$ the result holds for all sufficiently large $a$. Even for any fixed $0<c<3/4$ one can take
$$
         q+\delta\le c\frac{\log_2 a}{\log_2\log_2\log_2 a}
$$
eventually, with $R=o(a)$. Indeed $(q+1)\log_2(2b)=O((\log a)^2)$, so $J\le\log_2\log_2\log_2 a+O(1)$. As $M\le4(q+\delta)$, this gives $\ell\le(4c/3+o(1))\log_2 a$.

The [previous interpolation](extension.md) concerned a discrepancy with only two possible degrees on a fixed row. The key here is that a change of basis in a larger binomial matrix makes the loss of divisibility independent of its dimension.

## 1. The first exceptional red rank

The [red-count bound](redgap.md) with parameter $q+1$ gives $p=|A|\le a$. The tests include all sets of size at most $a-q-1$, which is at least $9(q+1)-1$ since $a\ge19(q+1)$. For $p<a$ the entirely blue restriction of $F-1$ is homogeneous of degree $a$ with nonnegative coefficients. The [color-count proof for unequal caps](extension.md#1-the-color-count-and-the-first-rows) applies, yielding $p=a$. More explicitly, for odd $a$ use the odd deletion sum there. For even $a$ its required interpolation identity holds on red ranks zero and one. Indeed
$$
 F(S)-(-1)^a F(S^c)-2^{r(S)}+(-1)^a 2^{a-r(S)}
$$
has degree at most $a-1$ and vanishes modulo 63 on all tested inputs, by reflection and agreement on their deletions. Thus it vanishes modulo 63 on all red ranks through $R$, by inversion on subsets. This is sufficient for the even argument, including the case $p=0$.

Now $|B|=b$. On red ranks through $R$ the only discrepancy monomials of $F-2^r$ have degree $a$. This follows over the integers from the tests on **all** smaller sizes at those ranks. Hence [the local incidence proof](edge.md#2-a-range-of-exact-exponent-residues) gives agreement modulo 63 for $F$ through red rank $H$. We specify the parameters and the use of that proof to account for the extra degrees elsewhere.

* For a fixed blue set of size $a-i$ with $i\le R$, a term of degree below $a$ contributing to its blue coefficient must have fewer than $i$ red points. Every such term is zero. Thus the upper sums and complementary coefficients used there are unchanged even on high red ranks. Vanishing of a low row transfers to its complementary row by the displayed identity with $p=a$.
* In the unbounded range take $K=3H+1$ and $t_0$ the largest power of three at most $3H$. The bound $a\ge48H$ suffices for the no-carry tests there. In the table, for each $d\le i<K$ both nonzero residues modulo three are attained by some $u$ among $1,2,7,14,49,50,56,98$ with $i+u\le R$, $2i+u\le a$ and $\binom{d+u}u$ prime to seven. The [checker](band.py) verifies these choices. Thus the modulo-seven range is $i<K$.
* In both ranges $K-(t_0-1)/2>H$, $3t_0-1>H$ and $a-2H\ge t_0$. The localized iteration modulo nine and the pair-difference test at powers through $t_0$ therefore exclude every first discrepancy modulo 63 through $H$.

Suppose some integer discrepancy exists and denote its least red count by $k$. The [zero-red argument](../higher/lift.md) gives $k>0$. In the unbounded range [the binary induction](allgaps.md#2-a-binary-bound-without-a-size-cutoff) gives $k\ge L$. Indeed at step $j=\lceil(L+1)/3\rceil$ it gives valuation at least $3j-1\ge L$ for nonzero coefficients of degree $a$ through rank $2^{\ell-j}-1\ge L-1$. A first discrepancy at $k<L$ would supply a coefficient of valuation at most $k$. All ranks used in this binary induction have only degree-$a$ discrepancies.

In the table we likewise have $k\ge L$. If $k\le H$ the [homogeneous argument](extension.md#2-the-first-exceptional-row) excludes it. For clarity, the binary check through rank 29 gives no nonzero coefficient at rank one and nonnegative coefficients through 13. For the last two rows the check through 90 gives nonnegative coefficients through 26. This covers $k<\delta+2$ in each case. The normalized row then has nonnegative discrepancy coefficients and takes powers of $2^{378}$ at zero and one blue deletions for $k\ge2$. Counting the drops as in that argument leaves at most one monomial, impossible by the zero of its reciprocal discrepancy at two. For $\delta+2\le k\le H$ the same reference uses the one-deletion identity and the first Euler derivative, requiring only homogeneity on that row, agreement modulo 63 there and $b<2^{378}$. Thus $k>H$ and $k\ge L$ since $L\le H+1$ in each case.

## 2. Lifting with several consecutive degrees

Fix an exceptional red set $I$ of size $k$, and set
$$
 m=a-k,\qquad s=\min(m,q),\qquad f(Y)=2^{h(I\cup Y)-k},\qquad
 P=f-1,\quad V=1/f-1\quad(Y\subseteq B).
$$
All discrepancy monomials need at least $k$ reds. On this row $P$ has degrees in $[m-s,m]$ by the small-input test. Since $2^{|Y|}V(Y)$ has degree at most $b-k$, the [expansion at two](zeros.md#polynomial-identities-on-one-row) gives order at least $k$ for $V$ at the all-twos point. This already rules out constant nonzero $P$. All these functions have their own multilinear extensions.

For $W\subseteq B$, write $w=|W|$. If $w<k-q$ then the complement of $I\cup(B\setminus W)$ has size $m+w<a-q$. Reflection gives $63\mid P(B\setminus W)$, with dyadic denominators allowed. Put
$$
         c_j=k-q-jM,\qquad N_0=2,\qquad
         N_j=2N_{j-1}-\lfloor\log_3(2j+4)\rfloor .
$$
We show by induction that $3^{N_j}\mid P(B\setminus W)$ for $w<c_j$. We just proved the base.

For the step fix $w<c_j$, let $r=k-w$ and set the bits in $W$ to zero. On the remaining bits write the diagonals of $P,V$ as
$$
 p_W(z)=z^{m-s}\sum_{i=0}^s A_i(2-z)^i,\qquad
 v_W(z)=z^{m-s}(2-z)^r U(z),\qquad \deg U\le \delta+s .
$$
Both tables vanish on inputs smaller than $m-s$. Substitution loses at most $w$ orders at two by multilinearity. The degree bound follows from $\deg v_W\le b-w$. All coefficients here are dyadic by the unit leading coefficients of the factors removed and the change of basis in $p_W$. Let $y=z-1$. On inputs with fewer than $c_{j-1}-w$ additional deletions, $P+V=P^2/f$ vanishes modulo $3^{2N_{j-1}}$ by induction. Multilinear inversion in the deleted bits and division by series with unit constant terms give
$$
 U(1+y)\equiv -\sum_{i=0}^s A_i(1-y)^{-(r-i)}
       \pmod{3^{2N_{j-1}},y^{c_{j-1}-w}}.                    \tag{1}
$$

Take the largest power $t$ of three strictly below $c_{j-1}-w-s$. It is at least $T$, since the latter bound is at least $1+M-s\ge1+T$. Hence $t>\delta+s$. Compare coefficients of $y^{t+l}$ for $0\le l\le s$ in (1). The left sides vanish. Multiply the $l$-th equation by $\binom{t+l}l$ and use
$$
 \binom{t+l}l\binom{r-i+t+l-1}{t+l}
        =\binom{r-i+t-1}t \binom{r-i+t+l-1}l.
$$
The square matrix with entries $\binom{r-i+t+l-1}l$ (row $l$, column $i$) has determinant $\pm1$. Its row of index $l$ is a polynomial of degree $l$ in $i$ with leading coefficient $(-1)^l/l!$. Replacing columns by successive forward differences at zero is an integral triangular operation with unit diagonal. The resulting matrix is triangular with diagonal $(-1)^l$. Consequently
$$
          3^{2N_{j-1}}\mid A_i\binom{r-i+t-1}t\qquad(0\le i\le s).
$$
There is no multiplicative loss from the matrix dimension.

Since $t$ is a power of three, the valuation of the binomial is that of $\lfloor(r-i-1)/t\rfloor+1$, by counting the unique multiple of $t$ among the consecutive numerator factors. This quotient is positive since $r>s$. Also $3t\ge r-q-(j-1)M-s$, so
$$
 1+(r-i-1)/t\le4+(q+s-1+(j-1)M)/t< 2j+4
$$
by $s\le q<T\le t$. Thus each $A_i$ has valuation at least $N_j$, proving the induction since $p_W(1)=\sum_i A_i$.

We have $N_j\ge2^{j-1}+j+1$ for $j\ge1$, since the first loss is one and the later losses are at most $j-1$ for $j\ge2$. As $c_J\ge\delta+2q+2$, all the values $f(B\setminus W)$ with $w\le\delta+2s+1$ are powers of the common base
$$
                    Q=2^{\,2\cdot3^{N_J-1}}>(2b)^{q+1}.
$$
This uses the order of two modulo $3^{N_J}$. In the table $N_3=8$ and $(2b)^{q+1}<2^{82\cdot27}<2^{2\cdot3^7}$. The powers can have negative exponents.

## 3. Deletions and the Euler operator

Write $d=s+1$. For $C=B\setminus W$ with $w\le\delta+s$ put $r'=|C|-m>0$. We use
$$
 \sum_{l=0}^d\binom{-r'}{d-l}\sum_{\substack{U\subseteq C\\|U|=l}}
      f(C\setminus U)=\binom md .                          \tag{2}
$$
For a degree-$(m-i)$ monomial surviving at $C$, the inner sum is $\binom{r'+i}l$. The coefficient of $z^d$ in $(1+z)^{-r'}(1+z)^{r'+i}$ is zero for $0\le i\le s$. A constant one gives the stated right side. This proves (2), including when $m=s$.

Move all negative terms to the other side. For $f=1$ the identity holds, so the two sides have equally many powers of $Q$, counting repetitions. The side made up of the positive coefficients on the left has at most
$$
             \sum_{l=0}^d b^{d-l}b^l=(d+1)b^d\le(2b)^d<Q
$$
terms since $|\binom{-r'}u|=\binom{r'+u-1}u\le b^u$. All deletions used number at most $\delta+2s+1$. Multiplying both sides by a common power to clear negative exponents and using base-$Q$ uniqueness gives equality of multisets. Thus (2) holds with $f$ replaced by $1/f$ as well. Subtract the constant-one identity to obtain the homogeneous recurrence for $V$.

Let $v(z)$ denote the full diagonal of $V$. Match the mean values of $V$ at deletion counts $0,\ldots,s$ by a linear combination of fixed monomials of degrees $m-i$, $0\le i\le s$. This is possible since the matrix of averages has entries $\binom{b-m+i}l/\binom bl$ and is invertible by consecutive differences. Such a combination obeys the same homogeneous recurrence. Averaging (2) at each $w=0,\ldots,\delta+s$ gives agreement of the means at $w+d$ from the preceding $d$ means, as the new coefficient is $\binom{b-w}d>0$. Hence the diagonal of the combination agrees with $v$ to order $\delta+2s+2$ at one. Indeed in the diagonal formula the average at $w$ deletions has factor $\binom bw z^{b-w}(1-z)^w$.

The polynomial $v$ is nonzero. Otherwise all the deletion averages would vanish by independence of these basis polynomials. For $w\le s$ the powers $1/f$ would sum to $\binom bw<Q$ on that layer. Base expansion forces each to equal one. Thus the first $s+1$ deletion averages of $P$ would also be zero. Its diagonal, supported in $[m-s,m]$, would be identically zero by the same invertible matrix. But the sum of the two diagonals at $1/2$ is the strictly positive average of $P^2/f$ on the exceptional row.

With $\mathcal D=z\,d/dz$ consider
$$
                 \prod_{i=0}^s(\mathcal D-m+i)\,v(z).
$$
This polynomial is nonzero, since its kernel consists of polynomials supported in $[m-s,m]$, and no nonzero such polynomial vanishes at two to order $k>s$. At zero its order is at least $m+1$, since the operator kills the lowest $s+1$ possible degrees. At one the comparison with the combination of monomials gives order at least $\delta+s+1$. At two the order is at least $k-s-1$. These sum to $b+1$, impossible for degree at most $b$. This proves the theorem.

## Reproduction

Run **python -B band.py** and **python -B odd77.py** in this directory with Python 3.10 or newer. The [checker](band.py) uses [oddwide.py](oddwide.py) for the finite binary test, verifies the parameter table and example exactly, and samples the binomial identities and the deletion recurrence. The arguments for arbitrary dimensions and the matrix determinant are algebraic.
