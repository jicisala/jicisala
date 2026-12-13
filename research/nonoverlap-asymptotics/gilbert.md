# Exact optimality of the Gilbert–Levenshtein construction on infinitely many intervals

Blackburn [observed on page 3](https://arxiv.org/pdf/2611.21913v2#page=3) that the classical binary construction might be maximum for infinitely many lengths. Here we prove this for each fixed alphabet size, using the notation and conclusions of [the structural argument](structure.md) and [the upper-bound proof](upper.md).

## The result

Fix $q\ge2$ and choose a distinguished symbol $0$. Let $b=1/q$, $a=1-b$, $\mu=1/a$. For a positive integer $k$ put $N=\mu q^k$. Consider the code

$$
\mathcal C_{n,k}=\{0^k 1 w 1:\ |w|=n-k-2,\ w\text{ has no run of }k\text{ zeros}\},
$$

where each displayed $1$ denotes an independently chosen nonzero symbol. A nonempty proper suffix of length at most $k$ ends in a nonzero symbol, whereas the corresponding prefix is all zero. A longer overlapping suffix would require a second occurrence of $0^k$. Hence this code is non-overlapping.

**Theorem.** Put $\theta_q=k-(q+2)/(2(q-1))$. For each fixed real $0<c<\sqrt{2\mu}$, for all sufficiently large integers $k$, the code $\mathcal C_{n,k}$ is maximum at **every integer length** satisfying

$$
N-c\sqrt N\le n\le N+\theta_q .
$$

Conversely, for any fixed $\sqrt{2\mu}<c_1<c_2$, for all sufficiently large $k$ the code is strictly smaller than a feasible competitor whenever $c_1\sqrt N\le N-n\le c_2\sqrt N$ or $N+\theta_q<n\le N+c_2\sqrt N$. Thus the left boundary constant on the square-root scale is sharp, and the exact last optimal integer length within this window is $\lfloor N+\theta_q\rfloor$. No claim is made at the left boundary constant itself.

In particular one can take $n=\lfloor\mu q^k\rfloor$ for every sufficiently large $k$. In the binary case $N=2^{k+1}$, the critical constant is $2$, and the right endpoint is $N+k-2$. The theorem concerns maximum cardinality and does not assert that the actual set of codewords is unique.

## 1. The polynomial of the construction

Write

$$
A_0(z)=\sum_{i=1}^k ab^{i-1}z^i,\qquad
\mathcal B_T(z)=1-\frac{1-z}{1-T(z)},\qquad f(T)=[z^n]\mathcal B_T(z).
$$

Here the subscript in $A_0$ denotes our reference polynomial, distinct from the empty truncation in the upper-bound argument. It has all $k$ base-$q$ digits equal to $q-1$. The identity

$$
(1-bz)(1-A_0(z))=1-z+\frac{z^{k+1}}{N}
$$

gives

$$
\mathcal B_{A_0}(z)=bz+ab^kz^{k+1}
+a^2 b^k z^{k+2}\frac{1-(bz)^k}{1-z+ab^k z^{k+1}}.
$$

The fraction in the last term is the generating function of the counts of run-avoiding words divided by $q$ to the power of their length. Indeed, such a word is a sequence of blocks, each consisting of fewer than $k$ zeros followed by a nonzero symbol, then a final string of fewer than $k$ zeros. Summing gives

$$
\frac{\sum_{i=0}^{k-1}(bz)^i}{1-az\sum_{i=0}^{k-1}(bz)^i}.
$$

Thus $f(A_0)=|\mathcal C_{n,k}|/q^n$ for $n\ge k+2$.

## 2. Estimates for the reference split and a maximizing competitor

Argue along an arbitrary sequence $k\to\infty$ and lengths in the stated ranges. Put $D=N-n$. For the optimality proof choose a maximizing polynomial $A$ oriented as in the structural theorem, with the binary last-level tie assigned to the right. The theorem and (S7) give

$$
\deg A=O_q(\log n),\qquad 0\le q^i[z^i]A\le q-1,\qquad
1-A(1)=\mu/n+o(1/n).
$$

Also $1-A_0(1)=q^{-k}=\mu/N=\mu/n+o(1/n)$. Both polynomials satisfy (S8). This follows from the digit bound since $az/(1-bz)$ dominates them coefficientwise, with difference of total mass $O_q(1/n)$. Let $M=\max(k,\deg A)$. The estimates below apply equally to any other polynomial $A$ with these degree, digit and total mass conditions and first digit $q-1$.

Use the three series

$$
Q_0=\frac{1-z}{(1-A_0)^2},\qquad
Q=\frac{1-z}{(1-A_0)(1-A)},\qquad
R=\frac{1-z}{(1-A_0)^2(1-A)} .
$$

In particular

$$
f(A)-f(A_0)=[z^n]\,(A_0-A)Q,\qquad Q=Q_0+(A-A_0)R .
\tag{G1}
$$

We write $[z^h]Q_0=Q_{0,h}$, and similarly use $Q_h$ and $R_h$. By (S10), uniformly for $n-2M\le h\le n$,

$$
[z^h]\,(1-z)Q=-\frac{a^2/e+o(1)}n,\qquad
[z^h]\,(1-z)Q_0=-\frac{a^2/e+o(1)}n .
\tag{G2}
$$

We may use the degree bound $2M$ in (S10). We also have

$$
R_h=\left(\frac{a^3}{2e}+o(1)\right)n\quad(n-2M\le h\le n),
\qquad [z^h]\,(1-z)R=O_q(1)\quad(0\le h\le n).
\tag{G3}
$$

To see this, put $W=1/((1-A_0)(1-A))$. For either polynomial $T$, Section 5 of the structural proof gives $(1-T)^{-1}=(1-bz)K_T$, with $[z^j]K_T=e^{-j/n}+o(1)$ uniformly for $0\le j\le n$. Hence $[z^j]\,(1-T)^{-1}=ae^{-j/n}+o(1)$ for $1\le j\le n$, with constant coefficient one. Convolving gives $W_j=a^2 j e^{-j/n}+o(n)$ uniformly for $0\le j\le n$. Since $R=(1-\mathcal B_{A_0})W$, the terms $W_h-bW_{h-1}$ give $(a^3/e+o(1))n$ when $h=n-O(M)$. By (S9), the remaining subtracted terms are

$$
\sum_{j=2}^h ([z^j]\mathcal B_{A_0}) W_{h-j}
=\frac{a^3e^{-h/n}}n\sum_{j=2}^h(h-j)+o(n)
=\left(\frac{a^3}{2e}+o(1)\right)n.
$$

Here the $O(M)$ indices excluded from the uniform asymptotic in (S9) cost at most $O_q(M)=o(n)$ in the sum. This proves the first part of (G3). For the second, use $(1-z)R=(1-\mathcal B_{A_0})^2/(1-A)$. By (S9) the sum of the absolute coefficients of $1-\mathcal B_{A_0}$ through degree $n$ is bounded, as are the individual coefficients of $(1-A)^{-1}$ in that range.

## 3. The sign at the edge of the reference split

By the double-pole calculation in Section 8 of the structural proof, with $A_0$ in place of $A$, there is a unique zero $\rho$ of $1-A_0$ in $|z|<4/3$, and

$$
Q_{0,h}=\frac{\rho^{-h}}{\rho^2 A_0'(\rho)^2}
\left(1-h(\rho-1)+(1-\rho)\rho\frac{A_0''(\rho)}{A_0'(\rho)}\right)
+O_q((4/3)^{-h}).
$$

For completeness, on the circle the geometric tail $az/(1-bz)-A_0$ tends uniformly to zero. Rouché's theorem therefore gives exactly one zero, which is simple and real with $\rho>1$. The displayed expression follows from the two principal-part terms at $\rho$ and Cauchy's estimate on that circle.

Since $A_0'(1)\to\mu$, convexity gives $\rho-1=O_q(1/N)$. The polynomial identity in Section 1 gives $\rho-1=\rho^{k+1}/N$. Expanding twice gives

$$
\rho-1=N^{-1}+(k+1)N^{-2}+O_q(k^2/N^3).
$$

The derivatives of $A_0$ through order two converge uniformly near $1$ to those of $az/(1-bz)$, so $A_0''(\rho)/A_0'(\rho)\to2b/a$. Setting $h=n-i=N-D-i$ for $k\le i\le 2M$ yields

$$
Q_{0,n-i}=\frac{a^2/e+o(1)}{N}
\left(D+i-k-1-2b/a+o(1)\right).
\tag{G4}
$$

The error inside the parentheses is uniform since $(|D|+k)k/N=o(1)$. In the range $3\le D\le c\sqrt N$, since $2b/a\le2$, we get $Q_{0,n-k-1}>0$. Formula (G2) makes $Q_{0,h}$ strictly decreasing with $h$ in this range. Consequently, throughout that range,

$$
Q_{0,n-i}>0\quad(k+1\le i\le M),\qquad
\max(0,Q_{0,n-k})\le (a^2/e+o(1))c/\sqrt n .
\tag{G5}
$$

## 4. Comparing the two splits for $3\le D\le c\sqrt N$

If $A(1)=A_0(1)$, uniqueness of the finite base-$q$ expansion gives $A=A_0$, as desired.

Suppose $A(1)>A_0(1)$. The first $k$ digits of $A$ must all equal $q-1$, since the sum available after level $k$ is strictly less than $q^{-k}$ for a finite expansion. Hence $V=A-A_0$ is nonnegative, nonzero and supported on $k+1,\dots,M$. By (G1), $Q=Q_0+V R$. For each $i$ in this support, (G3) and (G5) give $Q_{n-i}>0$. Therefore $f(A)-f(A_0)=-[z^n]VQ<0$, a contradiction.

Finally suppose $\Delta_0=A_0(1)-A(1)>0$. Then $\Delta_0=o(1/n)$. We can write

$$
A_0-A=\Delta_0 z^k+(1-z)U
$$

with $U$ a polynomial of degree at most $M-1$ with nonnegative coefficients. Indeed, the coefficients of $U$ are the partial sums of $A_0-A-\Delta_0 z^k$. Before level $k$ the terms are nonnegative, while from level $k$ onward the partial sums equal the remaining mass of $A$ after that level.

Write $d=q^{-k}=\mu/N$ and $u_i=[z^i]A$, extending by zero. The total digit deficit through level $k$ is a positive integer multiple of $d$, and equals $\Delta_0+\sum_{i>k}u_i\le\Delta_0+d<2d$. It must therefore equal $d$. A missing digit unit before level $k$ would cost at least $qd$, so exactly one unit at level $k$ is missing. In particular $U$ has no terms of degree below $k$. The tail has mass $d-\Delta_0$, and $0\le u_{k+j}/d\le ab^{j-1}$ for $j\ge1$. The sum of the normalized deficits from the geometric tail is $\Delta_0/d=o(1)$, so $u_{k+j}/d\to ab^{j-1}$ for every fixed $j$. Dominated convergence with summable majorant $jab^{j-1}$ gives

$$
U(1)=\sum_{j\ge1}j u_{k+j}
=(\mu+o(1))d=\frac{\mu^2+o(1)}n.
\tag{G6}
$$

From (G1) we have

$$
\begin{aligned}
f(A)-f(A_0)
&=\Delta_0 Q_{0,n-k}-\Delta_0^2 R_{n-2k}
-\Delta_0[z^{n-k}]\,(1-z)UR
+[z^n]U(1-z)Q.
\end{aligned}
$$

By (G2) and (G3) the last two terms together equal

$$
-\left(\frac{a^2}{e}+o(1)\right)\frac{U(1)}n,
$$

since the mixed term has absolute value $O_q(\Delta_0 U(1))=o(U(1)/n)$. By (G6) this gives

$$
f(A)-f(A_0)
=\Delta_0 Q_{0,n-k}-\Delta_0^2 R_{n-2k}
-\frac{1/e+o(1)}{n^2}.
\tag{G7}
$$

The first two terms are bounded above by maximizing a quadratic over $\Delta_0\ge0$. Equations (G3) and (G5) give

$$
\frac{\max(0,Q_{0,n-k})^2}{4R_{n-2k}}
\le\left(\frac{ac^2}{2e}+o(1)\right)n^{-2}.
$$

As $c<\sqrt{2\mu}$, the combined upper bound is strictly negative for large $k$. This is again impossible for a maximizing split. The only remaining case is $A=A_0$, proving optimality.

## 5. The converse on the square-root scale

Let $c_1\sqrt N\le D\le c_2\sqrt N$ with $\sqrt{2\mu}<c_1<c_2$ fixed. Instead of a maximizing polynomial, take $A$ with digits $q^i[z^i]A$ given by the $2k$-digit base-$q$ representation of the integer

$$
\left\lfloor q^{2k}\left(1-q^{-k}-\frac{\mu D}{N^2}\right)\right\rfloor.
$$

The first digit is $q-1$ for large $k$. These digits are feasible by the argument of Section 6 of the structural proof. We have

$$
\Delta_0=A_0(1)-A(1)=\frac{\mu D}{N^2}+O_q(N^{-2})>0,
$$

since $q^{-2k}=\mu^2/N^2$. In particular $\Delta_0=o(1/n)$ and the polynomial obeys the conditions in Section 2. The derivation of (G7) used no optimality assumption. Substituting this value of $\Delta_0$, using (G3), (G4) and $n/N\to1$, gives

$$
f(A)-f(A_0)
=\frac1{eN^2}\left(\frac{aD^2}{2N}-1+o(1)\right).
$$

The parenthesis stays positive since $a c_1^2/2>1$. This proves the converse on the left.

## 6. The right boundary and the cost of the smallest digit

Consider the remaining optimality range $-\theta_q\le D<3$, so $D=O_q(k)$. Choose a maximizing $A$ as before. If $A(1)<A_0(1)$ then (G7) still applies. By (G4), $\max(0,Q_{0,n-k})=O_q(1/N)$ in this range, so the quadratic gain is $O_q(N^{-3})$, smaller than the loss in (G7). Equality $A(1)=A_0(1)$ again forces $A=A_0$.

Suppose $A(1)>A_0(1)$ and set $V=A-A_0=\sum_{i>k}v_i z^i$ as in Section 4. The discrete nature of the counts is important. Every nonzero $v_i$ satisfies $v_i\ge q^{-i}$. From (G1) we have

$$
f(A)-f(A_0)
=-\sum_{i>k}v_i Q_{0,n-i}-\sum_{i,j>k}v_iv_j R_{n-i-j}.
\tag{G8}
$$

All the coefficients $R_{n-i-j}$ appearing with nonzero digits are positive for large $k$ by (G3). We show

$$
Q_{0,n-i}+q^{-i}R_{n-2i}>0
\qquad(k<i\le M).
\tag{G9}
$$

This makes the right side of (G8) strictly negative, by keeping just the diagonal of the double sum.

Put $i=2k+r$. Dividing the left side of (G9) by the positive prefactor $(a^2/e+o(1))/N$ in (G4), we obtain

$$
D+k-1-2b/a+r+\frac{\mu}{2}(1+o(1))q^{-r}+o(1).
\tag{G10}
$$

Indeed $q^{-2k}=\mu^2/N^2$ and $n/N\to1$. The errors are uniform for the indicated indices. The function $g(r)=r+(\mu/2)q^{-r}$ on integers is minimized at $0$, with a second minimizer $-1$ only for $q=2$. This follows from $g(r+1)-g(r)=1-q^{-r}/2$. We have

$$
D+k-1-2b/a+g(0)=D+\theta_q .
$$

When $\lvert r\rvert\to\infty$, (G10) tends to positive infinity because $D+\theta_q\ge0$, with the exponential dominating the linear term for negative $r$. For bounded $r$ the only potential problem is exact equality $D+\theta_q=0$ at a minimizer of $g$. Indeed, $q^{k+1}\equiv1\pmod{q-1}$ gives

$$
N+\theta_q\equiv-\frac{q}{2(q-1)}\pmod1 .
$$

Thus nonzero distances to integer lengths on either side are bounded below by a positive constant depending only on $q$, and exact equality is possible only in the binary case. Section 7 proves (G9) in that case as well.

For the right-hand converse, suppose $N+\theta_q<n\le N+c_2\sqrt N$. Take $A=A_0+q^{-2k}z^{2k}$. This adds just one left word at level $2k$ and is feasible by the digit argument. It satisfies the estimates of Section 2. Now (G8) has only one term from each sum, and (G10) at $r=0$ becomes $D+\theta_q+o(1)$, which is strictly negative for large $k$ by the same integer spacing. Consequently $f(A)>f(A_0)$.

## 7. The binary tie

Take $q=2$, $n=N+k-2$ and a putative maximizing competitor with $V$ nonzero as in Section 6. We need (G9) only for $i=2k+r$, $r=-1,0$. By (G4), $|Q_{0,n-j}|=O(k/N)$ for all $k<j\le M$. Equations (G3) and (G8) give, for constants $C,c_0>0$,

$$
0\le f(A)-f(A_0)\le C(k/N)V(1)-c_0 N V(1)^2 .
$$

Thus $V(1)=O(k/N^2)$. We first show that

$$
R_{n-2i}=\frac{a^3}{2e}N+O(k).
\tag{G11}
$$

For $T=A_0$ or $A$ the quantity $\Phi_T(1)=a(1-T(1))$ from Section 5 of the structural proof is now $1/N+O(k/N^2)$. Also $\|\Phi_T\|_1=O(1/N)$ and $\deg T=O(k)$. The same recurrence there gives, uniformly for $0\le j\le n$,

$$
[z^j]K_T=e^{-j/N}+O(k/N).
$$

Indeed the error in each step after the initial $M$ steps is $O(k/N^2)$ with multiplier $1-1/N$, and the error through the first $M$ steps is $O(k/N)$. The recurrence for the differences then gives $[z^j]\mathcal B_T=ae^{-j/N}/N+O(k/N^2)$ for $M+2\le j\le n$. Thus in the proof of (G3) we have $W_j=a^2 j e^{-j/N}+O(k)$ throughout. Substituting at $h=n-2i=N+O(k)$ yields $W_h-bW_{h-1}=a^3 N/e+O(k)$, and the subtracted sum is

$$
\frac{a^3 e^{-h/N}}N\sum_{j=2}^h(h-j)+O(k)=\frac{a^3}{2e}N+O(k),
$$

which proves (G11).

To refine (G4), write $u=\rho-1$. Iterating $u=(1+u)^{k+1}/N$ one further time gives

$$
u=\frac1N+\frac{k+1}{N^2}
+\frac{(k+1)^2+k(k+1)/2}{N^3}+O(k^3/N^4).
$$

Since $A_0(z)=(az/(1-bz))(1-q^{-k}z^k)$, direct differentiation with $q^{-k}=\mu/N$ gives

$$
A_0'(\rho)=\mu+O(k/N),\qquad
\rho\frac{A_0''(\rho)}{A_0'(\rho)}
=2-\frac{k^2}{N}+O(k/N).
$$

Here the order-$k^2/N$ term comes from differentiating $z^k$ twice. With $h=n-i=N-k-2-r$, we obtain

$$
1-hu=\frac{1+r}{N}-\frac{k^2}{2N^2}+O(k/N^2),\qquad
-u\rho\frac{A_0''(\rho)}{A_0'(\rho)}
=-\frac2N+\frac{k^2}{N^2}+O(k/N^2).
$$

The prefactor in the pole formula of Section 3 is $a^2/e+O(k/N)$. Combining the last displays yields

$$
Q_{0,n-i}=\frac{a^2}{e}\left(\frac{r-1}{N}+\frac{k^2}{2N^2}+O(k/N^2)\right).
$$

Adding $q^{-i}R_{n-2i}$ from (G11) changes the numerator of the $1/N$ term inside the parentheses to $r-1+2^{-r}$, zero for both indices. The remaining $k^2/(2N^2)$ term dominates the $O(k/N^2)$ error and is positive. This proves (G9), including the tie, and completes the theorem.
