# A finite dimension bound for divisors of the Boolean weight table

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this unreviewed proof. The numerical table can be reproduced with [limits.py](limits.py).

Let $X$ be finite. Identify $S\subseteq X$ with its membership vector.
Degree always means the degree of the unique multilinear polynomial
representing a function on the Boolean cube. Suppose that $a\ge1$ is
an integer and that

$$
\deg F\le a,\qquad F(S)\text{ is a positive integer divisor of }2^{|S|}
\quad(S\subseteq X).
$$

Write $2^h=\max_S F(S)$ and let $N$ count the coordinates on which
$F$ depends. Define $L=2a^2$ and

$$
\begin{aligned}
C_a&=\sum_{j=0}^{a}\binom Lj 3^j,\\
D_a&=\sum_{j=0}^{a}\binom Lj\binom{L-j-1}{a-j}2^j,\\
U_a&=1+\sum_{\substack{0\le j\le a\\a-j\ \mathrm{even}}}
       \binom Lj\binom{L-j-1}{a-j}(2^j-1).
\end{aligned}
$$

**Theorem.** The following bounds hold independently of $|X|$.

$$
h\le \left\lfloor\log_2 U_a\right\rfloor
 \le\left\lfloor\log_2\min(C_a,D_a)\right\rfloor,\qquad
N\le 2^a a\,\frac{h^2}{h+1}\le 2^a a h .
$$

In particular $h\le a\log_2(6ea)$ and $N=O(2^a a^2\log(a+1))$.
Section 5 gives an optional refinement of the bound on $h$ for large $a$.

For example, inserting $L=2a^2$ into the displayed sums and rounding
both bounds down gives these values.

| $a$ | $U_a$ | upper bound for $h$ | upper bound for $N$ |
|---:|---:|---:|---:|
| 1 | 3 | 1 | 1 |
| 2 | 85 | 6 | 41 |
| 3 | 7,873 | 12 | 265 |
| 4 | 1,143,529 | 20 | 1,219 |
| 5 | 217,412,561 | 27 | 4,165 |

## 1. A small set attaining the maximum

Choose an inclusion-minimal $W\subseteq X$ attaining $M=2^h$. Write
$m=|W|$. If $m=0$ then $M=1$, $F$ is constant, and all claims follow.
For each $i\in W$ we have $F(W\setminus\{i\})\le M/2$ because all
values are powers of two.

Let $P(t)$ be the expectation of $F$ on a random subset of $W$ formed
by including each element independently with probability $t$.
Substituting $t$ for each variable in the multilinear polynomial
restricted to $W$ shows $\deg P\le a$. Also $0\le P(t)\le M$ for
$0\le t\le1$. In the derivative at $1$ only subsets missing at most
one element contribute. Thus

$$
P'(1)=\sum_{i\in W}\bigl(M-F(W\setminus\{i\})\bigr)\ge mM/2.
$$

For completeness, let $q(x)=2P((1+x)/2)/M-1$. Then $|q|\le1$ on
$[-1,1]$. Interpolate $q$ at the $a+1$ nodes $x_j=\cos(j\pi/a)$ with
Lagrange basis $\ell_j$. For $j\ge1$ the numerator of $\ell_j$
has a simple zero at $1=x_0$ and its derivative there is positive.
The denominator has sign $(-1)^j$. Also
$\ell_0'(1)=\sum_{j=1}^a(1-x_j)^{-1}>0$. Consequently

$$
|q'(1)|\le\sum_j|\ell_j'(1)|
=\sum_j(-1)^j\ell_j'(1)=T_a'(1)=a^2.
$$

Here $T_a(\cos\theta)=\cos(a\theta)$ is a polynomial of degree $a$
by the cosine recurrence. It takes value $(-1)^j$ at $x_j$ and its
derivative at $1$ is the limit of $a\sin(a\theta)/\sin\theta$ at zero.
Since $q'(1)=P'(1)/M$, this proves $m\le L$.

## 2. Interpolation from the low layers

For $J\subseteq W$ the coefficient of the monomial indexed by $J$ is

