# Two constraints on a first failure of lifting through matched pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed this argument and checker. The results have
not undergone peer review or formal verification.

Use either row family and the notation of Sections 1–3 of the
[matching argument](../uniform/matching.md), with no padding. Suppose the unpaired
coordinates $Y=A\sqcup B$ have residual caps $r=|A|$ and $s=|B|$,
and that with all matched pairs absent the tables split as
$z_A,z_B$ modulo 63, where $z_I=2^{|I\cap y|}$ on input $y\subseteq Y$.

Assume a first failure of the proposed split, with a smallest possible
number $l\ge1$ of matched pairs represented by just one member.
As in the matching argument, fix these pairs, remove whole pairs
and let $u$ count chosen members with doubled $F$ singleton.
Put $p=|A\cap y|$. Write $\sigma=(-1)^d$ for the ratio of the sign
$(-1)^h$ to $(-1)^{p+u}$, with $d\in\{0,1\}$. It depends only on $y$.
Set $u'=u$ if $d=0$ and $u'=l-u$ otherwise. Then modulo 63
$$
 F=J(y)2^{u'},\qquad G=K(y)2^{l-u'},\qquad JK=z_Az_B.
$$
These are the same orientation identities as for residual cap three.
Use the ratios $U=J/z_A$ and $V=K/z_B$. Modulo seven
$U,V\in\{1,2,4\}$ and $V=U^2$.

**Results.**

1. If $U=1$ modulo seven, a first failure requires $l=1$ and
   $\min(r,s)\ge82$.
2. If the $B$-degree of $U$ or the $A$-degree of $V$ is at most
   two modulo seven, then $U=1$ modulo seven.
3. In particular any first failure satisfies
   $l\le\min(r,s)-3$ and $3l\le2\min(r,s)$.
   If $\min(r,s)\le 2l+5$, then $d$ must be nonconstant.

For residual cap five these conditions leave only $l=1,2$, with
nonconstant $d$ and both indicated degrees at least three. The results
are necessary conditions for a failure. They do not prove the
general lifting theorem at residual cap five.

## 1. Opposite restrictions on the two ratios

Put $x_i=\mathbf1_{i\in y}$, $z_i=1+x_i$ and $q_i=1-x_i/2$,
so $z_i q_i=1$ on a bit. We use subscripts to denote products.
Over either residue ring, a multilinear polynomial $P$ satisfies
$$
 \deg(z_A P)\le r-t
 \quad\Longleftrightarrow\quad
 [q_I q_J]P=0\ \text{whenever }|I|-|J|<t,
 \qquad I\subseteq A,\quad J\subseteq B.                         \tag{1}
$$
Indeed $z_A q_I q_J=z_{A\setminus I}q_J$ has leading monomial
on $(A\setminus I)\cup J$ with unit coefficient. These supports
are distinct, so one can compare the largest degrees first.

Extract the product of both bits of each of the $l$ pairs in the
difference from the proposed split, after identifying and extracting
the other paired variables. By the orientation identities, the two
coefficients are $(-3)^l z_A(U-1)$ and $(-3)^l z_B(V-1)$, with
degree bounds $r-l,s-l$. Modulo seven this gives
$$
 \deg(z_A(U-1))\le r-l,\qquad
 \deg(z_B(V-1))\le s-l.                                        \tag{2}
$$
Thus $U-1$ requires $|I|-|J|\ge l$ in (1), and $V-1$ requires
$|J|-|I|\ge l$. In particular $\deg_B U\le r-l$ if $r\ge l$.
If $r<l$ then $U=1$. Also, if $3l>2r$ and $r\ge l$, then
$\deg_B V\le2(r-l)<l$ by squaring $U$, while every term of
$V-1$ requires $B$-degree at least $l$. Again $U=1$.

## 2. The sign cannot be the only discrepancy for small caps

Suppose $U=1$ modulo seven. Extract the doubled member of one pair
and both members of every other designated pair in the differences
from the proposed split. The coefficients modulo seven are
$-(-3)^{l-1}z_A d$ and $(-3)^{l-1}z_B d$, respectively.
The residual degree bounds give
$$
 \deg(z_A d)\le r-l+1,\qquad \deg(z_B d)\le s-l+1.             \tag{3}
$$
For $l\ge2$ the two requirements in (1) are incompatible, so $d=0$.
When the signs agree and $U=1$ modulo seven, the exponents agree
modulo two and modulo three, so the tables split modulo 63.
This contradicts failure.

