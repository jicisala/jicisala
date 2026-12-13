# A finite reduction in degree five modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Suppose $|X|=5+b$, $b\ge0$, and $0\le h(S)\le |S|$ is integral on
subsets of $X$. Write $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$.
Assume multilinear degrees at most $5,b$ for $F,G$ modulo 63.
A bit is essential for a table modulo a modulus if some flip changes
the residue. Call the bits inessential for $F$ modulo seven **passive**.

**Theorem.** At most 206 passive bits are essential for $F$ modulo 63.
In particular the quintic classification modulo 63 reduces to finitely
many dimensions. With $R_j(u)$ the Ramsey number for a monochromatic
$u$-set in a six-coloring of the $j$-subsets, put
$$
 m=R_1(R_2(R_3(R_4(R_5(28))))),\qquad N=16(m-1)+206.
$$
A counterexample to a fixed five-bit split modulo 63 would already
exist in some dimension between five and $N$. This very large bound
does not itself settle the classification.

## 1. Sign constraints

Write $P$ for the passive bits, $t=(-1)^h$, $k(S)=|S|$ and let
$r(S)$ count the deletions from $S$ changing $t$. We first recall why
$$
 h(\bar S)\equiv h(S)+5-2r(S)\pmod3,                     \tag{1}
$$
where $\bar S=X\setminus S$. Use Walsh characters
$\chi_I(S)=(-1)^{|I\cap S|}$, a basis modulo three and nine since
$2^{|X|}$ is a unit. The level is $|I|$. Since
$x_i=(1-\chi_{\{i\}})/2$, $F$ uses levels at most five, while
$H=(-1)^kG$ uses levels at least five. Both equal $t$ modulo three.
Thus $t$ modulo three is pure level five, and $t(\bar S)=-t(S)$
holds exactly. The sum over neighbors acts on this level by
$|X|-10$. Consequently the number $d(S)$ of all sign-changing flips
is five modulo three. In particular, there exists a doubled
singleton $y$, meaning $h(\{y\})=1$, since $d(\varnothing)$ is two
modulo three.

Let $\Pi$ project onto levels zero, two and four. Then $\Pi t=0$
exactly and $F(S)+F(\bar S)=2\Pi(F+H)(S)$ modulo nine. Substituting
$F\equiv t(1-3h)$ and $H\equiv t(1-3(k-h))$ modulo nine and dividing
by $-3$ gives, modulo three,
$$
 t(S)(h(S)-h(\bar S))
 =2\Pi(kt)(S)
 =-\sum_i\chi_{\{i\}}(S)
          \frac{t(S)-t(S\mathbin{\triangle}\{i\})}{2}
 =t(S)(2r(S)-d(S)).
$$
Here $2k=|X|-\sum_i\chi_{\{i\}}$, and multiplying by $\chi_{\{i\}}$
lowers level five exactly on indices containing $i$. This proves (1).

Flipping a passive bit preserves the exponent modulo three, since
two has order three modulo seven. By (1), it also preserves $r$
modulo three. For a set $Z$ of passive bits and a fixed
$U\subseteq X\setminus Z$, define a Boolean function on $Z$ by
$$
 t(U\cup T)=t(U)(1-2B_U(T)).
$$
Since $2^3\equiv-1\pmod9$, we also have
$$
 F(U\cup T)\equiv F(U)(1-2B_U(T))\pmod9.                 \tag{2}
$$
Use the operator
$$
 (Ef)(T)=\sum_{i\in T}(f(T)-f(T\setminus\{i\})).
$$
On a monomial $x_I$ it acts by multiplication by $|I|$. Summing sign
differences over all deletions from $U\cup T$ gives $2r(U\cup T)$
times its sign. Separating the deletions in $U$, using
$r(U\cup T)\equiv r(U)$ and canceling constants gives
$$
 E B_U=(2r(U)-|U|)B_U+
 \sum_{i\in U}\frac{t(U\setminus\{i\})}{t(U)}B_{U\setminus\{i\}}
 \quad\text{modulo three}.                               \tag{3}
$$
We omit braces for singleton and pair subscripts.

