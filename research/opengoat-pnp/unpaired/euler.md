# Exponential bounds from the first exponent difference

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X=A\sqcup B$, $a=|A|\le b=|B|$ and $n=a+b$. Suppose

$$
 F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)},\qquad
 \deg F\le a,\qquad\deg G\le b,
$$

where $0\le h(S)\le |S|$ is integral and degree refers to the multilinear
polynomial in membership indicators. Put $p(S)=|S\cap A|$.

**Theorem.** Suppose $h\ne p$ and an integer $L\ge2$ divides $h(S)-p(S)$
for every $S$. Define

$$
 Z=2^L,\quad \mu=Z-1,\quad w=(h-p)/L,\quad
 H=a\log_2(6ea),\quad r=\lfloor H/L\rfloor+\lfloor a/L\rfloor .
$$

Here $a\ge1$, since $a=0$ would give $F=1$. At least one of the
following inequalities holds.

$$
\begin{aligned}
\mu&\le \min\{2n^2/L,\ 8a^2r^3\},\\
\mu&\le a^3/(4L^2).
\end{aligned}                                                     \tag{1}
$$

In particular,

$$
n\ge \min\left\{\sqrt{\mu L/2},\ (32\mu L^2)^{1/3}\right\},
\qquad a\ge(\mu/216)^{1/5}.                                      \tag{2}
$$

The second bound applies to the smaller cap independently of the
larger cap. If the original caps are in the reverse order, interchange
the factors and the two parts. This negates $w$.

For character parity $(-1)^h=\chi_A=(-1)^p$ one can take $L=2\cdot3^{j-1}$,
where $j$ is the minimum finite $3$-adic valuation of $F-2^p$.
Indeed $4^u-1$ has valuation $1+v_3(u)$ for nonzero integers $u$,
by successive cubing of $4=1+3$, the binomial formula for exponents
prime to three, and inversion for negative exponents. The bounds in
(2) are exponential in $L$ and do not depend on the size of a Walsh
support or any cancellation parameter.

## 1. Two opposite coefficient constraints

Write $x_i$ for the membership variables, $z_i=1+x_i$ and
$y_i=1-x_i/2$. On a bit $y_iz_i=1$. Use subscripts on products to
designate their index sets, so $z_A=2^p$. We work over the dyadic
rationals and reduce modulo powers of the odd integer $\mu$.
No primality of $\mu$ is required. Both the $x$- and $y$-monomials
are bases, since the change in each variable has invertible slope.

Define the two ratios

$$
 R=F/z_A=Z^w,\qquad T=G/z_B=Z^{-w}.
$$

In the $y$-basis a monomial $y_Iy_J$, with $I\subseteq A$ and
$J\subseteq B$, can occur in $R$ only when $|I|\ge |J|$.
Indeed multiplying by $z_A$ gives $z_{A\setminus I}y_J$, whose
leading $x$-monomial has support $(A\setminus I)\cup J$, of size
$a-|I|+|J|$, and unit coefficient $(-1/2)^{|J|}$. These leading
supports are distinct. A term of maximal leading size above $a$
could not cancel. For $T$, multiplication by $z_B$ gives the
opposite condition $|I|\le |J|$.

Call a polynomial balanced when its $y$-monomials satisfy $|I|=|J|$.
For either sign of the integer $w$, pointwise expansion gives

$$
 R\equiv1+\mu w+\mu^2\binom w2,\qquad
 T\equiv1-\mu w+\mu^2\binom{-w}2\pmod{\mu^3}.
$$

These identities follow from $(1+\mu)^w$ by the binomial formula,
or inversion for negative exponents. They also hold coefficientwise
in the $y$-basis by the invertible change of coordinates.

Comparing forbidden coefficients modulo $\mu^2$ first shows that
$w$ is balanced modulo $\mu$. If $w$ is balanced **over the rationals**,
comparison modulo $\mu^3$ gives that $w^2$ is balanced modulo $\mu$.
In detail, for $|I|<|J|$ the coefficient of $\binom w2$ must vanish
modulo $\mu$ by the first expansion. For $|I|>|J|$ the same holds
for $\binom{-w}2$ by the second expansion. The linear terms of
$w(w-1)/2$ and $w(w+1)/2$ vanish at these indices, and two is a unit.

