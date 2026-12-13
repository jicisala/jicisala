# A supplement for caps twelve and thirteen

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the hypotheses and notation of the [word argument](words.md),
now with $a=12$ or $13$. Its finite reduction remains valid for
these caps, with the same formulas for the bounds. This extension
uses the reflection congruence as well as the two degree caps.
In particular we will not assume that a sign sequence of degree
twelve or thirteen has period three.

## 1. Which parts of the earlier proof still apply?

In Section 1 of the word argument the binomial divisibilities
$9\mid\binom{81}{j}$ and $7\mid\binom{49}{j}$ hold through $j=13$,
by the same proof. Thus the bound $N_7$ still holds.
Sections 3 and 4 continue to hold with the new $a$. The only
change needed there is that positive-weight elements now satisfy
$A^{14}=0$, still enough for $(1+A)^{81}=1$. In particular the
same alphabet, length bounds, block homogeneity and factorization
$K_J=1+A_J$ are available. The sign lemma of Section 2 is used
below only when its actual degree hypothesis holds.

Recall that the core $C$ and the block positions $P$ satisfy
$|C|+|P|=a$. We need to show that the core difference $\lambda$
annihilates modulo three each surviving product
$A_{J_1}\cdots A_{J_u}$, where the distinct $J_i$ cover $P$.
If $\sum_i |J_i|>|P|$ this follows already over $\mathbb Z/9$
by the weight bound. Hence suppose equality, so the $J_i$
partition the block. If any $|J_i|\ge2$, select that factor in
Section 5. Repeating $K_{J_i}$ gives a sequence of degree at most
$\lfloor a/2\rfloor$ in the binomial basis, since each forward
difference inserts $A_{J_i}$ of weight at least two. The period
three argument there applies without change.

It remains to consider a product with **only singleton indices**.
Here $K_{\{i\}}=M_{\{i\}}=1+X_{\{i\}}$. We may thus work with
ordinary bits from distinct ordered blocks, together with the
core bits. Each block bit is passive.

## 2. The family of sequences

Choose one of the singleton factors. Replace it by $k$ copies of
its letter $K=1+X_{\{i\}}$ in consecutive blocks. Write $S$ for
the selection among all other singleton factors and the core bits,
a cube of $a-1$ bits. Omit the other unselected letters, preserving
the order. Denote by $f(S,k)$ the resulting evaluation modulo nine
as in (9) of the word argument. This defines a sequence algebraically
for all $k\ge0$ with period dividing 81. For $0\le k\le80$ the
words fit within the available blocks, hence give actual inputs of
the original table. For fixed $S$, their values are $\pm f(S,0)$
since the varying block assignments use only passive bits and the
core assignment stays fixed.

The degree of $f$ is at most $a$ when a product
$x_I(S)\binom{k}{j}$ is assigned weight $|I|+j$. Indeed $K^k$
expands with coefficient $\binom{k}{j}$ on $X_{\{i\}}^j$.
Taking a difference in any of the other singleton bits inserts
its positive-weight symbol. Each core difference extracts a
further bit in the original coefficient, as in Section 4 of the
word argument. Thus every coefficient of weight greater than $a$
is zero modulo nine. In particular the $j$-th forward difference
in $k$ has degree at most $a-j$ in $S$ for each fixed $k$.
All these degree claims use binomial coefficients as integer-valued
functions before reduction.

Write $E$ for forward shift in $k$ and $\Delta=E-1$. For every
$S$ the sequence has period dividing nine. In fact, if its least
period were $3q\ge27$ then $q\ge9$. The proof of the sign lemma
in the word argument gives the same contradiction, since
$\Delta^{4q}f=0$ follows from $4q>a$.
Consequently
$$
 \Delta^9 f=-3(\Delta^3+\Delta^6)f\pmod9,                   \tag{1}
$$
by expanding $E^9=(1+\Delta)^9$.

Let $t(S,k)$ denote the sign represented by $f(S,k)$ modulo three.
Use the operators on these signs over $\mathbb F_3$,
$$
 D=E^3-1=\Delta^3,\qquad u=Dt,\qquad v=D^2t .
$$
Equation (1) says
$$
 (\Delta^9 f)/3=-E^3u\pmod3.
$$
Division is well defined since the values are divisible by three
modulo nine. It preserves the degree bound $a-9$ in $S$ after
passing from modulus nine to modulus three, by inclusion–exclusion.
Applying $\Delta^3$ gives
$$
 (\Delta^{12} f)/3=-E^3v\pmod3 .
$$
Thus $u$ has degree at most $a-9$ and $v$ has degree at most
$a-12\le1$ in $S$ for each $k$. Moreover $v$ has degree at most one
in $k$ as well. In either case
$$
 v(S,k)=v(S,0)+\gamma k\pmod3                             \tag{2}
