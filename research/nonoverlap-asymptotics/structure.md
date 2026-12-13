# The shape of a maximum split for fixed alphabet size

This supplement uses the notation, numbered equations and theorem in [the upper-bound proof](upper.md), including the matching lower bound there. We also use the construction direction of [Stanovnik, Moškon and Mraz](https://arxiv.org/abs/2307.12593). Every nonnegative integer split satisfying the count recurrence and having both first-level parts nonempty can be realized, so replacing a split by a feasible one cannot improve an optimum. All limits here keep the integer $q\ge2$ fixed.

**Theorem.** For every sufficiently large $n$, orient any maximizing split as in Section 2 of the upper-bound proof, with $a_1=a$, $b_1=b$ and, in the binary case, $b_2=0$. Let $s$ be the first index $i\ge2$ with $b_i>0$. Then

$$
s=\log_q n+O_q(1).
$$

For $q=2$ we may assign the entire level $n-1$ to the right, since either side contributes equally there. With this convention, write $H$ for the last index with $a_H>0$. Then for every maximizing split in this orientation

$$
0\le q^i a_i\le q-1\quad(1\le i<n),\qquad
\log_q n-O_q(1)\le H\le 2\log_q n+O_q(1).
$$

In particular, for fixed $q$ and all sufficiently large $n$ we have $H<n/(q+1)+1$. Exchanging the two sides of the entire split preserves the recurrence and objective, so the construction gives a maximum with empty right parts for every $i>n/(q+1)+1$. This is the fixed-alphabet eventual version of [Conjecture 1 of Stanovnik, Moškon and Mraz](https://arxiv.org/pdf/2307.12593#page=19). The threshold for $n$ may depend on $q$.

## 1. The first right count beyond level one

The matching asymptotic bounds imply $np\to a/e>\kappa$, so Section 4 of the upper-bound proof justifies the orientation and (11). If there is no positive $b_i$ beyond level one, set $s=n$ temporarily. For $1\le i<s$, the recurrence gives $a_i=ab^{i-1}$, $X_i=b^i$ and $Y_i=a$. By (6),

$$
\kappa/n\le p\le P_{s-1}(1)=ab^{s-1}.
$$

It follows that $s\le\log_q n+O_q(1)$, ruling out $s=n$ for large $n$.

Write $k=\lceil\log_q n\rceil$. Suppose along a sequence of maximizing splits that $k-s\to\infty$. Integrality gives $n\beta_s\ge n q^{-s}\ge q^{k-s-1}$. Use the constants $C,K$ of Section 5, but change the stopping rule. Put $k'=s-1$ and let $m$ be the first $h\ge s$ with

$$
\beta_h\le K(h-k')/n.
$$

As before $m\le k'+\lceil n/K\rceil\le\lfloor\gamma n\rfloor$, so $Y_m>a-\varepsilon$. Moreover

$$
m-k'\ge n\beta_s/K\ge q^{k-s-1}/K.
$$

Hence $m>k$ eventually and $(m-k')/(m-k)\to1$. Keeping the **original** index $k$ in the estimate for the geometric prefix gives

$$
(m-k)X_m\le\frac{\beta_m}{aY_m}+\frac{b^{k+1}}a
\le \frac{K(m-k')}{a(a-\varepsilon)n}+\frac1{an}.
$$

In particular $X_m=O_q(1/n)$. Take $d=n-m-1$. The proofs of (14) and $1<\tau_d\le1+C/n$ apply unchanged. For (15), use the modified stopping rule with $k'$ in place of $k$. For $k'+2\le h\le m$ the strict inequality $\beta_h\ge\beta_{h-1}>K(h-1-k')/n$ is exactly what is needed. For smaller positive $h$ use $w_h\le a$. This gives

$$
p\le a\lambda_{n-k'-1}+O_q(n^{-2})
=\frac a{en}\left(1+\frac{s}{n}\right)+O_q(n^{-2}),
$$

where the error is uniform since $s=O_q(\log n)$. Comparing with $p=\frac a{en}(1+\frac{\log_q n}{n})+O_q(n^{-2})$ contradicts $k-s\to\infty$. This proves the first assertion. In particular

$$
X_{s-1}=b^{s-1}=O_q(1/n),\qquad
\sum_{i=s}^{n-1}a_i\le X_{s-1},\qquad b_i\le X_{s-1}\quad(s\le i<n),
\tag{S1}
$$

the last inequality following from (2).

## 2. Where the mass of the truncated product lies

For the rest of the proof let $d=n-s$. Every pair in $[z^n]P_d$ has both indices at least $s$. Thus (S1) gives $[z^n]P_d\le X_{s-1}^2=O_q(n^{-2})$. The linear weight in Section 2, namely $W=(1-bz)/(1-z)$, gives

$$
p\le aP_d(1)+b[z^n]P_d.
$$

Together with (1), $d/n\to1$ and $np\to a/e$, this implies

$$
nP_d(1)\longrightarrow1/e.
$$

Set $\tau=\tau_d$ as in (1). We have

$$
nP_d(1)\le n(\tau-1)\tau^{-d-1}\le n\lambda_{d+1}\longrightarrow1/e.
$$

The binomial estimate of Section 5 gives $n(\tau-1)=O_q(1)$. Every limit point $v$ of $n(\tau-1)$ must satisfy $ve^{-v}=1/e$. The unique maximizer on $[0,\infty)$ is $v=1$, hence $n\log\tau\to1$.

For a point $t$, denote by $\delta_t$ the unit mass at $t$. Consider the finite positive measures

$$
M_n=n\sum_{j=d+1}^{2d}([z^j]P_d)\,\delta_{j/n}
$$

on $[0,2]$. Their masses tend to $1/e$. Any subsequential weak limit $M$ is supported on $[1,2]$, since $(d+1)/n\to1$. Uniform convergence of $\exp(tn\log\tau)$ on $[0,2]$ and $P_d(\tau)=\tau-1$ imply

$$
\int e^t\,dM(t)=\lim nP_d(\tau)=1
$$

along that subsequence. Since $e^t>e$ for $t>1$, we must have $M=e^{-1}\delta_1$. Finite positive measures of uniformly bounded mass on a compact interval are sequentially weakly compact, so the whole sequence converges. In particular, for every complex $u$,

$$
nP_d(e^{u/n})\longrightarrow e^{u-1}.
\tag{S2}
$$

## 3. The two limiting factors

Define

$$
L_n=n\sum_{i=s}^d a_i\,\delta_{i/n},\qquad
R_n=\sum_{i=s}^d b_i\,\delta_{i/n},\qquad
c_n=n b^{s-1},\qquad \mu=1/a .
$$

By (S1) the masses and $c_n$ are uniformly bounded. From any sequence of lengths and maximizing splits, take a subsequence on which $L_n\Rightarrow L$, $R_n\Rightarrow R$ and $c_n\to c$. Here $\Rightarrow$ denotes weak convergence of finite measures on $[0,1]$. In particular $R$ is atomless. Indeed, by (S1), for any open interval $J$ in $[0,1]$ the mass $R_n(J)$ is at most $C_q(|J|+2/n)$. The lower semicontinuity bound $R(J)\le\liminf R_n(J)$ gives the claimed conclusion by shrinking $J$.

The prefix $a_i=ab^{i-1}$ for $i<s$ has total $1-b^{s-1}$, first moment tending to $\sum_{i\ge1}iab^{i-1}=\mu$, and bounded second moment. Taylor expansion at $u=0$ of the prefix terms $e^{ui/n}$ therefore gives, for each fixed complex $u$,

$$
\begin{aligned}
n(1-A_d(e^{u/n}))&\longrightarrow F(u)=c-\mu u-\int e^{ut}\,dL(t),\\
1-B_d(e^{u/n})&\longrightarrow G(u)=a-\int e^{ut}\,dR(t).
\end{aligned}
$$

The prefix remainder after multiplying by $n$ is $O_q(|u|^2 e^{|u|}/n)$. All limiting transforms are entire, by the absolutely convergent exponential series integrated against finite measures on a bounded interval. Substituting in the polynomial identity of Section 1 and using (S2) yields

$$
F(u)G(u)=e^{u-1}-u.
\tag{S3}
$$

The right side has a zero of order exactly two at $u=1$. We have $F'(1)=-\mu-\int te^t\,dL(t)<0$. If $R$ were zero then $G\equiv a$, impossible because $F$ cannot have a double zero at $1$. Since $R$ is nonzero and atomless, it has positive mass on $(0,1]$ and $G'(1)=-\int te^t\,dR(t)<0$. Thus both $F(1)$ and $G(1)$ vanish.

We claim $L$ is supported on $\{0\}$, allowing $L=0$. Otherwise put $\ell=\max\operatorname{supp} L>0$ and $r=\max\operatorname{supp} R>0$. We must have $\ell+r\le1$. If the sum exceeded one, choose open neighborhoods $U,V$ of the two support points with $x+y>1+\zeta$ for all $x\in U,y\in V$ and some $\zeta>0$. Both limiting neighborhood masses are positive. For each $n$, every such pair contributes to $P_d$, and

$$
M_n([1+\zeta,2])\ge L_n(U)R_n(V).
$$

This contradicts the weak convergence of $M_n$, using the lower bounds for open sets and the upper bound for the closed interval on the left.

For real $u\to+\infty$, the function $e^{-\ell u}F(u)$ stays bounded. Also $e^{-ru}G(u)\to0$, since $\int e^{u(t-r)}\,dR(t)\to R(\{r\})=0$ by dominated convergence. As $\ell+r\le1$, we obtain $e^{-u}F(u)G(u)\to0$, contradicting (S3), whose right side divided by $e^u$ tends to $1/e$. This proves the support claim.

Now $F(1)=0$ gives $F(u)=\mu(1-u)$. Dividing (S3) for $u\ne1$,

$$
G(u)=a\left(1-\int_0^1 e^{(u-1)t}\,dt\right).
$$

This also holds at $u=1$ by continuity. Consequently $R(dt)=ae^{-t}\,dt$ on $[0,1]$. Indeed, equality of the entire transforms implies equality of all moments by differentiation at zero, and polynomials are dense in the continuous functions on $[0,1]$.

These conclusions hold along every convergent subsequence just considered. Compactness therefore gives, for each fixed $0<\xi<1$,

$$
n\sum_{\lceil\xi n\rceil\le i\le d}a_i\longrightarrow0,
\qquad R_n\Rightarrow ae^{-t}\,dt .
\tag{S4}
$$

In the first limit use the closed interval $[\xi,1]$ and the fact that every possible $L$ is supported at zero. The endpoint mass of $L$ at zero need not have been unique. Both conclusions are uniform over all oriented maximizing splits, since failure of uniformity would furnish a contradicting sequence of maximizers.

## 4. Removing late left parts

Fix $0<\xi<1$, let $J=\lceil\xi n\rceil$ and consider $n$ large enough that $2\le J$ and $n-J\le d$. Since the limiting distribution in (S4) is continuous, its distribution functions converge uniformly on $[0,1]$. This follows by subdividing into a finite grid on which the limiting mass of each subinterval is small and applying monotonicity between grid points. The same argument applies after multiplying $R_n$ by $e^t$. Thus uniformly for $1\le h\le n-J$,

$$
Y_h=a-R_n([0,h/n])=ae^{-h/n}+o(1),
\qquad \sum_{j=s}^h b_j e^{j/n}=a h/n+o(1).
\tag{S5}
$$

For $2\le h\le n-J$, let

$$
D_h=[z^h]\frac{1-B}{1-A}
=Y_h-bY_{h-1}-\sum_{j=s}^h b_jY_{h-j}.
$$

We may use $Y_{h-j}=ae^{-(h-j)/n}+o(1)$ in the last sum, with one exception at $j=h$. At that endpoint $Y_0=1$, and its contribution to the error is $O_q(1/n)$ by (S1) when $h\ge s$. The uniform errors in the rest sum to $o(1)$ because $\sum b_j\le1$. By (S5) we obtain

$$
D_h=a^2 e^{-h/n}(1-h/n)+o(1)
\qquad(2\le h\le n-J)
\tag{S6}
$$

uniformly, including fixed small values of $h$. The leading expression is at least $a^2e^{-1}\xi$. Separately, $D_1=a-b$.

Replace $A$ by $A'=A_{J-1}$, keeping the original splits through $J-1$ and assigning all words at every later level to the right. This always gives a feasible integer construction. Denote $Y'_h=[z^h]\,(1-A')^{-1}$. By nonnegativity $0\le Y'_h\le Y_h\le1$ for $h<n$. From the difference of the two reciprocal series, uniformly for $0\le h\le n-J$,

$$
0\le Y_h-Y'_h
=[z^h]\frac{A-A'}{(1-A)(1-A')}
\le(h+1)\sum_{i=J}^{n-J}a_i=o(1)
$$

by (S4), interpreting an empty sum as zero. Thus $D'_h=[z^h]\,(1-B)/(1-A')$ differs from $D_h$ by $o(1)$ in this range, since $B(1)\le1$. In particular $D'_h>0$ for all $2\le h\le n-J$ for large $n$, and $D'_1=a-b$ exactly.

For the original and modified constructions, place the entire level-$n$ code on the right. The formal series $\widehat B=1-(1-z)/(1-A)$ and $\widehat B'=1-(1-z)/(1-A')$ give the normalized right counts through degree $n$, by the split recurrence, including the code sizes $p,p'$ at degree $n$. Hence

$$
p'-p=[z^n]\frac{(1-z)(A-A')}{(1-A)(1-A')}
=\sum_{i=J}^{n-1}a_iD'_{n-i}.
$$

The last step uses $1-\widehat B\equiv1-B\bmod z^n$. Every summand is nonnegative, while $p'\le p$ by optimality. All $a_i$ with $J\le i\le n-2$ therefore vanish. If $q>2$, strict positivity at $h=1$ also forces $a_{n-1}=0$. If $q=2$, either assignment at the last split has the same objective because $a_1=b_1$. Assign the entire last split to the right in that case. As $\xi$ was arbitrary, $H=o(n)$.

## 5. A comparison near the final coefficient

First, $H\ge s-1=\log_q n+O_q(1)$. As $H=o(n)$, we have $A=A_d$ for large $n$ and $d=n-s$. In Section 3 we saw that every convergent subsequence of the three bounded quantities there has $F(u)=\mu(1-u)$. At $u=0$ this gives

$$
n(1-A(1))\longrightarrow\mu.
\tag{S7}
$$

For a series $T$ with zero constant coefficient define

$$
\mathcal B_T(z)=1-\frac{1-z}{1-T(z)},\qquad
\Phi_T(z)=az-(1-bz)T(z),\qquad
K_T(z)=\frac1{1-z+\Phi_T(z)}.
$$

In particular $\mathcal B_A=\widehat B$. Let $\|V\|_1$ denote the sum of absolute values of all coefficients of $V$. Consider any sequence of polynomials $T=T_n$ of degree at most $M=M_n=o(n)$, with $M\ge2$, zero constant coefficient and linear coefficient $a$, satisfying

$$
\|\Phi_T\|_1=O_q(1/n),\qquad n\Phi_T(1)\longrightarrow1.
\tag{S8}
$$

The polynomial $A$ satisfies these conditions with $M\ge H$. Indeed, let $G_0(z)=az/(1-bz)$. Then $\Phi_A=(1-bz)(G_0-A)$ and the equal prefixes through $s-1$ give

$$
\|G_0-A\|_1\le b^{s-1}+\sum_{i=s}^{n-1}a_i=O_q(1/n).
$$

The second condition follows from $\Phi_A(1)=a(1-A(1))$ and (S7).

We establish estimates valid even for auxiliary polynomials with no associated feasible split. Omit the subscript $T$ for a moment, write $K_h=[z^h]K$ and $\Delta K_h=K_h-K_{h-1}$, with $K_{-1}=0$. Since $K_0=1$ and

$$
\Delta K_h=-\sum_{j=1}^{\min(h,M+1)}\Phi_j K_{h-j}
\quad(h\ge1),\qquad \Phi_j=[z^j]\Phi,
$$

the running maximum of $|K_h|$ grows by a factor at most $1+\|\Phi\|_1$ per step. Thus $K_h=O_q(1)$ for $0\le h\le n$, and $\Delta K_h=O_q(1/n)$ for $1\le h\le n$. When $M+1\le h\le n$, replace each $K_{h-j}$ by $K_{h-1}$ in the sum. The accumulated error in this single step is $O_q(M/n^2)$, giving

$$
\Delta K_h=-\Phi(1)K_{h-1}+O_q(M/n^2).
$$

In the first $M$ steps the total change was $O_q(M/n)$. Thereafter the recurrence has multiplier $1-\Phi(1)$ in $(0,1)$ for large $n$, so comparison with $(1-\Phi(1))^h$ has uniform error $O_q(M/n)=o(1)$. Consequently

$$
K_h=e^{-h/n}+o(1)\quad(0\le h\le n),\qquad
\Delta K_h=-e^{-h/n}/n+o(1/n)\quad(M+1\le h\le n)
$$

uniformly. Put $v_h(T)=[z^h]\mathcal B_T$. Since $(1-T)^{-1}=(1-bz)K_T$, we have $v_1(T)=b$ and $v_h(T)=-\Delta K_h+b\Delta K_{h-1}$ for $h\ge2$. Thus

$$
v_h(T)=O_q(1/n)\quad(2\le h\le n),\qquad
v_h(T)=ae^{-h/n}/n+o(1/n)\quad(M+2\le h\le n).
\tag{S9}
$$

For any two such polynomials $T,U$ with the same degree bound $M$, consider $n-M\le h\le n$. Uniformly in this range,

$$
[z^h]\,(1-\mathcal B_T)(1-\mathcal B_U)
=-\frac{a^2}{en}+o(1/n).
\tag{S10}
$$

Indeed the two linear-in-series contributions sum to $-2a/(en)+o(1/n)$. The convolution terms at indices $1$ and $h-1$ sum to $2ba/(en)+o(1/n)$. Where both indices are at least $M+2$, each product equals $a^2 e^{-h/n}/n^2+o(n^{-2})$, with $n+o(n)$ such terms. The remaining $O(M)$ products are each $O_q(n^{-2})$. Adding gives (S10).

## 6. Carrying the left counts

Write $f(T)=[z^n]\mathcal B_T$. Suppose $T=\sum_{i=1}^M d_i q^{-i}z^i$ with nonnegative integer $d_i$, $d_1=q-1$ and

$$
T(1)=1-\mu/n+o(1/n).
$$

For large $n$ this is less than one. Whenever $d_i\ge q$ for some $i\ge2$, one may subtract $q$ from $d_i$ and add one to $d_{i-1}$. Carrying in descending order gives a polynomial $T^*$ with every digit between zero and $q-1$. The procedure preserves $T(1)$, so the first digit remains $q-1$. Every carry adds $q^{1-i}z^{i-1}(1-z)$ to the polynomial. Consequently

$$
T^*-T=(1-z)V
$$

for a polynomial $V$ of degree at most $M-1$ with nonnegative coefficients, nonzero if any carry occurred.

The new polynomial is feasible. With integer counts $\ell_1=q-1$, $r_1=1$, the available total at level two is $q-1$. At level $i\ge3$ the two endpoint contributions give a total at least $\ell_{i-1}+(q-1)r_{i-1}\ge q-1$ by induction. We may therefore use any left digits in $\{0,\ldots,q-1\}$ at the remaining levels, including zero after $M$.

Assume $T$ satisfies (S8). Since the coefficients of $T^*$ are bounded by the corresponding coefficients of $G_0$,

$$
\|G_0-T^*\|_1=1-T(1)=O_q(1/n).
$$

Hence $T^*$ also satisfies (S8). By direct subtraction of the formal fractions,

$$
f(T^*)-f(T)=-[z^n] V(1-\mathcal B_T)(1-\mathcal B_{T^*}).
$$

By (S10) this is nonnegative and is strictly positive if a carry occurred, for all large $n$. Applying this to $T=A$ contradicts optimality whenever a carry occurs. We have proved $q^i a_i\le q-1$ for every $i$.

## 7. The last possible positive left count

Put $t=\lceil2\log_q n\rceil$. It suffices to study a sequence with $H>t$. Take $M=H$ and consider the two changes

$$
T_+=A+q^{-t}z^t,\qquad T_-=A-q^{-H}z^H .
$$

Both satisfy (S8), since the perturbations have norm at most $1/n^2$. The second polynomial is feasible by the digit bound. Carrying the first yields a feasible polynomial with at least as large a value of $f$, by Section 6, including the case of an already full digit at $t$. Optimality gives $f(T_\pm)\le f(A)$.

Let $Q_h=[z^h]\,(1-z)/(1-A)^2$. For $T=A+\Delta z^i$ equal to either of these polynomials,

$$
f(T)-f(A)
=-\Delta Q_{n-i}-
\Delta^2[z^{n-2i}]\frac{1-z}{(1-A)^2(1-T)}.
$$

The coefficient in the remainder is $O_q(n)$. Indeed, $(1-z)/(1-A)=1-\mathcal B_A$ has bounded sum of absolute coefficients through degree $n$ by (S9), and each of $(1-A)^{-1}$ and $(1-T)^{-1}$ has bounded coefficients through that degree by Section 5. Their convolution has coefficients $O_q(n)$ there. The two optimization inequalities therefore give

$$
Q_{n-t}\ge-O_q(nq^{-t}),\qquad Q_{n-H}\le O_q(nq^{-H}).
$$

On the other hand, (S10) with $T=U=A$ gives

$$
Q_h-Q_{h-1}=[z^h]\,(1-\mathcal B_A)^2
\le -\frac{a^2}{2en}
\qquad(n-H<h\le n-t)
$$

for large $n$. Summing,

$$
\frac{a^2}{2en}(H-t)
\le Q_{n-H}-Q_{n-t}
\le O_q(nq^{-H}+nq^{-t})=O_q(1/n).
$$

Hence $H\le t+O_q(1)$, as claimed. Each argument along sequences of maximizing splits gives a uniform eventual conclusion by contradiction. This completes the proof.

## 8. Localization to a bounded number of integers per last level

There is a further restriction on the digits. Define $\Delta=1-A(1)$, $w=n\Delta/\mu$ and $k_0=\log_q n$. Then

$$
\left|q^H\Delta-\frac{\mu q^H}{n^2}(n+H-k_0)\right|=O_q(1).
\tag{S11}
$$

Indeed, the two perturbations in Section 7 remain valid for $H\le t$ as well. In this case use $M=\max(H,t)$ and note that $T_-$ is feasible regardless of the size of the decrement. The argument for $T_+$ uses only the bound $q^{-t}\le n^{-2}$. The coefficient remainder for $T_-$ still has size $O_q(n)$ before multiplication by $q^{-2H}$. To see this even when $nq^{-H}$ does not tend to zero, observe that $T_-$ has nonnegative coefficients dominated by those of $A$, so $(1-T_-)^{-1}$ is coefficientwise bounded by $(1-A)^{-1}$. We thus have $Q_{n-t}\ge-C_q/n$ and $Q_{n-H}\le C_qnq^{-H}$ for some constant $C_q$. From (S10),

$$
|Q_{n-H}-Q_{n-t}|\le O_q(|H-t|/n).
$$

If $H\le t$, then $t-H=O_q(q^{t-H})=O_q(n^2 q^{-H})$. For $H>t$ we already have $H-t=O_q(1)$. Consequently

$$
|Q_{n-H}|=O_q(1/n+nq^{-H}).
\tag{S12}
$$

To evaluate this coefficient we use a double pole. By the digit bound and (S7), $E=G_0-A$ has nonnegative coefficients and $E(1)=\Delta\sim \mu/n$. Its first possible nonzero digit is at $s=k_0+O_q(1)$. Therefore

$$
E'(1)=k_0\Delta+O_q(1/n),\qquad
A'(1)=\mu-k_0\Delta+O_q(1/n).
$$

For the error estimate, sum $(q-1)|i-k_0|q^{-i}$ over $i\ge s$. On the circle $|z|=r=4/3$, we have $|E(z)|\le\sum_{i\ge s}(q-1)(r/q)^i=o(1)$, whereas $|1-G_0(z)|=|1-z|/|1-bz|\ge1/5$. Rouché's theorem gives precisely one zero $\rho$ of $1-A$ inside this circle, counted with multiplicity. It is simple and real with $1<\rho<r$, since $A(1)<1$ and $A(r)>1$. By convexity $\rho-1\le\Delta/A'(1)=O_q(1/n)$. The second derivative of $A$ on $[1,r]$ is bounded by $G_0''(r)$. Taylor expansion now gives

$$
n(\rho-1)=\frac{n\Delta}{A'(1)}+O_q(1/n)
=w+\frac{w^2 k_0}{n}+O_q(1/n),
\tag{S13}
$$

using $w\to1$ and $k_0^2/n^2=O_q(1/n)$.

Put $v=1-z/\rho$. The principal part of $(1-z)/(1-A)^2$ is

$$
\frac1{\rho^2 A'(\rho)^2}
\left(\frac{1-\rho}{v^2}+
\frac{\rho+(1-\rho)\rho A''(\rho)/A'(\rho)}{v}\right),
$$

as follows by expanding $1-A(z)=\rho A'(\rho)v-\rho^2 A''(\rho)v^2/2+O(v^3)$. After subtraction the remainder is analytic on the closed disk and uniformly bounded on the circle because $\rho\to1$, $A'(\rho)\to\mu$ and $|1-A(z)|$ stays bounded below there. Cauchy's estimate therefore gives, for $h=n-H$,

$$
Q_h=\frac{\rho^{-h}}{\rho^2 A'(\rho)^2}
\left(1-h(\rho-1)+(1-\rho)\rho\frac{A''(\rho)}{A'(\rho)}\right)
+O_q(r^{-h}).
$$

The prefactor tends to $1/(e\mu^2)$ by (S13). Combining (S12) and (S13) yields

$$
1-w+\frac{wH-w^2 k_0}{n}
=O_q(1/n+nq^{-H}).
$$

Write $wH-w^2k_0=H-k_0+(w-1)(H-(w+1)k_0)$. The coefficient of $w-1$ in the resulting equation equals $-1+O_q(k_0/n)$, so

$$
w=1+\frac{H-k_0}{n}+O_q(1/n+nq^{-H}).
$$

Multiplication by $\mu q^H/n$ proves (S11), since $q^H=O_q(n^2)$. The number $q^H\Delta$ is an integer and $q^H(1-\Delta)$ determines all the left digits by its length-$H$ base-$q$ representation. The right counts then follow uniquely from the split recurrence. Hence the possible oriented maximizing count vectors, with the binary tie fixed, lie in a family of size $O_q(\log n)$, with only $O_q(1)$ integer choices for each possible $H$. The asymptotic constants do not give a finite search cutoff for specific short lengths.
