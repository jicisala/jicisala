# A slope test for two quintic factors modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $|X|=10$, with integral $0\le h(S)\le |S|$. Assume that the
multilinear membership polynomials of $F=2^h$ and $G=2^{|S|-h}$
have degree at most five modulo 63. Call a coordinate red if its
singleton exponent is one, and blue otherwise. Write $p$ for the
red count and $s(S)$ for the number of reds in $S$.

**Theorem.** Suppose that on each inclusion edge $J\subset S$
with $|S|=|J|+1\le3$ we have
$$
             h(S)-h(J)\not\equiv2\pmod3.
$$
Then $p=5$ and $h(S)\equiv s(S)\pmod6$ on every input.

This excludes a single slope residue. At a triple, the increments
$-2,0,1,3$ remain available. The hypothesis does not prescribe the
parity of every monochromatic pair or of every triple. Section 5 gives
an extension to unequal caps.

## 1. A one-sided version and two identities

The [reflection and neighbor laws](../frontier/balanced.md#reflection)
give $p\equiv5\pmod3$, and the number of flips changing parity at
every input is five modulo three. For a set of size $m$ with exponent
$x$ and $o$ odd immediate predecessors,
$$
 y=h(X\setminus S)\equiv x+5-2r\pmod6,
 \qquad r=\begin{cases}o& x\text{ even},\\m-o& x\text{ odd}.\end{cases}
$$
Here $r$ counts parity-changing deletions. Exchange $F,G$ if $p=8$,
so $p=2$ or $5$. This preserves the slope test since increments become
one minus their old values. We prove the conclusion under these weaker
conditions after orientation, using letters for the colors.

* Every RB pair has exponent one and every BB pair has exponent zero
  or one. If $p=2$ the RR pair has exponent two.
* Every mixed triple has exponent one or two. An RBB triple over a
  BB pair of exponent zero has exponent one.
* A BBB triple with an odd pair has exponent one or two.
* If $p=2$ and all BB pairs have exponent zero, some blue belongs to
  at most two BBB triples of exponent two.

In particular no check on RRR triples is needed. At $p=5$ there is
no separate check on RR pairs either. To deduce these conditions from
the slope test, compare each pair with its singletons. At $p=2$ the
RR pair must be even by the neighbor law at a red singleton, so has
exponent two. An odd pair forces each triple over it to have exponent
one or two. A pair of exponent zero excludes exponent two above it.

Let $P=F+F^c$ and $Q=G+G^c$, where the superscript denotes evaluation
at the complement. Both are symmetric quartics modulo 63 since their
degree-five terms cancel. Write $\delta=(\delta P,\delta Q)$ for the
difference of the raw values from the baseline
$$
 (H(s),H(m-s)),\quad H(i)=2^i+2^{5-i}\qquad(0\le m\le3).
$$
These differences vanish through singletons. Write $U$ for the sum of
the pair differences, and $U_v,T_v$ for the sums of pair and triple
differences through $v$. The [singleton coefficient identity](parity23.md#1-incidences-at-singletons)
gives
$$
                   T_v=4U_v+U-C_v\pmod{63}. \tag{1}
$$
Indeed the identity is $6c_v+3\sum c_{vi}+\sum c_{vij}=0$ on
membership coefficients, with unordered indices. A pair through $v$
is subtracted eight times in the triple coefficients and any other
pair once. A color class of size $a$ contributes
$-90+27(a-1)-3\binom{a-1}{2}$ at its vertices in its own component,
from the first three differences $-15,9,-3$ of $H$. Thus $C_v=0$
except at a blue vertex when $p=2$, where $C_v=(0,36)$.

The following values are immediate by subtracting the baseline from
$$
     (2^x+2^y,\ 2^{m-x}+2^{10-m-y})
$$
with exponents reduced modulo six.

* An incorrect BB pair contributes $(-27,-9)$ and an incorrect RR
  pair $(-9,-27)$, irrespective of the choice of wrong exponent.
* For a mixed triple the sum of the two differences is zero when
  $o=2$, and $-21$ when $o=3$. For an RRB triple the individual
  differences in order of increasing exponent $1,2$ are
  $(6,-6),(0,0)$ when $o=2$, and $(-9,-12),(-6,-15)$ when $o=3$.
* For a BBB triple of exponent one or two, the sum of the differences
  for $o=0,1,2,3$ is respectively $-36,-3,-15,-36$. At $o=0$ the
  individual differences for $x=0,1,2,3$ are
  $(0,0),(-30,-6),(-27,-9),(-21,21)$. For RRR at $o=0$, reverse the
  order and swap the components.

## 2. The odd pure pairs

On each color form the graph of pairs of exponent one. Each vertex
has degree divisible by three, by the singleton neighbor law since RB
pairs are exact. Let $E,D$ count the edges on the blues and reds,
respectively. For reds the graph omits any further wrong pairs of
exponent zero.

**Two reds.** Here $D=0$. Summing the two components of (1) at a red
gives $-21E=-36E$ modulo 63. Thus $E=0$ or $21$ since the eight
blue degrees are at most six. At $E=21$ either seven vertices have
degree six and one is isolated, or six have degree six and two have
degree three. In the first case the graph is a seven-clique plus an
isolate. In the second the high vertices form a six-clique and are
partitioned into the two low neighborhoods, since each high vertex
needs a low neighbor and the low degrees sum to six.

Through a high vertex the numbers of BBB triples with $o=0,1,2,3$
are $(0,6,0,15)$ and $(0,3,6,12)$ respectively. All have middle
exponents by hypothesis. For these counts $a_j$, summing components
of (1) requires
$$
 -3a_1-15a_2-36a_3-21\cdot12
     =-36(4\cdot6+21)-36\pmod{63}.
$$
The two sides differ modulo seven in both cases. Thus $E=0$. Now
every RBB is exact, and every RRB is exact by the neighbor law at an
RB pair, since only one extension there could be wrong. At the blue
vertex from the last hypothesis let $u,v,w$ count the BBB triples
of exponent $1,2,3$. Equation (1) gives
$$
    -36(u+v)\equiv-36,\qquad -30u-27v-21w\equiv0\pmod{63}.
$$
Modulo seven these force $u+v=1$ and $v=2u$, hence $v=3$, contrary to
$v\le2$.

**Five reds.** Each graph is empty or a four-clique with one isolate,
since nonzero degrees are three. Suppose the blue graph is nonempty.
Compare an active blue and the isolate. At the first there are three
BBB triples with $o=1$ and three with $o=3$. At the second all six
have $o=1$. The RRB sums of components contribute $-21D$ to each.
For the RBB triples the active vertex has fifteen contributions of
$-21$ and the isolate has none. Thus the two-component sum of (1)
at the active vertex minus that at the isolate requires
$$
    -3\cdot3-36\cdot3-21\cdot15+3\cdot6=-36\cdot4\cdot3\pmod{63},
$$
impossible even modulo seven. So $E=0$, all BB pairs are exact and
all RBB triples are exact.

## 3. Correcting the other color

Let $R$ count all wrong RR pairs including those of exponent zero.
For each blue $i$ form a graph on the reds by marking a pair if its
RRB triple with $i$ has exponent one. Each degree is divisible by
three by comparison with the standard split at an RB pair. Thus this
graph too is empty or a four-clique. Let $e$ be its edge count and
$j$ the size of its intersection with the graph of odd red pairs.

At a BB pair, all three BBB extensions have the same parity by the
neighbor law, since the five RBB extensions are exact. This makes
all BBB triples have common parity by connectivity under one-point
exchanges. Let $n_i$ count the BBB triples through $i$ of exponent
one or two. Summing components in (1) gives
$$
                    -36n_i-21D=-36R\pmod{63}.
$$
Hence $n_i\equiv R\pmod7$, so these numbers in $[0,6]$ are a common
$n$. Since $3\mid5n$, we have $n=0,3,6$. The first component of
(1), by the RRB table, gives
$$
 f-6D+6e-9j=-9R,\qquad
 f=\begin{cases}
 -27n & \text{common parity even},\\
 -30n-21(6-n) & \text{common parity odd}.
 \end{cases}
$$
Modulo seven the expression $-6D+6e-9j$ takes the values $0,6,1,1,2$
on the possible triples $(D,e,j)$ in order
$(0,0,0),(6,0,0),(0,6,0),(6,6,3),(6,6,6)$.
It must equal zero in the odd case, and $18n$ in the even case.
As $18\cdot3,18\cdot6$ reduce to $5,3$, we obtain $D=e=0$ for every
blue, and $n=0$ in the even case. Thus all mixed triples are exact
and all pairs have correct parity.

If the BBB parity is odd we use Section 4 directly. Otherwise every
BBB triple is exact and $R\equiv0\pmod7$. The RRR triples also have
common parity, by the same neighbor argument. If their parity is
correct, [the parity theorem](parity23.md) finishes. If all are
even, at a red vertex let $t$ count its RRR triples of exponent two,
and $w$ its wrong RR pairs. By the sum and first component of (1),
$$
 t\equiv4w+R,\qquad 21\cdot6-27t\equiv-9(4w+R)\pmod7.
$$
This forces $t=0$ and $w=0$ using $t\le6$ and $w\le4$.
Exchanging the factors leaves the situation of Section 4 with all
BBB exponents three.

## 4. All ten pure blue triples odd

Fix one red and the five blues. The pairs and mixed triples in this
six-set are exact. There are $u=5n/3$ pure triples of exponent one,
and the remaining $10-u$ have exponent three. Every triple is odd.
Thus each four-set has $o=4$ in reflection, so its exponent alone
determines the four values $(F,G,P,Q)$.

Write $L_k(W)$ for the sum of $W$ on the $k$-sets in the six-set.
For $W=F,G$ the vanishing sixth coefficient gives
$$
       L_6=L_5-L_4+L_3-L_2+L_1-L_0.
$$
For $W=P,Q$ degree at most four gives
$$
       L_6=L_4-2L_3+3L_2-4L_1+5L_0
$$
by interpolation. All these equations are modulo 63.

The [checker](slopes.py) tries a sorted list of fifteen four-set
exponents from $0,\ldots,4$ and a sorted list of six five-set
exponents from $0,\ldots,5$, and the six-set exponent modulo six.
It joins the lists on the four equations above. The six-set
complement exponent from reflection must be at most four. The
sums through rank three are fixed by $u$, and the rank-five sums
needed here are only those for $F,G$.

For the pure blue five-set and for each of the other five-sets,
try all lists of five four-set exponents inside it. Test, for
$W=P,Q$ on this five-set,
$$
       L_5=L_4-L_3+L_2-L_1+L_0\pmod{63},
$$
now using the count of odd fours to evaluate reflection at rank
five. Each mixed five-set contains $u-n=2u/5$ pure blue triples
of exponent one, since precisely $n$ are lost on deleting a blue.
Allow any choice of which exponent in the six-entry list belongs
to the pure five-set. The six chosen rows of five four-sets must
use each entry in the fifteen-entry list twice, since each four-set
has two extensions. This necessary test suffices to reject all rows
without using their full incidence pattern.

| $u$ | Six-set candidates | Survive the row test |
|---:|---:|---:|
| 0 | 43 | 0 |
| 5 | 53 | 0 |
| 10 | 56 | 0 |

Run **python -B slopes.py** using Python 3.10 or later. This finishes
the one-sided version and the theorem.

## 5. Unequal caps

Let $|X|=5+b$ with $b\ge0$, and change the degree cap on $G$ to $b$.
A coordinate is essential modulo $M$ if at some input flipping it
changes $F$ modulo $M$. The same conclusion holds in either case below.

1. At most ten coordinates are essential modulo 63 and the slope test
   holds.
2. At most ten coordinates are essential modulo seven, and on the
   tested edges all increments are zero or one as integers.

Pad to at least ten coordinates with dummy blues if needed, multiplying
$G$ by their factors $1+z_v$ in membership variables. Choose ten
coordinates $Y$ containing all the essential ones for the respective
modulus. In particular they include all reds. Modulo that modulus,
$G=G_Y\prod_{v\notin Y}(1+z_v)$, where $G_Y$ denotes restriction
with all outside bits zero. Extracting the coefficient of the product
of all outside variables gives degree at most five for $G_Y$. In
case 1 the theorem applies on $Y$ and the conclusion extends immediately
by independence outside $Y$.

In case 2, each tested edge adding an outside coordinate has
increment zero since it is divisible by three. Consequently at a
singleton or pair in $Y$ the full neighbor law still holds within
$Y$. For $S\subseteq Y$ through size three the full reflection
formula gives the exponent on $Y\setminus S$ modulo three because
outside bits do not affect $F$ modulo seven. This suffices for
the raw tables modulo seven for $F_Y+F_Y^c$ and $G_Y+G_Y^c$,
using complements within $Y$. We can also exchange the two factors
on $Y$ in these computations. The parity-changing deletion count
becomes $m-r$ and the complementary exponent becomes $10-m-y$
modulo three, satisfying the same reflection identity.

Thus the argument of Section 2 runs entirely modulo seven. In the
two-red case $7\mid E$ and $3\mid E$ by the vertex degrees, so the
same alternatives apply. The last blue-vertex hypothesis holds
because no pure blue triple can reach exponent two over an exact
BB pair. In the five-red case apply the graph elimination in both
orientations. This makes all pairs exact. The increments now force
all mixed triples to be exact. For each blue vertex the sum of (1)
modulo seven gives $n_i=0$ since $D=R=0$ and $n_i\le6$. No pure
blue triple can have exponent three either. Exchanging the factors
proves the pure red assertion. Thus every triple in $Y$ is exact,
and those outside follow by deletion of outside bits with zero
increments. The [triple test](through3.md) now applies on the
whole ground set.