$$
for one scalar $\gamma$ independent of $S$, because
$\Delta^{14} f=0$ and $\Delta^{13} f$ is constant in $S$.

## 3. Reflection makes the affine function rigid

For any actual input $W$ let $r(W)$ be the number of deletions
changing $t(W)=(-1)^{h(W)}$. We use
$$
 h(X\setminus W)\equiv h(W)+a-2r(W)\pmod3.                 \tag{3}
$$
For completeness, put $H=\chi_XG$ and let $\Pi$ project onto
levels below $a$ of parity opposite to $a$. The pure level of
$t$ modulo three gives $t(X\setminus W)=(-1)^a t(W)$ exactly.
Thus $\Pi t=0$ and
$F(W)-(-1)^a F(X\setminus W)=2\Pi(F+H)(W)$ modulo nine.
Use $F\equiv t(1-3h)$ and $H\equiv t(1-3(|W|-h))$ modulo nine.
Dividing by $-3$ gives
$$
 t(W)(h(W)-h(X\setminus W))=2\Pi(|W|t)(W)
 =t(W)(2r(W)-d(W))\pmod3
$$
where $d(W)$ counts all sign-changing flips. Indeed
$2|W|=|X|-\sum_i\chi_{\{i\}}$, and the downward shifts arise
from the part of $t$ odd under each flip, namely
$(t(W)-t(W\triangle\{i\}))/2$. The sum over neighbors acts on
level $a$ by $|X|-2a$, so $d(W)\equiv a\pmod3$, proving (3).

In particular flipping any passive bit preserves $r$ modulo three,
since it preserves the exponents modulo three both at the given
input and at its complement. Thus the residue of the deletion
count on the word for $(S,k)$ is the same as at $(S,0)$.
Denote the latter count by $r_0(S)$. All deletions in the $k$
repeated letters have the same predecessor sign $t(S,k-1)$.
Likewise deleting any bit of $S$ gives $t(S\setminus\{i\},k)$.
These statements use block homogeneity, which permits moving the
remaining selected blocks into consecutive positions preserving
order. We need them only for $0\le k\le8$.

At $S=\varnothing$, $r_0(S)=0$. For $1\le k\le8$ not divisible
by three the sign cannot change from $k-1$ to $k$, as that would
give $k$ sign-changing deletions. Hence
$$
 v(\varnothing,0)=\sum_{j=0}^2 t(\varnothing,3j)
   =\sum_{j=0}^2 t(\varnothing,3j+1)=v(\varnothing,1)\pmod3.
$$
This uses $D^2=1+E^3+E^6$ modulo three. Thus $\gamma=0$ in (2).
Write simply $v(S)$ from now on.

For $k=0,3,6$ the repeated-letter deletions contribute zero
modulo three to the sum of sign differences. The remaining
differences therefore sum to $2r_0(S)t(S,k)$ modulo three.
Summing over these three values of $k$ yields
$$
 \sum_{i\in S}\bigl(v(S)-v(S\setminus\{i\})\bigr)
 =2r_0(S)v(S)\pmod3.                                      \tag{4}
$$
At each singleton, (4) forces $v(\{i\})=t(\{i\},0)v(\varnothing)$.
By affinity,
$$
 v(S)=v(\varnothing)\bigl(1+\#\{i\in S:t(\{i\},0)=-1\}\bigr)
 \pmod3 .
$$
If $v(\varnothing)\ne0$, there cannot be two negative singletons.
Their pair would have value zero, whereas the left side of (4)
there would be $2v(\varnothing)\ne0$. Thus $v$ either vanishes
identically or is nowhere zero.

## 4. Finishing the highest-degree test

If $v$ is identically zero, each triple
$t(S,k),t(S,k+3),t(S,k+6)$ sums to zero modulo three and therefore
has identical signs. The original values of $f$ for fixed $S$
are $\pm f(S,0)$, so the period three conclusion is true modulo
nine as well. The argument of Section 5 of the word proof applies.

If $v$ is nowhere zero, each triple of signs consists of two copies
of $v$ and one of $-v$. Its first sign is determined by $v$ and
the difference $u=t(S,k+3)-t(S,k)$,
$$
 t(S,k)=v(S)+u(S,k)-v(S)u(S,k)^2\pmod3.                   \tag{5}
$$
Indeed, the possible differences are $0,v,-v$, with first signs
$v,v,-v$, respectively. It follows that for fixed $k$ the degree
of $t$ in the ordinary context bits $S$ is at most
$1+2(a-9)\le9$. This is less than $a-1$.
The desired image under $\lambda$ of the product of singleton
differences is precisely the full alternating difference in $S$
of $f(S,1)-f(S,0)$. It consequently vanishes modulo three.

This proves the same contradiction at the top coefficient in all
cases. The deletion argument of Section 6 of the word proof is
unchanged, completing the extension.