## 2. Detecting balance by an integer operator

On a multilinear polynomial $U$ define

$$
 \mathcal E U=\sum_{i\in A}(x_i-2)\partial_i U
              -\sum_{i\in B}(x_i-2)\partial_i U.
$$

The eigenvalue on $y_Iy_J$ is $|I|-|J|$. Thus over the rationals
$\mathcal E U=0$ is equivalent to balance. Modulo $\mu$ we need only
the implication from balance to vanishing. At every vertex
$\partial_i U$ is the value at bit one minus the value at bit zero,
so the operator takes integer-valued functions to integer-valued
functions. Section 1 gives

$$
 \mathcal E w\equiv0\pmod\mu,\qquad
 \mathcal E w=0\ \Longrightarrow\ \mathcal E(w^2)\equiv0\pmod\mu .
                                                               \tag{3}
$$

Suppose first $\mathcal E w$ is nonzero. At some vertex it has
absolute value at least $\mu$. On an edge from a set of size $k$ to
one of size $k+1$, the change in $h$ lies in $[-k,k+1]$ and the
change in $p$ is zero or one. Thus the absolute change in $w$ is
at most $(k+1)/L\le n/L$. There are $n$ summands with multipliers
of magnitude at most two, proving $\mu\le 2n^2/L$.

For a dimension-free bound we use two polynomial estimates proved
in Section 4. One gives $h\le H$, so $w$ belongs to an integer
interval of length $r$. The other says that a zero-one function
of degree at most $d$ changes along at most $d^2$ incident edges at
any vertex. The ratio $R=Fy_A$ has degree at most $2a$ and at most
$r+1$ values. At a fixed vertex, the indicator that $R$ equals its
value there has degree at most $2ar$ by univariate interpolation in
$R$ followed by multilinearization. It changes at exactly the
neighbors where $w$ changes. Hence at most $4a^2r^2$ summands
contribute at that vertex, with absolute value at most $2r$ each.
This proves the first alternative in (1).

## 3. A sum of squares on one side

Suppose now $\mathcal E w=0$ over the rationals. Choose $I\subseteq A$
of minimum cardinality $i$ such that $w(I\cup J)\ne0$ for some
$J\subseteq B$. For this $I$ choose such a $J$ of minimum size $j$.
Every proper subset of $I\cup J$ has zero $w$. The coefficient of
the monomial on $I\cup J$ in $F-z_A$ is therefore nonzero, so
$i+j\le a$.

We verify that $i>0$. For independent Bernoulli choices in $A,B$
with respective probabilities $s,t$, the average of $w$ is a
polynomial in $(1-s/2)(1-t/2)$ by exact balance in the $y$-basis.
Its values at $(s,0)$ and $(0,s)$ coincide. On the first face
$w\le0$ and on the second $w\ge0$ because $0\le h(S)\le |S|$.
Both averages vanish, and taking $s=1/2$ gives pointwise vanishing
on both faces. In particular $i>0$.

