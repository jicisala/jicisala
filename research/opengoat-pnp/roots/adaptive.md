# A size cutoff depending on the number of red points

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and arithmetic checks. This note has not undergone peer review or Lean verification.

Let $b=a+\delta$, $\delta\ge0$, $a\ge5$ and $|X|=a+b$. Take integers $0\le h(S)\le|S|$ with $F=2^h$ and $G=2^{|S|-h}$ of multilinear degrees at most $a,b$, respectively. The red points $A$ are those with singleton exponent one. Put $B=X\setminus A$ and $r(S)=|S\cap A|$.

The [constant-width argument](band.md) requires agreement on every input below one fixed size. Here the cutoff falls farther where both the selected and omitted red sets are large. For example at $a=b=5000$ checking fewer than $6.15\cdot10^{-7}$ of **all** inputs suffices once the singleton counts agree. The absolute number of checks is still exponential.

## 1. The tests

For each integer $q\ge0$ take $T(q)$ to be the least power of three strictly exceeding $\delta+q$, allowing one. Let $J(q)$ be the least positive integer $j$ with
$$
                 2^{\,2\cdot3^{2^{j-1}+j}}>(2b)^{q+1}.
$$
Set
$$
 L(q)=J(q)\big(T(q)+q\big)+\delta+3q+2,\qquad
 D(i)=\max\big(\{0\}\cup\{q\ge1:L(q)\le\min(i,a-i)\}\big).
$$
Only integer $q$ are used. In particular $D(i)=0$ for $i\ge a$.

**Theorem.** To force $|A|=a$ and $h=r$ everywhere, check $h(S)=r(S)$ whenever
$$
                      |S|<a-D(r(S)),                          \tag{1}
$$
and add **either** A or B below.

**A. Tests strictly below size $a$.** Check all inputs with $|S|<a$ and $r(S)\le R$. For $b<2^{81}$ any applicable row gives valid parameters.

| Maximum $\delta$ | Minimum $a$ | $R$ | $H$ |
|---:|---:|---:|---:|
| 5 | 140 | 100 | 29 |
| 7 | 144 | 100 | 31 |
| 12 | 268 | 183 | 72 |
| 25 | 358 | 228 | 90 |

Alternatively, for any $b$ use
$$
 \ell=\left\lceil\frac{L(0)+1}{3}\right\rceil+\lceil\log_2 L(0)\rceil,\qquad
 H=2^\ell-1,\qquad R=45H,
$$
provided $a\ge48H$. This holds eventually for each fixed gap.

**B. Allowing size $a$.** Check all inputs with $|S|\le a$ and $r(S)<L(0)$. There is no additional parameter restriction. For example at $a=b=5000$ we have $L(0)=3$, so the size-$a$ tests involve at most two red points.

Both criteria are sufficient conditions. No assumption on the complementary inputs is needed.

## 2. Low red ranks