$$
c_J=\sum_{T\subseteq J}(-1)^{|J|-|T|}F(T),\qquad
|c_J|\le\sum_{T\subseteq J}2^{|T|}=3^{|J|}.
$$

The formula follows by summing the coefficients back over subsets.
Only $|J|\le a$ can contribute, so

$$
M\le \sum_{j=0}^a\binom mj 3^j\le C_a.
$$

For the sharper bound assume first $m>a$. Apply the same inversion
to $F-1$ and exchange the order of summation. Each $T$ of size
$j\le a$ receives weight

$$
\sum_{r=0}^{a-j}(-1)^r\binom{m-j}{r}
=(-1)^{a-j}\binom{m-j-1}{a-j}
$$

by Pascal's identity. Hence

$$
M=1+\sum_{j=0}^{a}(-1)^{a-j}\binom{m-j-1}{a-j}
                 \sum_{\substack{T\subseteq W\\|T|=j}}(F(T)-1).
$$

The inner terms lie between $0$ and $2^j-1$. Drop the negative
contributions and increase $m$ to $L$ to obtain $M\le U_a$.
If $m\le a$, use $M\le2^m\le2^a\le U_a$, where the final inequality
follows from the $j=a$ term.

To compare the bounds, $U_a\le D_a$ follows by retaining all indices
and replacing $2^j-1$ with $2^j$ in the sum. The $j=0$ term in $D_a$
alone covers the initial $1$. For $D_a\le C_a$, use

$$
\begin{aligned}
D_a&\le\sum_{j=0}^{a}\binom Lj 2^j\sum_{r=0}^{a-j}\binom{L-j}{r}\\
&=\sum_{k=0}^{a}\binom Lk\sum_{j=0}^k\binom kj2^j=C_a.
\end{aligned}
$$

Taking integer parts of logarithms proves the exponent bounds.
For $1\le d\le m$ the binomial theorem with $z=d/(3m)\le1$ gives

$$
\sum_{j=0}^d\binom mj3^j\le z^{-d}(1+3z)^m
\le(3em/d)^d.
$$

Taking $(m,d)=(L,a)$ yields $h\le a\log_2(6ea)$.

## 3. Counting active coordinates

Let $x$ be uniform on the cube and let $x^{(i)}$ denote the point
obtained by flipping coordinate $i$. Put
$I_i=\Pr[F(x)\ne F(x^{(i)})]$.

For each active $i$, the difference of the two restrictions at $i$
is a nonzero polynomial of degree at most $a-1$. Any nonzero
multilinear polynomial of degree $d$ is nonzero on at least a
$2^{-d}$ fraction of the cube. Indeed, choose a monomial of degree
$d$. After any assignment to the other variables this coefficient
survives, so at least one assignment to the $d$ variables gives
a nonzero value. Thus $N2^{1-a}\le\sum_i I_i$.

For $0\le j\le h$ let $H_j(x)$ indicate $F(x)=2^j$ and set
$p_j=\mathbb E H_j$. Lagrange interpolation at the $h+1$ powers of
two from $1$ through $2^h$ gives the exact formula

$$
H_j=\prod_{\substack{0\le k\le h\\k\ne j}}
\frac{F-2^k}{2^j-2^k}.
$$

Hence $\deg H_j\le ah$ after multilinearization. Expand $H_j$ in
the characters $\chi_S(x)=\prod_{i\in S}(1-2x_i)$. These form an
orthonormal basis by independence, and the change from monomials
preserves the degree filtration since $x_i=(1-\chi_{\{i\}})/2$.
Flipping $i$ changes the sign exactly on characters containing $i$.
Writing $\widehat H_j(S)=\mathbb E[H_j\chi_S]$ gives

$$
\begin{aligned}
2\sum_i I_i
&=\sum_{i,j}\mathbb E\left[(H_j(x)-H_j(x^{(i)}))^2\right]\\
&=4\sum_{j,S}|S|\,\widehat H_j(S)^2\\
&\le4ah\sum_j(p_j-p_j^2)
\le4ah\left(1-\frac1{h+1}\right).
\end{aligned}
$$