Take $Z=P$ and write $D=B_\varnothing$. By (2) it has degree at
most five modulo nine. By (3) $ED=0$ modulo three, so only degrees
divisible by three survive there. Since $D(\varnothing)=0$,
$$
 D(T)\equiv\#\{I\subseteq T: |I|=3,\ D(I)=1\}\pmod3.      \tag{4}
$$
Call these triples marked. Every induced count is zero or one
modulo three. In particular a four-set cannot have exactly two marks.

For a doubled singleton $y$ let $V=B_y$ on $P$. Equations (2) and
(3) give
$$
 EV=V-D\pmod3,\qquad \deg(2V-D)\le4\pmod9.                \tag{5}
$$
The degree assertion uses the first difference in $y$ of $F$.
The function $V$ vanishes through size two, because $h(\{y\}\cup T)$
is one modulo three and is at most three there. On each triple it
equals $D$, by (5).

## 2. A restriction on stars

Here and below we may shrink $Z$ and use (2) and (3) on the
smaller cube. Suppose $L\subseteq P$ has at least five points and
$D$ vanishes on all its subsets. Suppose $x\notin L$ is an
undoubled singleton, $h(\{x\})=0$. We claim that on $Z=L$ we cannot
have
$$
 B_x(T)\equiv\binom{|T|}{2}\pmod3 \qquad(T\subseteq L).
                                                               \tag{6}
$$
It suffices to take five points of $L$. Write $A=B_x$, $g=B_y$
and $f=B_{xy}$ there, choosing a doubled singleton $y$. By (5)
$g$ vanishes through size three and has degree at most four modulo
nine. It is therefore the sum modulo nine of its marked four-set
monomials, where a four-set is marked for $g$ if $g=1$ there.
At most one such monomial can occur, even on a larger $L$. Indeed,
take two distinct such four-sets minimizing the size $u$ of their
union. Any two marked four-sets within that union have the same
union, so their complements there are pairwise disjoint. Their
number is between two and $\lfloor u/(u-4)\rfloor\le5$,
contradicting the Boolean value of $g$ on the union.

The sign-changing deletion count at $xy$ is one. This remains
one modulo three when adding passive points. On adding one point,
the two deletions in $xy$ still give opposite predecessor signs, so
the sign stays unchanged. On adding two points, both predecessor
signs from deleting in $xy$ are negative, by (6) and $g=0$.
A negative current sign would give either zero or two changes, so
the sign is positive and all four deletions change it. This forces
$t(xy)=-1$, whence $h(xy)=1$. Thus $f$ vanishes on singletons and
is one on pairs.

Taking the mixed difference in $x,y$ in (2) shows that
$K=2f-2g-A$ has degree at most three modulo nine. Its coefficients
through size one vanish, those at pairs equal one, and those at
triples $T$ equal $2f(T)-3$, since $A(T)=0$ at size three.
On a four-set $W$ it follows that
$$
 2f(W)-2g(W)\equiv 2\sum_{T\subset W,\ |T|=3} f(T)-6\pmod9 .
$$
Both sides are even integers, with difference at most eight in
magnitude, so they are equal. The sum on the right before doubling
is at least three except possibly for the one four-set with $g=1$,
where it is at least two. Thus the sum of $f$ over the ten triples
in $L$ is at least seven, by counting each twice. Evaluating on
the five-set gives
$$
 2f(L)-2g(L)-1\equiv 2\sum_{T\subset L,\ |T|=3} f(T)-20\pmod9.
$$
The left side is in $\{-3,-1,1\}$ and the right side is in
$\{-6,-4,-2,0\}$. This contradiction proves the claim.

## 3. At most six vertices in the marked triples

A four-set is complete if all its triples are marked. Two complete
four-sets cannot share a triple. Otherwise their union $W$ has
seven forced marks, and the number $j$ of further marks is at least
two. Indeed, a further mark uses both points outside the shared
triple and one point of that triple. For each pair of points in
the shared triple, at least one must be used, since a four-set
cannot have exactly two marks. If $j=2$ then $W$ has nine marks and
three complete four-sets. If $j=3$ it has ten marks and five complete
four-sets. The remaining four-sets in the first case have three
marks each. Thus, writing $u$ for the number of marks in $W$ and
$v$ for the sum of $D$ over its four-sets, we have
$(u,v,D(W))=(9,3,0)$ or $(10,5,1)$. Let $w$ be the sum of $V$ over
those four-sets. Equation (5), using $V=D$ on triples, gives
$$
 2(V(W)-w)\equiv D(W)-v-u\pmod9.