Now let $l=1$. The exponent of $J$ has parity $p$ since
$h\equiv p+u+d\pmod2$ and $u'\equiv u+d\pmod2$. Its residue
modulo seven gives the exponent modulo three, so $J=z_A$ and
$K=z_B$ modulo 63. The coefficients in (3) are now $-z_A d$
and $z_B d$ modulo 63. Hence in its $q$-expansion **every**
nonzero term of $d$ has $|I|=|J|$ modulo the coefficient ring
$\mathbb Z/63\mathbb Z$. The equality of index sizes is an equality
of integers.

Moreover $d$ is invariant under complementing all residual inputs.
Indeed modulo three the Walsh frequencies of $(-1)^h$ select one
member of each matched pair and the prescribed constant columns,
leaving exactly $r$ residual coordinates. At fixed pair inputs,
$\sigma$ therefore uses only residual indices with equal numbers
from each part. All their sizes are even, and the two signs are
distinguished modulo three. This proves the complement symmetry
as an integer identity.

This symmetry is the formal substitution $q_i\mapsto3/2-q_i$ on
every coordinate. It is valid as a polynomial identity since both
sides are multilinear and agree on the cube. The equality of index
sizes also gives invariance under $q_i\mapsto-q_i$ simultaneously.
Composing gives translation by $3/2$ on every coordinate. Over
$\mathbb F_7$ its multiples include $-1$. Substituting $q_i=1-x_i/2$
and translating by $-1$ shows that **the ordinary $x$-expansion
of $d$ is balanced modulo seven**, with $|I|=|J|$ as integers.

Define
$$
 L=\sum_{i\in A}x_i\partial_i-\sum_{i\in B}x_i\partial_i,\qquad
 D=\sum_{i\in A}\partial_i-\sum_{i\in B}\partial_i.
$$
The operator $L-2D$ has eigenvalue $|I|-|J|$ on $q_I q_J$.
Conjugating by complementation gives $L+D$, so
$$
 (L-2D)d=(L+D)d=0\pmod{63},\qquad Ld=0\pmod{21}.              \tag{4}
$$

Suppose $d$ is nonzero. It vanishes at the origin by the choice of
the doubled singleton. Pick a smallest nonzero input $I\cup J$.
The coefficient there in the $x$-basis is one. Thus $|I|=|J|=m>0$.
All inputs using fewer than $m$ bits from either side have $d=0$,
since the $x$-expansion modulo seven has only balanced terms of
total degree at least $2m$.

Delete one element of $I$. At the resulting vertex, all deletion
derivatives vanish. Any addition in $B$ leaves fewer than $m$
bits in $A$. Therefore $(L-2D)d$ is $-2$ times the number of
additions in $A$ giving one. This positive count is divisible by 63.
In particular $r-m+1\ge63$. Take two such extensions, with union
$W\subseteq A$ of size $m+1$ on the first side, keeping $J$ fixed.
All deletions in $B$ again give zero. At $W\cup J$, the last
equation of (4) reads
$$
 d(W,J)\equiv\sum_{i\in W}d(W\setminus\{i\},J)\pmod{21}.
$$
The sum is at least two, hence at least 21. Thus $m\ge20$ and
$r\ge82$. The same holds for $s$ by symmetry.

## 3. Quadratic rows determine the ratio

Work over $\mathbb F_7$. We prove that $\deg_B U\le2$ implies
$U=1$. Exchange the two sides for the assertion about $\deg_A V$.

In the expansion of $V-1$ in $q$-monomials on $B$ the coefficient
of $q_J$ has $A$-degree at most $|J|-l$ by (1)–(2). Write
$\tau,\lambda,\Lambda$ for the constant, linear and quadratic
coefficients in this expansion, each viewed as a function of $A$.
Thus $\tau=0$ and $\lambda=0$ for $l\ge2$. We first show that
$\lambda=0$ for $l=1$ as well.

For $l=1$ consider a row of $U$ with at most one $A$ input present.
If $|y|\le3$, the two orientations give consecutive exponents of $F$
modulo six, both in $[0,|y|+1]\subseteq[0,4]$. There is no wrap, so
the exponent of $J$ lies in $[0,|y|]$ and has parity $p$.
Consequently the row equals one through size one in $B$, and one
or four on $B$ pairs. Since it is quadratic it equals
$1+3\sum_E x_E$ for certain pairs $E$. Two adjacent pairs give
zero or three on their triple, neither allowed. Two disjoint pairs
would then give zero on their union. A single pair would give
$V-1=x_E$ with $\tau=4$, also impossible. Hence all these rows are
one. Since $\lambda$ is constant and $\Lambda$ affine when $l=1$,
both vanish on the entire $A$ cube.

