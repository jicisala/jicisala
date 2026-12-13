# Squared Walsh residues for supports of size thirteen and sixteen

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this finite
argument and program. They have not undergone peer review or formal
verification.

Let $t:\mathbb F_2^n\to\{-1,1\}$ and define its Walsh coefficients by

$$
\widehat t(u)=2^{-n}\sum_{x\in\mathbb F_2^n}t(x)(-1)^{u\cdot x}.
$$

Since the denominator is a power of two, the coefficients have
well-defined residues modulo three and nine. Let $\mathcal S$ be
the support of $\widehat t$ modulo three, let $m=|\mathcal S|$,
and let $d$ be the affine dimension of $\mathcal S$ over $\mathbb F_2$.
Write

$$
s=\#\{u\in\mathcal S:\widehat t(u)^2\equiv1\pmod9\},\qquad
v=\#\{u\in\mathcal S:\widehat t(u)^2\equiv7\pmod9\}.
$$

The remaining $m-s-v$ indices of $\mathcal S$ have squared residue
four. Every frequency outside $\mathcal S$ has squared residue zero.

**Lemma.** For $m=13$ we have $4\le d\le6$, and for $m=16$ we have
$4\le d\le8$. The following table gives all possible pairs $(s,v)$
for $m=13$ and for $m=16$ with $d\ge6$.

| $m$ | $d$ | Possible pairs $(s,v)$ |
|---:|---:|---|
| 13 | 4 | $(12,1)$ |
| 13 | 5 | $(0,1)$ |
| 13 | 6 | None |
| 16 | 6 | $(0,0)$ |
| 16 | 7 | None |
| 16 | 8 | None |

The six rows use the [finite check](spectral.cpp). The argument
requires no assumption on the Hamming weights of the original
frequencies.

## 1. The sign equations

Write $\epsilon_u=\widehat t(u)\bmod3$ as a sign for $u\in\mathcal S$.
Since $t^2=1$, multiplication of characters gives $m\equiv1\pmod3$
at the zero frequency. At every nonzero frequency $y$ it gives

$$
\sum_{\substack{\{u,w\}\subseteq\mathcal S\\u+w=y}}
\epsilon_u\epsilon_w=0\pmod3.
\tag{1}
$$

The pairs are unordered, since the factor two is invertible.
In particular no difference can be represented by just one pair.

Conversely these equations and $m\equiv1\pmod3$ make the inverse
Walsh sum over $\mathbb F_3$ square to one at every input. It lifts
uniquely to a sign function by taking the integer representative
$1$ or $-1$. The Walsh transform of this lift reduces to the assigned
spectrum. This proves that the sign test is exact.

## 2. Normalization and the dimension bound

Translating frequencies by a vector amounts to multiplying $t$ by
a character. An invertible linear transformation of frequencies
corresponds to an invertible change of input. Both preserve the
histogram of squared residues. Send the affine span to the first $d$
coordinates by these operations. The resulting sign function modulo
three depends only on those coordinates, and the same is true over
the integers by uniqueness of the sign lift. Its normalized Walsh
coefficients are therefore those on the $d$-cube, extended by zeros.

Put $r=d+1$. Identify the frequency space with the odd-weight
vectors in $\mathbb F_2^r$ by adjoining a final bit to make the
weight odd. This is an affine bijection, and the first $d$ bits
give its inverse. Under another affine change, an affine basis of
the support becomes $e_1,\ldots,e_r$. Every additional point now
has odd weight at least three.

The $\binom r2$ pairs of basis points give distinct weight-two
differences. Each needs another representation. An extra point
forms at most three weight-two differences with the basis, since
this requires a point of weight three and removal of one of its
three bits. Thus

$$
\binom r2\le 3(m-r)+\binom{m-r}{2}.
$$

The left side increases and the right side decreases for
$1\le r\le m$. For $m=13$ the inequality fails at $r=8$,
and for $m=16$ it fails at $r=10$. The lower bound $d\ge4$
follows from $m\le2^d$.

We may further make the $r$ basis signs positive. On an affine basis,
any prescribed assignment of sign changes extends to a phase
$(-1)^{c+u\cdot z}$ on the $d$-dimensional frequency space.
Multiplying the coefficients by that phase translates the input
by $z$ and changes the global sign if $c=1$. Hence even the
individual squared Walsh coefficients are unchanged. Finally, a
permutation of the $r$ bit positions sends a least-weight extra
point to the vector of that weight with all ones in the lowest
positions. Such a permutation acts affinely on the odd-weight
hyperplane and permutes the positive basis signs.

## 3. The finite search

For every odd $w$ from three to $r$, the program starts with the
basis and this designated extra point of weight $w$. It allows only
additional odd points of weight at least $w$. The choice of $w$
and the preceding normalizations cover every possible support.

Suppose the partial support has $c$ points and $q=m-c$ slots left.
At most $cq+\binom q2$ new pairs are available. At most
$(3+c-r)q+\binom q2$ can have weight-two difference, using the
basis bound above. If either number is smaller than the corresponding
number of differences represented exactly once, completion is
impossible.

Otherwise select a difference $y$ represented exactly once, if there
is one. Every completion needs another pair with difference $y$.
The program tries all possibilities with one old and one new point,
then all unordered pairs of new points. If there is no such $y$,
it tries all possible new points. When the support is full the
program tries every sign assignment outside the basis and checks
(1). This search can reach a support more than once. The output
records distinct profiles only.

For each passing assignment the program forms the unique sign lift.
It evaluates the Walsh sum on inputs with last bit zero, which pairs
the first $d$ bits of each odd vector with all $2^d$ inputs once.
For a resulting integer Walsh sum $C$, the residue tests compare
$C^2$ with $2^{2d}$ and $7\cdot2^{2d}$ modulo nine. These are precisely
the two conditions in the definitions of $s,v$.

## 4. Reproduction

Compile [spectral.cpp](spectral.cpp) with a C++17 compiler using
32-bit or wider integers. For example, with GCC run

~~~sh
g++ -std=c++17 -O2 spectral.cpp -o spectral
./spectral
~~~

The [recorded output](spectra.txt) gives one line per row of the
table. The search uses at most nine coordinate bits and nine free
sign bits. For any fixed nonzero difference, the unordered pairs
are disjoint, so there are at most eight of them. The Walsh sums
have absolute value at most $256$. All arithmetic in the tests
is integral.
