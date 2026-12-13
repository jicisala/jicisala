# Divisibility constraints on the first homogeneous discrepancy

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the setting and notation of [the first-discrepancy argument](../cancellation/first-six.md).
Assume $F$ is homogeneous in $z_i=1+x_i$, its complementary degree caps
with $G$ are $a,b$, and $FG=z_X$ on the Boolean cube. Write $A$ for the
$a$ doubled singletons of $F$, $B=X\setminus A$, $P=F-z_A$, $Q=G-z_B$.
Suppose the first discrepancy has size $k=2l\ge6$.

We give a necessary condition in arbitrary degree and use it to exclude
both possible first discrepancies when $a=8$. Combined with the
first-discrepancy argument this proves the coordinate classification
for homogeneous $F$ whenever $a\le8$. The new step uses no enumeration
of Boolean tables.

## 1. A general divisibility condition

For $U\subseteq A$ of size $l$ and $T\subseteq B$ set
$$
x_U(T)=F(U\cup T)/2^l,\qquad
R_J(T)=\sum_{\substack{U\supseteq J\\ U\subseteq A,\ |U|=l}}
                (1/x_U(T)-1)
\qquad(J\subseteq A,\ |J|\le l).
$$
Here the subscript $U$ on $x_U(T)$ denotes a normalized value, distinct
from the membership variables $x_i$.

Every discrepancy needs at least $l$ elements in each part, by Section 1
of the [first-discrepancy argument](../cancellation/first-six.md). The complement formula there shows
that every discrepancy also needs at least $l$ **missing** elements of
each part. The extension equation applied to $J\cup V$ for $|J|=l-1$
and any $V\subseteq B$ gives
$\sum_{U\supset J,\,|U|=l}d_{U\cup V}=0$ for the coefficients $d$ of $P$.
Summing over $V\subseteq T$ shows
$$
\sum_{U\supset J,\,|U|=l}x_U(T)=a-l+1.
\tag{1}
$$
All summands are positive powers of two, possibly fractional.
Each is strictly less than $a-l+1$, so each is at most $2^d$ for
$d=\lfloor\log_2(a-l)\rfloor$. In particular $2^d R_J$ is integer-valued.

**Claim.** For $|J|=j\le l$ and $|T|=l$,
$$
R_J(T)\in 2^{l-j-d}\mathbb Z .
\tag{2}
$$

Fix $J$ present and include all remaining elements of $A$ independently
with probability $p$. Average $Q$ over this choice, leaving $B$ as
Boolean variables. The resulting polynomial has total degree at most $b$.
It is divisible by $p^{l-j}(1-p)^l$ since every nonzero term of its
Bernoulli expansion needs at least $l-j$ new present and $l$ missing
elements of $A$. Its coefficient of $p^{l-j}$ is
$\sum_{U\supseteq J,\,|U|=l}Q(U\cup T)=2^{|T|}R_J(T)$.
This coefficient equals the quotient by the displayed factor at $p=0$,
so its degree in $B$ is at most $b-2l+j$.

Expand $2^{|T|}R_J(T)$ in the products $z_I$ for $I\subseteq B$.
After dividing by $z_B$, each $z_I/z_B$ becomes
$\prod_{i\notin I}(1-x_i/2)$ on the cube. Thus the multilinear polynomial
$R_J$ expanded about the all-two vector has no terms below degree $2l-j$.
The polynomial $2^dR_J$ has integral coefficients by Möbius inversion,
also after this integer translation. Expanding back about zero, the
coefficient on a set $T$ of size $l$ in $2^dR_J$ is divisible by
$2^{2l-j-l}$. The same coefficient equals $2^dR_J(T)$ since smaller
sets have zero discrepancy. This proves (2).

At $j=l-1$, (2) excludes a term $x_U(T)=2^d$ for $|T|=l$.
Indeed at most one such term fits into (1), since $a-l+1\le2^{d+1}$
and there are at least three positive terms. A single such term would
make $2^d R_J(T)$ odd. Thus all initial values satisfy
$F(U\cup T)\le 2^{l+d-1}$.

## 2. The case $a=k=8$

Now $l=4$ and $d=2$. Since $a=2l$, only terms of degree $2l$ occur
in $P$ and each uses exactly $l$ indices per part. For each $T$ the
weights $x_U(T)-1$ have zero sums over all $U$ containing a prescribed
proper subset of size less than $l$, by (1) and summation. By
inclusion–exclusion the sum of weights disjoint from a given $U$ equals
$(-1)^l(x_U(T)-1)$. There is just one disjoint $l$-set, so
$x_{A\setminus U}(T)=x_U(T)$. Consequently $2R_\varnothing(T)$ is
integer-valued for every $T$ by pairing complementary sets. Repeating
the proof of (2) with this improved denominator gives
$$
R_\varnothing(T)\in 8\mathbb Z \qquad (|T|=4).
\tag{3}
$$