We use the following finite assertion for all $l$. Let $f$ be any
quadratic function of Boolean inputs over $\mathbb F_7$ with values
in $\{1,2,4\}$. Suppose $f^2-1$ has zero constant and linear
coefficients in the $q$-basis. A relevant bit is one on which $f$
depends. The complete list on the relevant bits, in increasing
binary mask order, is

| Relevant bits | Values of $f$ | Coefficient on each pair in $f^2-1$ in the $q$-basis |
|---:|---|---:|
| 0 | $1$ | none |
| 3 | $2,1,1,4,1,4,4,4$ | 4 |
| 4 | $2,1,1,1,1,1,1,2,1,1,1,2,1,2,2,4$ | 3 |

In particular the vector of quadratic coefficients uniquely
determines the row. Each nonconstant row has nonzero coefficients
on exactly the pairs from its relevant set, so that set is
determined as well. For $l\ge2$ the vector $\Lambda$ is constant,
and for $l=1$ we already proved it zero. The rows of $U$ are
therefore all identical. The first condition of (2) now forces
$U=1$ since every term of $U-1$ needs an $A$ index.

The finite assertion can be checked with the standard-library
program [liftrows.py](liftrows.py). Run `python -B liftrows.py` on
Python 3.10 or later. It produces

~~~text
bits normalized full survivors
0 1 1 1
1 3 2 0
2 27 22 0
3 317 244 1
4 1789 672 1
5 6479 448 0
6 17991 0 0
7 41945 0 0
~~~

The first column of counts fixes the empty value to one by scaling.
The program visits masks in increasing order and tries all possible
values through size two. Each coefficient equals the chosen value
minus the sum of proper-submask coefficients. On larger masks the
value is forced by the zero coefficient and must belong to the
allowed set. The union of masks carrying nonzero coefficients gives
the relevant variables. The full column counts rows depending on
all variables. Since none occurs in dimensions six and seven, at
most five bits can be relevant in any dimension. Otherwise, take
nonzero monomials until their union first reaches size at least six.
This takes six or seven variables and the monomials persist after
setting other inputs to zero. Finally, on each full row the program
restores all three possible scales and expands $f^2-1$ using
$x_i=2-2q_i$. Irrelevant inputs have zero coefficients and have no
effect on this test.

## 4. Bounds on the number of single pairs

By Section 1, $3l>2r$ forces $U=1$. If $r\le l+2$, either $r<l$
or $\deg_B U\le2$, again forcing $U=1$. By Section 2 either
situation excludes a first failure, as $l=1$ in these situations
would imply $r\le3$. Interchanging the parts gives both claimed
inequalities on $l$.

Finally suppose $d$ is constant. The exponent of $U$ is invariant
modulo six under complementation of $Y$. To see this, complement
all original inputs. The sign-change count among residual deletions
is $p$ since $d$ is constant, and the paired singles contribute
$u'$. The label identity for $h$ minus this count modulo three
applies because the full flip belongs to the label kernel. More
explicitly, at the original input the count is $p+u'$. At its
complement it is $(r-p)+(l-u')$ plus one per other matched pair
and one per constant all-one column. Those extra terms are also
the changes to $h$ modulo six from including the respective pairs
and columns. Subtracting the counts shows that the exponent of $U$
is unchanged modulo three. This suffices for symmetry of $U$ modulo
seven. Its parity is also unchanged since $d$ is constant.

For a $B$ frequency $J$ let $P$ be the corresponding partial
Walsh coefficient of $U-1$. By (2) and complement symmetry both
$z_A P$ and $\prod_{i\in A}(2-x_i)P$ have degree at most $r-l-|J|$
in $A$. Expand $P$ in the tensor basis with factors $1/(1+x_i)$
and $1/(2-x_i)$, whose determinant on a bit is $3/4$. A term with
$v$ second choices has respective leading degrees $v,r-v$ after
multiplication. For each multiplier the leading monomials are
distinct, with nonzero leading factors. Comparing highest degrees
first gives $\max(v,r-v)\le r-l-|J|$ for each surviving term. Hence
every such $J$ has $|J|\le\lfloor r/2\rfloor-l$. If $r\le2l+5$
the quadratic criterion of Section 3 applies, or $U=1$ directly
if the bound is negative. The same holds on exchanging sides.
For $l\ge2$ Section 2 excludes a failure. For $l=1$ the constant
$d$ is already zero at the origin, again giving the split.