$$
This makes $V(W)-w$ equal to three or two modulo nine, respectively,
impossible in the interval $[-5,1]$.

For clarity, fix any marked triple $T$. An outside vertex $z$ has
zero, two or three marked triples formed with two vertices of $T$.
In the two case the marked pairs in $T$ share one vertex, called
the center for $z$. For two outside vertices $z,w$, put
$m_i=\mathbf1_{\{i,z,w\}\text{ marked}}$ for $i\in T$. We use
the following consequences of (4).

* If $z$ has zero marked pairs, all $m_i$ vanish unless $w$ has
  three marked pairs, in which case the $m_i$ are all equal.
  Indeed, on a pair $ij$ in $T$ marked for $w$ the exclusion of
  exactly two marks forces $m_i=m_j$. On any other pair it gives
  $m_i+m_j\le1$. When $w$ also has zero marked pairs, even a single
  nonzero $m_i$ would give a forbidden total of two on the five-set.
* If both vertices have two marked pairs, their centers coincide,
  say at $c$, and $m_c=1$. For distinct centers there are two
  pairs marked for just one outside vertex, forcing all $m_i$
  equal. The common marked pair then forces all to be one, giving
  a forbidden total of eight. For equal centers the pair avoiding
  $c$ has sum at most one and each pair containing $c$ has sum
  at least one, as required.

We deduce that, if there are any marks, their union has one vertex
$c$ such that all triples containing $c$ within the union are marked.

First suppose there is no complete four-set. Relative to $T$,
all outside vertices with two marked pairs have a common center
$c$ by the preceding rules. If there are none, take any $c\in T$.
Call the other outside vertices unused. No mark with an unused
vertex can meet $T$, by the first rule. Nor can a mark with an
unused vertex $z$ lie entirely outside $T$. If another vertex $w$
of such a mark has two marked pairs in $T$, use as reference triple
$w$ and one of those pairs. The vertex $z$ has zero marked pairs
in this new reference triple. The first rule would force every
vertex of the reference triple to form a mark with $z$ and the
third outside vertex, contradicting the conclusion on $T$. If all
three vertices are unused, their union with $T$ would have exactly
two marks. The rules now give the assertion about $c$.

Next suppose there is a complete four-set $Q$. For every outside
vertex $z$, the graph on $Q$ of pairs marked with $z$ has zero or
two edges in every triangle. Three would contradict the prohibition
on two complete four-sets sharing a triple. The graph is a cut. Fix a vertex, and partition the others by adjacency to that vertex.
The triangle condition gives the edge between any two others
exactly when their adjacency bits differ. A cut of size four is
impossible since $Q\cup\{z\}$ would then have eight marks. Thus this
graph is empty or a three-edge star. All stars have the same center
$c$ by the second rule applied to a triple of $Q$ containing both
proposed centers. If there are no stars take any $c\in Q$.
An outside vertex with empty graph is again unused. No mark
containing it can meet $Q$, by the first rule on triples in $Q$.
The preceding argument with a reference triple through any outside
vertex with a star also excludes a mark entirely outside $Q$ that
contains an unused vertex. In the case of three unused vertices,
adjoin any triple of $Q$ to obtain the same contradiction as before.
Finally, the second rule applied within $Q$ shows that $c$ forms a
mark with every two outside vertices having stars. This proves the
assertion in both cases.

Among the vertices of the union other than $c$, there is at most
one marked triple. Two sharing a pair would give complete four-sets
sharing a triple upon adjoining $c$. Two sharing one point would be
the only marks in their five-set, since three triples with pairwise
intersections of size at most one cover at least six points.
Disjoint triples are then impossible by the same count on their
six-set. Delete one vertex of the exceptional triple if present.
The remaining vertices other than $c$ have no internal marks, and
every pair of them forms a mark with $c$. By (4) this would give
(6) with $x=c$ if at least five such vertices remained.
Consequently the union $E_0$ of the marked triples has size at most
six. In particular $D=0$ on the whole cube on $Z=P\setminus E_0$.

