# The logarithmic correction to the maximum size of a non-overlapping code

Let $S_n(q)$ be the largest size of a set of length-$n$ words over a $q$-letter alphabet such that no nonempty proper prefix of a word equals a suffix of any word in the set. The condition includes a word paired with itself. Fix an integer $q\ge2$, and write

$$
b=\frac1q,\qquad a=1-b,\qquad
\lambda_s=\frac1s\left(1-\frac1s\right)^{s-1}\quad(s\ge2).
$$

**Theorem.** For fixed $q$ and $n\to\infty$,

$$
\frac{S_n(q)}{q^n}
\le a\,\lambda_{n-\lceil\log_q n\rceil-1}+O_q(n^{-2}).
$$

In particular,

$$
\frac{nS_n(q)}{q^n}
=\frac{a}{e}\left(1+\frac{\log_q n}{n}\right)+O_q(n^{-1}).
$$

The upper bound is the subject of the proof below. The matching constructive lower bound is due to Naoki Yoshida in [A positive logarithmic correction for non-overlapping codes](https://doi.org/10.5281/zenodo.24690069), also available with [source and programs](https://github.com/Crazykimwipe/non-overlapping-codes-second-order). Sections 1–5 give an upper bound without assuming the lower bound. Section 6 proves both bounds with absolute constants. Simon R. Blackburn proved the upper bound $a/e+O_q(n^{-1/4})$ for the normalized maximum in [A tight upper bound on non-overlapping codes, Theorem 1](https://arxiv.org/pdf/2611.21913v2#page=3). We use his split representation, truncation polynomials and weighted coefficient comparison.

## 1. The split representation and elementary bounds

Put $p=S_n(q)/q^n$. A maximum code is maximal, so [Blackburn, Theorem 6](https://arxiv.org/pdf/2611.21913v2#page=13) gives nonnegative numbers $a_i,b_i$ for $1\le i<n$ after dividing the integer split sizes at level $i$ by $q^i$. In particular $q^i a_i$ and $q^i b_i$ are integers. Both $a_1$ and $b_1$ are positive, and

$$
a_1+b_1=1,\qquad
a_i+b_i=\sum_{j=1}^{i-1}a_j b_{i-j}\quad(2\le i<n),
\qquad p=\sum_{i=1}^{n-1}a_i b_{n-i}.
$$

For $0\le d<n$, define

$$
A_d(z)=\sum_{i=1}^d a_i z^i,\qquad B_d(z)=\sum_{i=1}^d b_i z^i,
\qquad (1-A_d)(1-B_d)=1-z+P_d
$$

when $d\ge1$, and set $A=A_{n-1}$, $B=B_{n-1}$. For $d\ge1$ the polynomial $P_d$ consists precisely of the terms of $A_dB_d$ of degree greater than $d$. It has nonnegative coefficients, and $[z^n]P_{n-1}=p$.

Write $X_d=1-A_d(1)$ and $Y_d=1-B_d(1)$, with $X_0=Y_0=1$. Both sequences are nonnegative and nonincreasing. Indeed, for $d\ge1$ let $\tau_d$ be the smaller of the two positive solutions of $A_d(x)=1$ and $B_d(x)=1$. The positive linear coefficients ensure existence and uniqueness for each equation. Then $P_d(\tau_d)=\tau_d-1\ge0$, so $\tau_d\ge1$. Thus, as in [Blackburn, Lemma 7](https://arxiv.org/pdf/2611.21913v2#page=14),

$$
X_dY_d=P_d(1)\le \frac{\tau_d-1}{\tau_d^{d+1}}
\le \lambda_{d+1}\le\frac1{d+1}.
\tag{1}
$$

Here $\lambda_s=\max_{x\ge1}(x-1)x^{-s}$ by differentiation. Also, for $2\le i<n$,

$$
a_i+b_i=[z^i]P_{i-1}\le X_{i-1}Y_{i-1}\le 1/i.
\tag{2}
$$

Since $(1-A)(1-B)\equiv1-z\bmod z^n$, for $0\le i<n$ we have

$$
X_i=[z^i]\,(1-B)^{-1},\qquad Y_i=[z^i]\,(1-A)^{-1},\qquad
\sum_{j=0}^i X_jY_{i-j}=1.
\tag{3}
$$

In particular, for $1\le i<n$,

$$
X_i=\sum_{j=1}^i b_jX_{i-j},\qquad
Y_i=\sum_{j=1}^i a_jY_{i-j},\qquad
\sum_{j=1}^i a_j(Y_{i-j}-Y_i)=X_iY_i.
\tag{4}
$$

The final equality follows by subtracting $A_i(1)Y_i$ from $Y_i$. We also have

$$
Y_{h-i}Y_i\le Y_h\qquad(0\le i\le h<n).
\tag{5}
$$

To see this, expand $(1-A)^{-1}=\sum_{r\ge0}A^r$. The coefficient of degree $h$ sums the weights of ordered compositions of $h$, with each part $j$ contributing a factor $a_j$. The product on the left counts just those compositions having a partial sum $i$, and positive part sizes make the cut unique.

## 2. A family of weights

We use the coefficient comparison from [Blackburn, Lemma 8](https://arxiv.org/pdf/2611.21913v2#page=15) with a choice of weights depending on the early split sizes. Suppose $W(z)=\sum_{h\ge0}w_h z^h$ has $w_0=1$, nonnegative coefficients, and both $W(1-A)$ and $W(1-B)$ have nonnegative coefficients through degree $n-1$. Then

$$
p\le [z^n]W P_d\qquad(1\le d<n).
\tag{6}
$$

Indeed, with $U=A-A_d$ and $V=B-B_d$,

$$
W(P_d-P_{n-1})=U W(1-B)+V W(1-A)+WUV.
$$

The degree-$n$ coefficient is nonnegative because $U,V$ have zero constant term. Taking $W=1/(1-z)$, permissible by (3), gives $p\le P_d(1)$.

More generally, with $D(0)=0$ and $W=(1-D)/(1-z)$, we have

$$
W(1-A)\equiv\frac{1-D}{1-B},
\qquad
W(1-B)\equiv\frac{1-D}{1-A}
\pmod{z^n}.
\tag{7}
$$

Taking $D(z)=\min(a_1,b_1)z$ works because $A-D$ and $B-D$ have nonnegative coefficients. In that case $w_h=1-\min(a_1,b_1)$ for $h\ge1$.

Now assume $\min(a_1,b_1)=b$. Exchange the sides if necessary to make $a_1=a$ and $b_1=b$. For $q=2$, orient them so that $a_2=1/4$ and $b_2=0$. This is possible for $n\ge3$ because $q^2(a_2+b_2)=1$ in the binary case. Define

$$
\beta_h=\sum_{j=2}^h b_j=a-Y_h\qquad(h\ge1).
$$

Fix

$$
\varepsilon=a/4,\qquad \sigma=a(a-\varepsilon),\qquad \theta=\sigma/4.
$$

For any $1\le t<n$ with $Y_t\ge\sigma$, take

$$
D(z)=b z+\theta\sum_{i=2}^t b_i z^i,
\qquad
w_0=1,\qquad w_h=a-\theta\beta_{\min(h,t)}\quad(h\ge1).
\tag{8}
$$

These weights satisfy (6). They are nonnegative, and $B-D$ has nonnegative coefficients, so the first series in (7) has the required property. For the second series we claim that

$$
Y_h-bY_{h-1}\ge Y_h/4\qquad(2\le h<n).
$$

When $q\ge3$, (4) gives $Y_h\ge aY_{h-1}$, and $1-b/a\ge1/2$. When $q=2$, the contribution from $a_2Y_{h-2}$ is at least $Y_h/4$ after subtracting the first term. By (5),

$$
\theta\sum_{i=2}^{\min(h,t)} b_iY_{h-i}
\le \frac{\theta}{\sigma}\beta_{\min(h,t)}Y_h
\le Y_h/4.
$$

Thus $[z^h]\,(1-D)/(1-A)\ge0$ for $2\le h<n$. The first two coefficients are $1$ and $a-b$, as needed.

## 3. A bound for coefficients near degree n

For integers $1\le m<n-1$ and $0\le t\le m/4$ put $d=n-m-1$, and suppose $m\ge4$. Define

$$
F=\sum_{h=0}^t [z^{n-h}]P_d.
$$

We claim that, whenever $Y_t\ge\sigma$,

$$
F\le 4\sqrt{\frac{t+1}{\sigma m^3}}.
\tag{9}
$$

Set $L=m-t$. Every contribution $a_i b_j$ to $F$ has $L+1\le i,j\le d$ because $i+j\ge n-t$ and each index is at most $d$. Fix $j$ with a nonempty range of $i$ and write $u=\min(d,n-j)$. The range is contained in $[u-t,u]$, and $u-t\ge m-2t+1\ge m/2$. We first show that

$$
\sum_{i=u-t}^u a_i\le\frac4{\sigma m}.
\tag{10}
$$

If $Y_u\ge\sigma/2$, then $Y_{u-t-1}\ge\sigma/2$, and the sum is at most $X_{u-t-1}\le 2/(\sigma(u-t))$ by (1). If $Y_u<\sigma/2$, then $Y_{u-i}-Y_u\ge\sigma/2$ on this interval. All other terms of the last sum in (4) are nonnegative, hence (1) and (4) bound the sum in (10) by $2/(\sigma(u+1))$.

Summing (10) against $b_j$ gives $F\le4Y_L/(\sigma m)$. In the other direction, each fixed $i$ has at most $t+1$ possible indices $j$, each with $b_j\le1/(L+1)$ by (2). Consequently $F\le(t+1)X_L/(L+1)$. Multiplying these two bounds and using $X_LY_L\le1/(L+1)$ gives (9) because $L+1\ge m/2$.

## 4. A restriction on any code close to the leading constant

Let

$$
\delta=\min(b,\theta\varepsilon),\qquad
\eta=\frac{\delta}{4a},\qquad
\gamma=\min\left(\frac{\eta}{8},\ \sigma\eta^3\left(\frac{\delta}{32e}\right)^2\right),
\qquad \kappa=\frac{a-\delta/4}{e}.
$$

For all sufficiently large $n$ we show that $np\ge\kappa$ forces $\min(a_1,b_1)=b$ and, with the orientation in Section 2,

$$
\beta_h<\varepsilon\qquad(1\le h\le\lfloor\gamma n\rfloor).
\tag{11}
$$

Use $m=\lfloor\eta n\rfloor$ and $d=n-m-1$. If $\min(a_1,b_1)>b$, integrality implies $\min(a_1,b_1)\ge2b$. The linear weight from Section 2 gives $w_h\le a-\delta$ for all $h\ge1$. In this case use $t=0$ in (9).

Otherwise take the orientation in Section 2 and suppose (11) fails. Let $t$ be the first index with $\beta_t\ge\varepsilon$. Since $\beta_1=0$, we have $t\ge2$ and $Y_t\ge aY_{t-1}\ge \sigma$ by (4). Also $t\le m/4$ for all sufficiently large $n$. In (8) we now have $w_h\le a-\delta$ for every $h\ge t$.

In either case, $w_h\le1$ always and $w_h\le a-\delta$ for $h>t$. Thus (1), (6) and (9) imply

$$
p\le(a-\delta)\lambda_{n-m}+4\sqrt{\frac{t+1}{\sigma m^3}}.
$$

If these cases occurred along any infinite sequence with $np\ge\kappa$, we would have

$$
\limsup np
\le \frac{a-\delta}{e(1-\eta)}+4\sqrt{\frac{\gamma}{\sigma\eta^3}}
\le \frac{a-3\delta/4}{e}+\frac{\delta}{8e}
<\kappa.
$$

Here $s\lambda_s\to1/e$, and $(a-\delta)/(1-\eta)=a-(\delta-a\eta)/(1-\eta)\le a-3\delta/4$. This contradiction proves the restriction.

## 5. A stopping index for the final comparison

We may assume $np\ge\kappa$, since otherwise the theorem already holds for sufficiently large $n$. Set

$$
k=\lceil\log_q n\rceil,\qquad
C=16/\kappa,\qquad
K=\max(2/\gamma,aC/\theta).
$$

Let $m$ be the first integer $h\ge k+1$ with

$$
\beta_h\le K(h-k)/n.
\tag{12}
$$

Such an index exists by $h=k+\lceil n/K\rceil$, since $\beta_h\le1$. For sufficiently large $n$ this bound is at most $\lfloor\gamma n\rfloor$, so (11) applies throughout and $Y_m>a-\varepsilon\ge\sigma$.

The choice of $m$ gives

$$
X_m=O_q(1/n).
\tag{13}
$$

Indeed, (4) implies $X_j\ge b^j$, and monotonicity in (3) implies $Y_m\sum_{j=0}^m X_j\le1$. Therefore

$$
\begin{aligned}
(m-k)X_m
&\le\frac1{Y_m}-\sum_{j=0}^{k}b^j\\
&=\frac{\beta_m}{aY_m}+\frac{b^{k+1}}{a}\\
&\le\frac{K(m-k)}{a(a-\varepsilon)n}+\frac1{a n}.
\end{aligned}
$$

Divide by $m-k\ge1$.

Now take $d=n-m-1$. The unweighted degree-$n$ coefficient is exceptionally small. Every term $a_i b_j$ contributing to $[z^n]P_d$ has $i,j\ge m+1$, so (2) bounds each $b_j$ by $X_{j-1}Y_{j-1}\le X_m$. Since $\sum_{i>m}a_i\le X_m$, we get

$$
[z^n]P_d\le X_m^2=O_q(n^{-2}).
\tag{14}
$$

Write $\tau=\tau_d$. By (1) and the unweighted case of (6),

$$
\frac{\kappa}{n}\le p\le P_d(1)\le(\tau-1)\tau^{-(n-m)}.
$$

Consequently $1<\tau\le1+C/n$. To check the upper estimate, put $u=n(\tau-1)>0$. As $n-m\ge n/2$ for large $n$, the quadratic term in the binomial expansion gives $\tau^{n-m}\ge u^2/16$. Thus $\kappa\le u/\tau^{n-m}\le16/u$.

Take (8) with $t=m$. We claim

$$
w_h\le a\tau^{k+1-h}\qquad(1\le h\le m).
\tag{15}
$$

For $h\le k+1$, this follows from $w_h\le a$. For $h\ge k+2$, minimality in (12) gives $\beta_h\ge\beta_{h-1}>K(h-1-k)/n$. Setting $v=h-k-1$, we obtain

$$
w_h\le a-\theta K v/n\le a(1-Cv/n)\le a\tau^{-v}.
$$

The final inequality follows by convexity of $x\mapsto(1+x)^{-v}$ for $x\ge0$ and $\tau-1\le C/n$.

Only $0\le h\le m$ contribute to $[z^n]WP_d$. Use (14) for $h=0$ and (15) for the rest. The coefficients of $P_d$ are nonnegative, so

$$
\begin{aligned}
p
&\le O_q(n^{-2})+
a\tau^{k+1-n}\sum_{h=1}^m \tau^{n-h}[z^{n-h}]P_d\\
&\le O_q(n^{-2})+a\tau^{k+1-n}P_d(\tau)\\
&=O_q(n^{-2})+a(\tau-1)\tau^{-(n-k-1)}\\
&\le O_q(n^{-2})+a\lambda_{n-k-1}.
\end{aligned}
$$

Finally $\lambda_s=1/(es)+O(s^{-2})$, and $k=\log_q n+O(1)$. This gives the asserted upper bound including the coefficient of the logarithmic term. The lower bound in Yoshida's paper has the same coefficient. In particular,

$$
\lim_{n\to\infty}\frac{n}{\log_q n}
\left(\frac{nS_n(q)}{q^n}-\frac{q-1}{qe}\right)=\frac{q-1}{qe}.
$$

This argument leaves the bounded term after removing the logarithmic correction undetermined.

## 6. Uniformity when the alphabet varies

In fact, the estimate has an absolute remainder bound. There are absolute constants $C_0,N_0$ such that for every $n\ge N_0$ and every integer $q\ge2$,

$$
\left|\frac{n S_n(q)}{q^n}
-\frac{1-1/q}{e}\left(1+\frac{\log_q n}{n}\right)\right|
\le \frac{C_0}{n}.
\tag{16}
$$

We give the upper-bound modification first, followed by an independent digit construction for the lower bound. [Yoshida's all-length paper](https://github.com/Crazykimwipe/non-overlapping-codes) includes a uniform estimate with error of order $(\log n)/n$. [His subsequent paper](https://github.com/Crazykimwipe/non-overlapping-codes-second-order) establishes the logarithmic correction for a family of codes for fixed $q$.

### 6.1. A uniform comparison of initial splits

Write $s=\min(a_1,b_1)$, so $1/q\le s\le1/2$. If $q\ge3$ and $s>1/3$, then $s-1/q\ge1/6$. For $q=3$ the case cannot arise, for $q=4,5$ this follows from the allowed integer multiples of $1/q$, and for $q\ge6$ it follows directly. The linear weight $D(z)=sz$ gives a fixed gap. Indeed, take $m=\lfloor n/24\rfloor$ and $d=n-m-1$ in (6). The proof of (9) uses only $Y_t\ge\sigma$ and works with any positive $\sigma$ satisfying that condition. Taking $t=0$ and $\sigma=1$, the single coefficient $[z^n]P_d$ is $O(n^{-3/2})$. Hence, putting $a=1-1/q$,

$$
np\le (a-1/6)n\lambda_{n-m}+O(n^{-1/2})
=\frac{24(a-1/6)}{23e}+O(n^{-1/2})
\le\frac{a-3/23}{e}+O(n^{-1/2}).
$$

This is enough for (16).

In all remaining cases either $s\le1/3$ or $q=2$ and $s=1/2$. Use Sections 2–5 with $b$ replaced by $s$, $a$ by $1-s$, and $k$ by $\lceil\log_{1/s}n\rceil$. Orient the split so $b_1=s$. In the binary case again ensure $a_2=1/4$. The estimate $Y_h-sY_{h-1}\ge Y_h/4$ holds as before, since $s/(1-s)\le1/2$ for $s\le1/3$. In Section 4 omit the case of an unequal initial minimum, which is no longer needed, and take $\delta=\theta\varepsilon$. This removes all dependence of the constants on a vanishing lower bound for $s$.

For clarity, with the substitutions just described, $\varepsilon\ge1/8$, $\sigma\ge3/16$, $\theta\ge3/64$, and $\delta\ge3/512$. The parameters $\eta,\gamma,\kappa$ are bounded away from zero and $\eta\le1/16$. Thus $C,K$ are bounded above, and the estimate in Section 4 has a uniform positive gap. The convergence there is uniform by $\lambda_r=(er)^{-1}+O(r^{-2})$ as $r\to\infty$ and $m=\lfloor\eta n\rfloor$. In Section 5 we have $k\le\lceil\log_2 n\rceil$ and $s^k\le1/n$. All size requirements on $n$ can therefore be met simultaneously. Expansion of $\lambda_{n-k-1}$ gives, uniformly,

$$
np\le\frac1e f_n(s)+O(1/n),\qquad
f_n(x)=(1-x)\left(1+\frac{\log n}{n\log(1/x)}\right).
$$

For $0<x\le1/n$, $f_n(x)=1+O(1/n)$. For $1/n\le x\le1/2$ and large $n$, $f_n$ is decreasing. In fact

$$
f_n'(x)\le-1+\frac{\log n}{n}\frac1{x\log^2(1/x)}.
$$

The maximum of $1/(x\log^2(1/x))$ on this interval occurs at an endpoint. This follows on writing it as $e^v/v^2$ with $v=\log(1/x)$. The positive term is bounded by $\max(1/\log n,\,2\log n/(n\log^2 2))=o(1)$. Thus $f_n(s)\le f_n(1/q)+O(1/n)$ for every admissible $s\ge1/q$, giving the uniform upper bound.

### 6.2. An explicit lower bound with an absolute error constant

Let $\mu=q/(q-1)$ and $m=\lceil 2\log_q n\rceil$. For large $n$ we have $1\le m<n$ uniformly. Take the $m$ base-$q$ digits $d_1,\ldots,d_m$ of the integer

$$
\left\lfloor(1-\mu/n)q^m\right\rfloor
=\sum_{i=1}^m d_i q^{m-i},
$$

allowing leading zeros in the notation. Set $d_i=0$ for $i>m$. Choose integer left sizes $\ell_i=d_i$ for $1\le i<n$, and right sizes $r_1=q-\ell_1$, $r_i=c_i-\ell_i$ where $c_i=\sum_{j=1}^{i-1}\ell_j r_{i-j}$ for $2\le i<n$. For $n\ge8$ both $\ell_1$ and $r_1$ are positive. Thus $c_2=\ell_1r_1\ge q-1$, and for each $i\ge3$,

$$
c_i\ge\ell_1r_{i-1}+\ell_{i-1}r_1
\ge r_{i-1}+\ell_{i-1}=c_{i-1}.
$$

This proves feasibility inductively since $d_i\le q-1$. By [Stanovnik, Moškon and Mraz, Construction 6 and Theorems 3 and 6](https://arxiv.org/pdf/2307.12593), these splits yield a non-overlapping code of size $c_n$. The construction takes all concatenations of a left word and a right word of total length $i$, partitions the disjoint union according to the prescribed sizes below length $n$, and uses all concatenations at length $n$.

Put

$$
L(z)=\sum_{i=1}^m d_i(z/q)^i,\qquad
R(z)=1-\frac{1-z}{1-L(z)}.
$$

The split recurrence says exactly that $[z^i]R=r_i/q^i$ for $1\le i<n$ and $[z^n]R=c_n/q^n$. Compare $L$ with

$$
L_*(z)=\sum_{i\ge1}(q-1)(z/q)^i=\frac{(q-1)z}{q-z},
\qquad E=L_*-L,\qquad \Delta=E(1).
$$

All coefficients of $E$ are nonnegative. The choice of digits gives $\mu/n\le\Delta<\mu/n+q^{-m}\le\mu/n+n^{-2}$. Let $j=\lfloor\log_q(1/\Delta)\rfloor\ge0$. For $i<j$ the coefficient of $z^i$ in $E$ vanishes since any positive digit deficit would contribute at least $q^{-i}>\Delta$ at 1. As $q^{-j-1}<\Delta$, it follows that

$$
j\Delta\le E'(1)
\le(j+1)\Delta+\sum_{i>j+1}(i-j-1)(q-1)q^{-i}
=(j+1)\Delta+\mu q^{-j-1}
\le(j+3)\Delta.
$$

Consequently, since $j=\log_q n+O(1)$ and $L_*'(1)=\mu$,

$$
L'(1)=\mu\left(1-\frac{\log_q n}{n}\right)+O(1/n).
\tag{17}
$$

All constants here and below are absolute.

On $|z|=r=4/3$, one has $|1-L_*(z)|=|1-z|/|1-z/q|\ge1/5$, while

$$
|E(z)|\le E(r)
\le r^m\Delta+\frac{q-1}{q-r}r^{m+1}q^{-m}=o(1).
$$

This is uniform since $r^m\le r n^{2\log_2 r}$ and $2\log_2 r<1$. By Rouché's theorem, $1-L$ has precisely one zero, counted with multiplicity, inside that circle for all sufficiently large $n$. It is a simple real zero $\rho$ in $(1,r)$ because $L(1)<1$ and $L(r)>1$. On the real interval $[1,r]$, the second derivatives of $L$ are uniformly bounded by $L_*''(r)$, which is bounded for $q\ge2$. Also $L'(1)$ is bounded away from zero by (17). Convexity gives $\rho-1=O(1/n)$. Taylor expansion yields

$$
\Delta=(\rho-1)L'(1)+O(n^{-2}),\qquad
x=n(\rho-1)=1+O((\log n)/n),\qquad
L'(\rho)=L'(1)+O(1/n).
$$

The only pole of $R$ inside $|z|=r$ has principal part

$$
\frac{\rho-1}{\rho L'(\rho)}\frac1{1-z/\rho}.
$$

On the circle both $R$ and this principal part are bounded by absolute constants for large $n$. Subtract the principal part and apply Cauchy's coefficient bound to the analytic remainder to obtain

$$
\frac{nc_n}{q^n}
=\frac{x\,\rho^{-n-1}}{L'(\rho)}+O(n r^{-n}).
$$

Since $\rho^{-n-1}=e^{-x}(1+O(1/n))$ and the derivative of $x e^{-x}$ vanishes at 1, we have $xe^{-x}=1/e+O((\log n)^2/n^2)=1/e+O(1/n)$. Finally, (17) gives

$$
\frac{1}{L'(\rho)}
=\frac1\mu\left(1+\frac{\log_q n}{n}\right)+O(1/n).
$$

This proves the uniform lower bound and completes (16).
