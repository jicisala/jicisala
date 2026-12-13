# A single red and eight blues

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

**Claim.** Under the hypotheses of [the sign note](sign.md),
including (1) and the integer tables $F,G$, suppose $b=8$ and
there are no active all-blue four-sets. Then $e=0$.

By the proposition in that note it suffices to exclude four-sets
with a single red. We use the local constraints and linear tests
of [the eleven-blue argument](oneblue.md) on the eight blues.
Those tests use only the selected blues and do not require
additional coordinates.

## One and two reds

Let $Y$ be the selected blues and put $s=|Y|$. For each red $i$
let $H_i$ be the triples of blues making an active four-set with
$i$, and $p_i(Y)$ the number of these triples in $Y$ modulo three.
For two distinct reds $i,j$, let $K_{ij}$ be the graph of blue pairs
making an active four-set with $i,j$, and $g(Y)$ the number of its
edges in $Y$ modulo three. The activity indicators on $Y$ with
one or both of these reds are

$$
 a_i=(4-s)p_i,\qquad a_j=(4-s)p_j,\qquad
 a_{ij}=(3-s)(g-p_i-p_j) \pmod3.
$$

These identities follow from (1) with the signs on contributing
four-sets. Each right side has to be zero or one. In particular,
if $s$ is not divisible by three we must exclude
$g\equiv s+p_i+p_j\pmod3$, since $(3-s)s\equiv2$.

Write $D_i=F^c-F$ on the face with just $i$ selected, and
$D_{ij}=F^c-2F$ on the face with exactly $i,j$ selected.
Both have blue degree at most four modulo seven by the zero-red
argument of the sign note. For the second face, define

$$
 r=a_i+a_j,\qquad m=\sum_{v\in Y}a_{ij}(Y\setminus\{v\}),\qquad
 d=\begin{cases}
 2-r+m & a_{ij}=0,\\
 r+s-m & a_{ij}=1 .
 \end{cases}
$$

Indeed $d$ counts deletions changing sign. For $s\le2$, $d=2$
because all predecessors are ordinary and the two-red input can
only change sign at $s=2$. With $\delta=d-2$ modulo three,

$$
 D_{ij}=2(2^\delta-1)F\pmod7.
$$

Thus $D_{ij}$ vanishes below size three. It takes values zero,
in $U=\{1,2,4\}$, or in $-U$ according as $\delta=0,1,2$.
Here we used $2U=U$. This allows precisely the interpolation and
proportional-row tests used for $D_i$ in the eleven-blue argument,
with $\delta$ recomputed for the two-red face.

## Enumeration

The checker uses [eightblue.py](eightblue.py), [eightblue.cpp](eightblue.cpp)
and [oneblue.py](oneblue.py). Run with a C++20 compiler, Python 3.10
or later and NumPy 2 or later. For example,

~~~sh
g++ -O3 -std=c++20 eightblue.cpp -o eightblue
python eightblue.py ./eightblue
~~~

1. Generate the 230 surviving nonempty single-red candidates from the
   earlier eight-vertex step. Apply all permutations of the blues
   to each new representative. Including the empty triple family,
   this gives 53 orbits with 127612 labeled families in total.
   Sort orbits by cardinality, breaking ties by least mask.
   Assume some $H_i$ is nonempty. Choose $i$ in a largest orbit
   in this ordering among the five reds, then permute blues so
   $H_i$ is its least mask. For every other red $j$ allow every
   labeled family in the same or an earlier orbit.
2. For each such $H_i,H_j$, enumerate graphs $K_{ij}$ by the
   condition on $g$ above. The C++ program handles blue pairs
   in increasing bit-mask order. It assigns all 15 edges on six
   vertices, then the six edges to vertex seven and the seven to
   vertex eight. At each stage it tests every newly available
   $Y$ of size at least four with $3\nmid s$. Smaller sizes
   always pass. For each $Y$ and each residue, bit masks list
   all assignments to the fresh edges avoiding that residue.
   Subtract the number of previously assigned edges inside $Y$
   from the forbidden residue before intersecting these masks.
   The three stages use $32768,64,128$ candidate bits. There
   are 7178 surviving ordered records $(H_i,H_j,K_{ij})$.