## 4. The quartic coefficients on the remaining passive bits

Use $Z=P\setminus E_0$ as the varying set from now on. By (2),
$F$ is constant modulo nine on this cube. For each $x\notin Z$,
the indicator $B_x$ has degree at most four modulo nine, by taking
the first difference of $F$. For a doubled singleton $x$, the proof
in Section 2 gives either $B_x=0$ or one four-set monomial.

For an undoubled singleton $x$, equation (3) gives
$E B_x=-B_x$ modulo three. Thus only quadratic coefficients can
occur modulo three, and $B_x$ equals the number of edges induced
in a graph modulo three. Here a pair is an edge just when $B_x=1$
on it. The exclusion of exactly two edges on three points makes
every connected component a clique. Two nontrivial components are
impossible by taking an edge in each. By Section 2 the sole nontrivial
clique, if present, has size at most four. A clique of size four
gives a unique nonzero quartic coefficient in $B_x$, namely six
modulo nine, because the values on its pairs, triples and full set
are one, zero and zero respectively.

We show that within each singleton type, all nonzero quartic
coefficients use the same four-set. Write $x,z$ for two distinct
singletons of the same type with nonzero quartic terms, $C,D'$
for their respective four-sets, $W=B_{xz}$ and $q=h(\{x,z\})$.
Taking the mixed difference in $x,z$ in (2) gives
$$
 \deg(2^q W-2^{h(\{x\})}B_x-2^{h(\{z\})}B_z)\le3\pmod9.   \tag{7}
$$

**Doubled singletons.** Suppose $C\ne D'$. For $q=1$, (3) gives
$EW=W+B_x+B_z$ modulo three. Comparison at $C$ is impossible
since four equals one modulo three. For even $q$, (3) gives
$EW=2W-B_x-B_z$ modulo three. Thus on $C$ through size three,
$W$ is the edge count of a graph modulo three. As before, it has
at most one nontrivial component, a clique. If this clique has
size four, the quartic coefficient at $C$ of $W$ is $W(C)+6$.
For a smaller clique or no edges it is the difference between
$W(C)$ and the Boolean value of the clique edge count modulo three,
since that Boolean function depends on fewer than four bits.
For $q=0$ these possibilities exclude the required coefficient two
from (7). For $q=2$, $W$ vanishes on pairs since changing the
exponent from two by three is impossible within $[0,4]$.
The coefficient is then zero or one, excluding $2/4$ modulo nine
as required by (7).

**Undoubled singletons.** Suppose again $C\ne D'$. For $q=1$,
(3) gives $EW=2W-B_x-B_z$ modulo three. Compare a pair within
$C$ in this identity. Its quadratic coefficient in $B_x+B_z$
is one or two, a contradiction. For even $q$, (3) gives
$$
 (|T|-1)W(T)=\sum_{i\in T} W(T\setminus\{i\})+B_x(T)+B_z(T)
 \pmod3.                                                  \tag{8}
$$
On a pair contained in exactly one clique, (8) forces the two
singleton values of $W$ to agree, since unequal values would
give two modulo three. On a pair in $C\cap D'$ they cannot both
be zero. On a pair across $C\setminus D'$ and $D'\setminus C$
they cannot both be one.

If $C\cap D'$ is nonempty, all singleton values on the union are
equal by the first rule, using pairs between the intersection and
either difference. Thus they all vanish by the third rule, and
the second rule gives $|C\cap D'|\le1$. If the cliques are disjoint,
the singleton values are constant within each, with at most one
clique having value one. A vertex of value one and two vertices
of value zero in the other clique would give three pairs of value
one by (8). Applying (8) to that triple then gives $2W=1$ modulo
three, impossible. Hence all singleton values on the union vanish
in this case as well.