Fix any four-set $T\subseteq B$. By (1) the five numbers
$F(U\cup T)$ on the four-sets $U$ containing a fixed triple $J$
sum to 80. Each is a power of two at most 32. The complete possibilities
are listed below. Indeed either two, one or zero terms are 32. With two,
the remaining three powers sum to 16, so they are $4,4,8$. With one,
four powers at most 16 sum to 48, forcing $8,8,16,16$.

| Triple type | Five values | $R_J(T)$ |
|---|---|---:|
| X | $4,4,8,32,32$ | $6$ |
| Y | $8,8,16,16,32$ | $3/2$ |
| Z | $16,16,16,16,16$ | $0$ |

For a fixed pair $I\subseteq A$, let $u,v$ count triples of types
X and Y through $I$. In the sum over those six triples each four-set
through $I$ occurs twice. Hence
$R_I(T)=3u+3v/4$, which is integral by (2). Therefore $v=0$ or $4$.
If a type X triple contains $I$, its two four-sets with value four
give two further distinct X triples through $I$. Thus $u\ge3$ and
$v=0$. No Z triple can share a pair with X, since the common four-set
would need value 16. All six triples through $I$ are then X.

Because any two triples can be linked by successive one-element
exchanges, the existence of one X forces all 56 triples to be X.
Summing their $R_J(T)$ and dividing by four gives
$R_\varnothing(T)=84$, contradicting (3). Otherwise, if $v'$ is the
total number of Y triples, $R_\varnothing(T)=3v'/8$. Equation (3)
forces $64\mid v'$, hence $v'=0$. All triples are Z, so every
$F(U\cup T)=16$. Since $T$ was arbitrary, this contradicts a first
discrepancy of size eight.

This excludes $a=k=8$.

## 3. The case $a=8,k=6$

Here $l=3$ and $d=2$. Fix a three-set $T\subseteq B$ exhibiting a
discrepancy, and for triples $U\subseteq A$ let
$w_U=F(U\cup T)-8=d_{U\cup T}$. The final bound of Section 1 gives
$F(U\cup T)\le16$. Thus every positive weight is eight and every
negative weight is at most $-4$. The weights sum to zero over triples
through any pair by (1), hence also through any singleton and in total.

For a four-set $C\subseteq A$ let $D_C=\sum_{U\subset C} w_U$,
where $U$ ranges over triples. Inclusion–exclusion using those zero sums
gives $D_{A\setminus C}=-D_C$. Write $S=C\cup T$.
Since $|S|=7$, the only possibly nonzero coefficients of $P$ on
proper subsets of $S$ are the four weights in $D_C$. Thus $F(S)$
and $2^{7-a}F(X\setminus S)$ are respectively
$16+D_C+d_S$ and $8+2D_C-d_S$ by the complement formula.
The second expression is integral by this formula. Both $3(8+D_C)$ and $3(8-D_C)$ must therefore be sums of two
positive integer powers of two. This gives $|D_C|<8$, and checking
the eight integers $0,\ldots,7$ for at most two ones in each binary
sum leaves only $|D_C|=0,4$.

For each triple $U$ one has
$$
\sum_{C\supset U,\ |C|=4} D_C=2 w_U .
$$
Indeed $w_U$ occurs five times, and triples differing by one element
contribute $-w_U$ for each of its three pairs. When $w_U=8$, the
five summands must total 16, so none can be negative. Thus a four-set
with $D_C=-4$ contains no positive weight and exactly one negative
weight, equal to $-4$. Since every negative triple must occur in
some four-set of negative sum, all negative weights are $-4$.

Two positive triples cannot share a pair, as their union would have
sum at least $16-8=8$. Each pair occurring in a nonzero triple thus
belongs to exactly one positive and two negative triples. Let $p>0$
count positive triples. There are $2p$ negatives. Double counting
with the preceding identity gives
$$
192p=2\sum_U w_U^2=\sum_{|C|=4}D_C^2\le70\cdot16,
$$
so $p\le5$. But $R_\varnothing(T)=2p-p/2=3p/2$ belongs to
$2\mathbb Z$ by (2). Hence $p=4$.

The graph of pairs belonging to nonzero triples has $3p=12$ edges.
Each edge lies in at least three triangles, so each nonisolated
vertex has degree at least four. There must be at least six such
vertices to support 12 edges and at most six by the degree sum.
Their graph is four-regular on six vertices, a complete graph
minus a perfect matching. Each edge then lies in just two triangles,
a contradiction. This excludes the last case for $a=8$.