3. With $H_i$ fixed, choose four records with repetition for
   the four remaining reds. For each blue triple $T$ and blue
   pair $E$, the triple equations in (1) give respectively

$$
 \sum_{j\ne i}[T\in H_j]\equiv-[T\in H_i],\qquad
 \sum_{j\ne i}[E\in K_{ij}]\equiv
 \#\{T\in H_i:E\subseteq T\}\pmod3 .
$$

   The second equation uses the triple $\{i\}\cup E$.
   The checker labels each record by its 56 triple and 28 pair
   bits. For two labels their bitwise exclusive-or and intersection
   give the masks of positions summing to one and two, respectively.
   Look up all pairs of records whose masks supply the remaining
   residues. Keeping indices in nondecreasing order leaves 325
   choices of four records, called stars.
4. Require the two-red linear tests on all four records of each
   star. Two stars survive. The checker verifies the following
   properties of both. The eight blues split into blocks $P,Q$ of
   four. The family $H_i$ consists of exactly the triples meeting
   both blocks. Some $j\ne i$ has $H_j$ and $K_{ij}$ both empty.

## The two remaining stars

For the indicated $i,j$ put $W=2D_{ij}-3D_i$ modulo seven.
We first show that $W$ has degree at most three. Fix a blue
quartic monomial. Since $F$ has total degree at most five,
its coefficient in $F$ has the form
$L(x)=a+\sum_k b_k x_k$ in the red bits. Because the blue degree
is at most four modulo seven, the coefficient in $F^c$ is
$L(1-x)$. The identity $F^c=4F$ at zero reds gives
$\sum_k b_k=3a$. Thus the coefficients in $D_i,D_j,D_{ij}$
are respectively

$$
 3a-2b_i,\quad 3a-2b_j,\quad 2a-3(b_i+b_j).
$$

Twice the third equals three times the sum of the first two
modulo seven. Since $H_j$ is empty, $D_j=0$, proving the claim
about $W$. Both terms vanish below size three, so $W$ is the
sum of its triple values inside each input.

Write $l=|Y\cap P|$, $q=|Y\cap Q|$. We have

$$
 p_i(Y)=\binom l2 q+l\binom q2=lq(l+q-2)/2 \pmod3 .
$$

Wherever $p_i=0$, both terms of $W$ vanish. For $D_i$ this
follows from the single-red formula. For $D_{ij}$ we have
$a_i=a_j=a_{ij}=0$ and $m\equiv-(4-s)(s-3)p_i=0$, by counting
the $s-3$ deletions preserving each triple.

Fix one vertex $v$ of $Q$. At $(l,q)=(3,1)$ the displayed
$p_i$ is zero. As the pure triple has value zero, the values
$W(E\cup\{v\})$ on the three edges $E$ of any triangle in $P$
sum to zero. The same holds with the blocks exchanged.

Next take $(l,q)=(2,3)$, again giving $p_i=0$. For the pair
$E$ selected in $P$, all triples consisting of one member of
$E$ and two vertices in $Q$ sum to zero by the preceding triangle
relations. The pure triple contributes zero. Thus the sum of
$W(E\cup\{v\})$ over any three vertices $v$ in $Q$ is zero.
Comparing triples on its four vertices shows the four values
are equal. Three times this common value is zero, so all vanish.

At such a mixed triple the single-red input is active and has
three deletions changing sign. The two-red input is ordinary
and has just one deletion changing sign. Therefore $D_i,D_{ij}$
both belong to $-U$. The equality $2D_{ij}=3D_i$ is impossible,
since $3/2=5$ modulo seven lies outside the subgroup $U$.
This excludes both stars and proves the claim.