Choose two vertices in each difference. On these four points
the only pairs with $W=1$ are the two within-clique pairs.
Every triple has $W=1$ by (8), since the sum of its pair values
is one and exactly one of $B_x,B_z$ is one there. Neither
$B_x$ nor $B_z$ has a quartic coefficient on these four points,
so (7) makes the quartic coefficient of $W$ zero modulo nine.
Its value on the four-set must then be $4-2=2$ modulo nine,
a contradiction.

For an independent finite check of this last case, run
[cliques.py](cliques.py). For overlaps zero through three it enumerates
all 256, 128, 64 and 32 possible singleton patterns respectively.
It computes the pair and triple entries from (8), then checks (7)
on four-sets other than the cliques. None survives.

## 5. Counting the remaining essential bits

Remove from $Z$ the at most eight vertices in the at most two
four-sets of Section 4, leaving $Z'$. For any assignment outside
$Z'$, the restriction of $F$ to $Z'$ has degree at most three
modulo nine. Indeed, no pure quintic term on $Z$ is present, and
the coefficient of any quartic term on $Z$ is an affine function
of the fixed bits outside $Z$. It is determined by its values at
the empty and singleton assignments, which vanish for all the
surviving quartets. This also handles fixed bits of $Z\setminus Z'$,
since a term using these and four surviving bits would be a pure
quintic term on $Z$.

By (2) the Boolean sign indicator on each resulting slice has
degree at most three modulo nine. Its fourth differences on all
four-faces are integers of magnitude at most eight divisible by
nine, hence zero. Thus it has real degree at most three.

A nonzero multilinear polynomial of degree at most $d$ over any
nontrivial ring on a Boolean cube is nonzero on at least a fraction
$2^{-d}$ of all inputs. Fixing arbitrarily the variables outside a
nonzero monomial of highest degree preserves its coefficient. At
least one assignment on that monomial must then give a nonzero
value. In particular each essential bit of a Boolean function of real
degree at most three changes the function with probability at least
$1/4$, by its first difference. The sum of these probabilities is
at most three. In fact for the sign $s$ of the Boolean function,
real Walsh orthogonality gives the sum as
$\sum_I |I|\widehat s(I)^2\le3\sum_I\widehat s(I)^2=3$.
There are at most twelve essential bits on each slice.

The six powers of two modulo 63 have distinct residues modulo nine.
Thus each globally essential bit of $Z'$ changes $F$ modulo nine
on at least a fraction $1/16$ of all assignments by applying the
monomial argument to its degree-four first difference. It is
essential on at least that fraction of slices. Consequently there
are at most $16\cdot12=192$ globally essential bits in $Z'$.
Including the six and eight set aside earlier gives the bound 206.

## 6. A finite dimension bound

The same monomial argument modulo seven shows that each bit essential
modulo seven changes $F$ with probability at least $1/16$. If more
than $16(m-1)$ bits are essential modulo seven, some input $U$ has
at least $m$ such flips. On $m$ of them define $Q(J)=F(U\triangle J)$.
Its degree is at most five modulo 63 because complementing and
fixing input bits preserve the cap. Color each $j$-subset by its
residue under $Q$ modulo 63, one of six colors. By the definition of
$m$, the finite Ramsey theorem applied successively for
$j=1,2,3,4,5$ gives 28 bits on which each coloring is constant.
By inclusion–exclusion the coefficients at sets of each size
through five are the same. Thus on these bits,
$$
 Q(J)\equiv\sum_{j=0}^5 c_j\binom{|J|}{j}\pmod{63}.
$$
The values at sizes 28 and one coincide modulo nine, since
$9\mid\binom{27}{j}$ for $1\le j\le5$ and Pascal's identity applies.
They coincide modulo seven as well because the six powers are
distinguished modulo nine. But the values at sizes 28 and zero
coincide modulo seven by $7\mid\binom{28}{j}$ for $1\le j\le5$.
This contradicts the choice of the flips.

Finally delete the set $T$ of all bits inessential modulo 63, writing
$F',G'$ for the restricted tables with these bits set to zero.
Modulo 63, $F=F'$ and $G=G'\prod_{i\in T}(1+x_i)$ by the product
identity and the invertibility of $F$. Extracting the product of
all deleted variables yields $\deg G'\le b-|T|$. In particular
$|T|\le b$ because $G'(\varnothing)=1$. The original size bounds
hold on the restricted exponent. A five-bit split for the reduced
tables lifts by sending every deleted bit to $G$. This proves the
finite reduction.