For $0\le i<a$ we have $D(i)<a-i$. Thus (1) includes all entirely red sets of size less than $a$. The [red vertex bound](../higher/fourpoint.md#a-bound-on-red-vertices) gives $p=|A|\le a+1$ and [reflection](../general/README.md#1-proof-of-the-reflection-lemma) gives $p\equiv a$ modulo three, hence $p\le a$.

For B, on entirely blue sets $F=1$ through size $a$, hence everywhere on the blue cube by the degree bound. There $G=2^{|S|}$ has degree $|B|$, so $p=a$. Moreover on any red rank below $L(0)$ we have $F=2^r$ by the same interpolation. Indeed every subset of an input on such a rank having size at most $a$ is tested, and $F-2^r$ has degree at most $a$.

For A, the [color-count and local congruence arguments](extension.md#1-the-color-count-and-the-first-rows) give $p=a$ and $h\equiv r$ modulo six through red rank $H$. To verify their scope, the entirely blue restriction of $F-1$ has only degree $a$ with nonnegative coefficients. The polynomial
$$
 F(S)-(-1)^aF(S^c)-2^{r(S)}+(-1)^a2^{a-r(S)}
$$
has degree at most $a-1$ since $p\le a$. It vanishes modulo 63 on the tests of A by reflection, hence on all rows through $R$ by interpolation there. These facts suffice for the cited color count. For a fixed blue set of size $a-i$ with $i\le R$, any coefficient of $F-2^r$ below degree $a$ with this blue part would use fewer than $i$ red points. Such terms vanish by A, so all the upper sums and complementary coefficients in the local argument are unchanged. The congruence calculation uses only $H,R,a$ and the associated incidence bounds from that reference.

Suppose there is an integer discrepancy and let $k$ be its least possible red count. For either option we claim $k\ge L(0)$. This was proved for B. For A all rows through $R$ have only degree-$a$ discrepancy monomials. In the unbounded range the [binary induction](allgaps.md#2-a-binary-bound-without-a-size-cutoff), including its initial step, applies through $H$. After $j=\lceil(L(0)+1)/3\rceil$ steps a nonzero coefficient of degree $a$ at a red rank below $L(0)$ would have two-adic valuation at least $3j-1\ge L(0)$. Yet such a coefficient is $2^{h(S)}-2^{r(S)}$, of valuation at most $r(S)$. This excludes every discrepancy at those ranks.

For the table $J(0)\le2$, and $L(0)\le H+1$ in each line. The [homogeneous first-row proof](extension.md#2-the-first-exceptional-row) excludes $k\le H$. In detail, the cited binary tests handle the rank-one coefficients and give nonnegativity through at least $\delta+1$. For $2\le k\le H$ the normalized discrepancy on a first row is homogeneous of degree $a-k$, and through $k-1$ blue deletions the normalized values are powers of $2^{378}$. Nonnegativity and the deletion sum exclude $k<\delta+2$. For $k\ge\delta+2$ the one-deletion identity and Euler derivative exclude the row. All these steps use only agreement below size $a$ on the low red ranks and the congruence just proved.

## 3. Choosing the width after locating a discrepancy

The integers $L(q)$ are strictly increasing. Consequently $D(i)=D(a-i)$ on $0\le i\le a$ and neighboring values of $D$ differ by at most one. This last property ensures that the red deletions needed by reflection are covered.

Take the first exceptional red set $I$ of size $k$. Use
$$
 q=D(k),\qquad m=a-k,\qquad s=\min(m,q),\qquad
 f(Y)=2^{h(I\cup Y)-k},\quad P=f-1,\quad V=1/f-1
 \quad(Y\subseteq B).
$$
We have $k\ge L(q)$ by construction for positive $q$ and by Section 2 for zero. The following are exactly the local data needed for [the interpolation with several degrees](band.md#2-lifting-with-several-consecutive-degrees).

* Minimality gives $\deg P\le m$ and $\deg(2^{|Y|}V)\le b-k$, since the discrepancies in both factors need at least $k$ red points in every monomial. Thus $V$ has order at least $k$ at two. By (1), $P$ has no degree below $m-s$.
* If $W\subseteq B$ has size $w<k-q$, the complement of $I\cup(B\setminus W)$ has red count $a-k$ and size $m+w<a-D(a-k)$. It satisfies (1). Its blue deletions also satisfy (1), and its red deletions do so because $D(a-k-1)\le q+1$ whenever they exist. Reflection therefore gives $63\mid P(B\setminus W)$ in the dyadic rationals.

No other row is used in that interpolation. With $J=J(q)$, $M=T(q)+q$, its last cutoff is $k-q-JM\ge\delta+2q+2$. Thus $f$ through $\delta+2s+1$ blue deletions takes powers of a single base greater than $(2b)^{q+1}$. The same proof covers $q=0$. In that case the binomial matrix has size one, the chosen power $t$ is at least $T(0)>\delta$, and the bound on the valuation loss at step $j$ follows from $1+\lfloor(k-w-1)/t\rfloor\le j+2$. The [deletion recurrence and Euler operator](band.md#3-deletions-and-the-euler-operator) now give a nonzero polynomial of degree at most $b$ with total zero multiplicity at least $b+1$. For $s=0$ this uses the one-deletion recurrence and a single derivative. The contradiction proves the theorem.

## 4. Fraction of inputs tested

Assume the singleton counts agree. With the inner sum empty when its upper limit is negative, the exact number of tested inputs is
$$
      \sum_{i=0}^a \binom ai \sum_{j=0}^{c_i-1}\binom bj .
$$
Use $c_i=a-i-D(i)$, increasing it to $a-i$ for $i\le R$ in A or to $a-i+1$ for $i<L(0)$ in B. Here are upper bounds for either choice, using the first applicable row of the table for A.

| $a$ | $b$ | $L(0)$ | $\max D$ | Fraction of the full cube |
|---:|---:|---:|---:|---:|
| 1000 | 1000 | 3 | 42 | $<0.04$ |
| 5000 | 5000 | 3 | 242 | $<6.15\cdot10^{-7}$ |
| 5000 | 5025 | 54 | 217 | $<2.17\cdot10^{-6}$ |
| 20000 | 20000 | 3 | 728 | $<1.6\cdot10^{-13}$ |

For fixed $\delta$ either option tests at most
$$
                \exp\!\left(-\Omega\!\left(\frac{a}{(\log\log a)^2}\right)\right)
$$
of the full cube as $a$ grows, taking the unbounded parameters for A. This bound also holds for B uniformly in $\delta\ge0$.

Indeed put $g=\log_2\log_2 a$. First suppose $\delta\le a/(12g)$ and take $q=\lfloor a/(32g)\rfloor$. We have $J(q)\le g+O(1)$ since $(q+1)\log_2(2b)=O(a\log a)$. Also $T(q)\le3(\delta+q)$ for positive $q$. Hence
$$
 L(q)\le (g+O(1))(3\delta+4q)+\delta+3q+2
       \le (3/8+o(1))a .
$$
For $0.4a\le i\le0.6a$ it follows that $D(i)\ge q$ and $i\ge L(0)$. In A for fixed gap, $J(0)=O(\log\log\log a)$ gives $R=o(a)$, so neither extra test applies in this interval. Thus a tested uniform random subset either has red count outside that interval or has total size less than $a-q$. The probability is at most
$$
                 2e^{-a/50}+\exp(-2q^2/(a+b)).
$$
Here a sum of $n$ independent fair bits deviates by $t$ in a specified direction with probability at most $\exp(-2t^2/n)$, by applying the exponential moment bound $\cosh(u/2)^n\le\exp(nu^2/8)$ at $u=4t/n$. Finally for $\delta>a/(12g)$ every test in B has size at most $a$, with probability at most $\exp(-\delta^2/(2(2a+\delta)))$. This gives the same asymptotic bound.

Run **python -B adaptive.py** for the [exact counts and parameter checks](adaptive.py), and **python -B extension.py** and **python -B odd77.py** for the finite low-rank tests. The bounds for arbitrary sizes are proved algebraically.