The first equality counts the two level indicators that change
whenever the value changes. The last inequality uses $\sum_jp_j=1$
and Cauchy–Schwarz. Combining both estimates proves the assertion
about $N$.

## 4. Application to complementary degree caps

Suppose also that $G(S)=2^{|S|}/F(S)$ has degree at most $|X|-a$.
Deleting an inactive coordinate of $F$ removes a factor $1+x_i$
from $G$, lowering its degree by exactly one. Repeating this gives
the same problem on $N$ variables with caps $a$ and $N-a$.
In particular $N\ge a$. A factorization by a partition of these
variables extends by placing the removed coordinates on the $G$ side.
Thus each fixed $a$ admits a finite search for counterexamples.
The bound alone leaves the classification for arbitrary $a$ open.

## 5. A refinement for large degree

The same argument gives

$$
h\le a\log_2(a/\ln a)+O(a)\qquad(a\to\infty).
$$

It suffices to consider $a\ge2$, $m>a$ and $M>2$. Let $d$ be the
least index for which $\sum_{j=0}^{d}\binom mj3^j\ge M/2$.
Section 2 ensures $1\le d\le a$. Write $P(t)=B(t)+t^d R(t)$,
where $B$ consists of the terms of degree less than $d$.
The coefficient estimate in Section 2 bounds the sum of the
absolute coefficients of $B$ by $M/2$. Therefore

$$
|B'(1)|\le aM/2,\qquad |t^dR(t)|\le3M/2\quad(0\le t\le1).
$$

Set $r=a-d$. If $r=0$ then $R$ is constant. Otherwise interpolate
$R$ at $t_j=1-j^2/(4ar)$ for $0\le j\le r$. Since $t_j\ge3/4$,
the inequality $-\ln(1-u)\le u/(1-u)$ gives

$$
|R(t_j)|\le(3M/2)\exp(j^2/(3r)).
$$

Let $b_j$ be the Lagrange basis for these nodes. For $j\ge1$,
differentiation at $1=t_0$ gives

$$
\begin{aligned}
|b_j'(1)|
&=\frac{4ar}{j^2}
  \prod_{\substack{1\le k\le r\\k\ne j}}\frac{k^2}{|k^2-j^2|}\\
&=\frac{8ar}{j^2}\frac{(r!)^2}{(r+j)!(r-j)!}
\le\frac{8ar}{j^2}\exp(-j^2/(2r)).
\end{aligned}
$$

Indeed the factorial ratio is
$\prod_{k=1}^j(1-(2k-1)/(r+k))$ and $r+k\le2r$.
Since $\sum_j b_j'=0$, interpolate $R-R(1)$ to obtain

$$
|R'(1)|\le\sum_{j=1}^r|b_j'(1)|\,|R(t_j)-R(1)|
\le24arM\sum_{j=1}^r j^{-2}\le48arM.
$$

The last inequality follows by bounding the tail from $j=2$ by
the integral of $x^{-2}$ from $1$ to infinity. This derivative bound
also holds for $r=0$. Hence

$$
mM/2\le P'(1)\le (2a+48ar)M,\qquad m\le96a(r+1).
$$

Using the choice of $d$ and Section 2 yields

$$
M\le2(3em/d)^d\le2\bigl(288e\,a(r+1)/d\bigr)^d .
$$

For the asymptotic estimate put $u=(r+1)/a$ and $v=d/a$.
Both are in $(0,1]$. Since $v=1-u+1/a$,

$$
\begin{aligned}
v\ln((r+1)/v)
&=\ln a+\ln u-u\ln a-u\ln u
   +\frac{\ln(r+1)}a-v\ln v\\
&\le\ln a-\ln\ln a+O(1).
\end{aligned}
$$

Here $\ln u-u\ln a\le-\ln\ln a-1$ follows from $\ln z\le z-1$
with $z=u\ln a$, and $-w\ln w\le1/e$ for $0<w\le1$.
Taking logarithms of the bound for $M$ proves the refinement.