Remove one element from $I$ to get $I'$. On the entire row
$I'\cup T$, $T\subseteq B$, the function $w$ is zero. At the vertex
$I'\cup J$, all derivatives in $\mathcal E w$ vanish except possibly
those adding an element of $A\setminus I'$. The same is true for
$\mathcal E(w^2)$. Put $u_x=w(I'\cup\{x\}\cup J)$ for $x\in A\setminus I'$.
All remaining multipliers are $-2$. By (3),

$$
 \sum_x u_x=0,\qquad \sum_x u_x^2\equiv0\pmod\mu .
$$

At least one $u_x$ is nonzero. Also $-i/L\le u_x\le j/L$.
Summing $(u_x+i/L)(j/L-u_x)\ge0$ and using the zero sum gives

$$
 \mu\le \sum_x u_x^2
 \le (a-i+1)\frac{ij}{L^2}\le\frac{a^3}{4L^2}.
$$

This is the second alternative in (1). In particular the squared
function need only be balanced modulo $\mu$ for this argument.

## 4. The polynomial estimates

For a real polynomial $P$ of degree at most $d$ with values in
$[0,1]$ on $[0,1]$, both endpoint derivatives have magnitude at most
$d^2$. For $d\ge1$, interpolate $2P((1+x)/2)-1$ at
$x_j=\cos(j\pi/d)$ for $0\le j\le d$. At $x=1$ the derivatives of
the Lagrange basis functions have respective signs $(-1)^j$ by their
product formulas. Thus the sum of their absolute values equals
$T_d'(1)=d^2$, since $T_d(\cos\theta)=\cos(d\theta)$ takes those
signs at the nodes. The cosine recurrence gives the polynomial
$T_d$ and the derivative follows by taking the limit at zero in
$d\sin(d\theta)/\sin\theta$. This bounds $P'(1)$, and reflection
bounds $P'(0)$. The constant case is immediate.

Fix a vertex of a zero-one polynomial of degree at most $d$ and
vary only the coordinates whose individual flips change its value.
Flip each independently with probability $s$. The expectation has
degree at most $d$ by multilinearity. Its derivative at zero is the
sum of the individual changes, all of the same sign and magnitude
one. The endpoint bound proves the stated $d^2$ estimate.

Choose an inclusion-minimal set $Y$ maximizing $F$. Write $m=|Y|$.
On a Bernoulli $s$ subset of $Y$, the expected value of $F/F(Y)$
has degree at most $a$ and lies in $[0,1]$. Its derivative at one
is at least $m/2$, since deleting any one element decreases $F$
by at least half. Thus $m\le2a^2$. A coefficient on $k$ variables
has absolute value at most $\sum_{j=0}^k\binom kj2^j=3^k$ by
inclusion–exclusion. Consequently

$$
 F(Y)\le\sum_{k=0}^a\binom{2a^2}k3^k
 \le(6a)^a(1+1/(2a))^{2a^2}\le(6ea)^a.
$$

The middle inequality follows by weighting the summands by
$(1/(6a))^k$, bounding this weight below by $(1/(6a))^a$, and
using the binomial theorem. This gives $h\le H$.

## 5. Explicit consequences

Since $a\le n/2$, either $2n^2/L\ge\mu$ or $n^3/(32L^2)\ge\mu$,
proving the first bound in (2). For the second, it is enough to
consider $a\le\mu^{1/5}$. Then $\log_2 a<L/5$, and

$$
 r\le a\left(\frac{\log_2(6e)+1}{L}+\frac15\right)\le3a
$$

for $L\ge2$. The first alternative of (1) implies
$\mu\le8a^2(3a)^3=216a^5$. The second gives the same inequality
directly. This proves the second bound in (2), in particular
$a=\Omega(2^{L/5})$ with an absolute constant.

## 6. An earlier error forces a larger cube

Let $k$ be the smallest size of a set with $w\ne0$. Then

$$
 k\ge2L\qquad\text{or}\qquad n\ge 2^L+k-2.
$$

Indeed, assume $k<2L$. On the layer of size $k$ the only possible
values are $-1,0,1$. If necessary, interchange the parts and factors
so that some value is positive. This replaces both $w$ and
$\mathcal E$ by their negatives. Among positive witnesses $I\cup J$
on this layer choose one minimizing $j=|J|$ with $J\subseteq B$.
We have $j\ge L$. Delete an element of $J$. At the resulting vertex
the value and all deletion values are zero. Any extension by an
element of $B$ gives zero or one, since $|I|<L$. Any extension by an
element of $A$ gives zero or minus one by the choice of $j$. Hence
the operator $\mathcal E w$ there is twice the number of nonzero
extension values. This count is positive and divisible by $\mu$
by (3). There are only $n-k+1$ possible extensions.

In particular $n<2^L+L-2$ forces $k\ge2L$, since $k\ge L$ always.

For example, take $L=6$ when the split holds modulo 63 but fails
over the integers. If $n<68$ then $k\ge12$. The
[first-error bound](../cancellation/first-error.md) gives at least
4096 common indices and $M\ge221130$. Indeed the minimum finite
3-adic valuation is at least two. Among 4095 selected products off
$A$, either at least 2730 negative ones each cost 81 or more, or at
least 1366 positive ones each contribute 162 or more. In the latter
case use the total positive mass $M+1$. This numerical consequence
uses $n$ before any removal of matched pairs.