## 7. When the split holds modulo seven

**Corollary.** If $F(S)\equiv2^{|A\cap S|}\pmod7$ for a fixed
five-set $A$, the same split holds modulo 63. In particular the
quintic classification holds whenever at most six bits are essential
for $F$ modulo seven.

Write $P=X\setminus A$, which is exactly the passive set in this
case. For $U\subseteq A$, $T\subseteq P$,
$$
 h(U\cup T)\equiv |U|\pmod3.
$$
If $|U|,|T|\le2$ then this equality holds over the integers by the
size bound. At a pair in $P$, flipping any of the five $A$ bits
changes $t$, and deleting either point of the pair does not.
Thus the number of marked triples containing the pair must be
divisible by three, since $d$ equals five modulo three. By Section 3,
if there were any marks, taking a pair of vertices other than the
center in their union would give a count of one or two. Hence
$t(T)=1$ on $P$ by (4).

Consider $\sigma=t\chi_A$ modulo three. Its Walsh indices use
equally many $A$ and $P$ bits, because $t$ is pure level five.
Call that common number $j$. By reflection (1),
$r(U\cup T)\equiv |U|\pmod3$. Separating deletions in the two parts
in the identity $Et=2rt$ on the full cube, and canceling $\chi_A$,
gives
$$
 E_A\sigma=E_P\sigma\pmod3,
$$
where the operators sum the differences only in their respective
parts. Indeed, deleting an $A$ bit reverses $\chi_A$, so its part in
$Et$ equals $\chi_A(2|U|\sigma-E_A\sigma)$.

On a character indexed by $I\subseteq A$ in the first part,
$E_A\chi_I=|I|\chi_I-\sum_{i\in I}\chi_{I\setminus\{i\}}$.
The diagonal terms cancel by balance. The lower terms on the two
sides have disjoint indices, of respective sizes $(j-1,j)$ and
$(j,j-1)$. Consequently, for every fixed $P$ frequency of size
$j>0$, the coefficients $c_I$ at its $A$ frequencies satisfy
$$
 \sum_{I\supset J,\ |I|=j} c_I=0\quad (J\subseteq A,\ |J|=j-1).
$$
For $j=5$ this forces zero. For $j=4$ every two coefficients sum
to zero, again forcing zero. For $j=3$ put
$w_{uv}=c_{A\setminus\{u,v\}}$. Every triangle of $w$ has zero sum.
For fixed $p,q\in A$ distinct, the three differences
$w_{ip}-w_{iq}$ on the remaining vertices have pairwise sums zero,
by subtracting triangle equations. Thus the three differences vanish
and all $w_{uv}$ are equal. Evaluating $\sigma$ at the empty $A$
input gives the constant one on $P$, so the sum of the ten
coefficients for this $P$ frequency must be zero. Since ten is
nonzero modulo three, each coefficient is zero.

It follows that $\sigma$ modulo three has degree at most two in
each part separately. The inputs with at most two elements in each
part determine all its coefficients by inclusion–exclusion.
There $\sigma=1$, hence $\sigma=1$ everywhere even as a sign.
Parity together with the exponent modulo three proves the split
modulo six in exponents, as claimed.

Finally delete all passive bits working modulo seven, as in Section 6.
The remaining size $m'$ is at least five, and the reduced $G$ has
degree at most $m'-5$. For $m'=5$ it is constant one, giving the
hypothesis of the corollary. For $m'=6$ it is affine and cannot be
constant, since the reduced $F$ has degree at most five. An affine
table with values in $\{1,2,4\}$ modulo seven depends on at most one
bit, because the six ordered nonzero differences are distinct and
a nonzero slope therefore fixes both endpoint values independently
of all the other bits. Here the table must be $1+x_i$ by the
empty and singleton conditions. But then $F$ modulo seven ignores
bit $i$, contradicting the choice of the remaining bits.
