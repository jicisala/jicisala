# From triple and quartet parity to two possible sign patterns

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

Let $X=A\sqcup B$ have five red coordinates in $A$ and $b\ge5$
blue coordinates in $B$. Suppose $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$ are positive integers of multilinear degrees
at most $5,b$ respectively, and $h(\{i\})=[i\in A]$.
For $S=R\sqcup Y$ with $R\subseteq A$, $Y\subseteq B$, write
$r=|R|$, $s=|Y|$, $k=r+s$. Call the input active if
$h(S)\not\equiv r\pmod2$.

**Reduction.** Suppose no triples or four-sets are active. Either
there is no active input, or the following description applies.

* There is a distinguished red $z$. An active input selects exactly
  two of the other four reds.
* When $z$ is absent and two other reds are present, the activity
  indicator equals the number of triples in $Y$ belonging to a
  particular family $\mathcal T$, reduced modulo three. When $z$
  is present use $B\setminus Y$ in place of $Y$.
* There are two options for $\mathcal T$. It can consist of the
  six triples containing a fixed vertex among five specified blues.
  Alternatively it consists of the eighteen triples among six
  specified blues other than two disjoint triples.

No parity hypothesis on five-sets is used. The only finite search
is a classification of weighted triples on at most nine vertices,
verified in [quintic.cpp](quintic.cpp).

## From signs to polynomials modulo seven

Let $\chi_A(S)=(-1)^r$ and $e(S)=(-1)^{h(S)}-\chi_A(S)$ over
$\mathbf F_3$. On an active input $e(S)=\chi_A(S)$, and elsewhere
it vanishes. By the [reflection lemma](../general/README.md#1-proof-of-the-reflection-lemma)
and its proof, $e$ has Walsh support on level five modulo three,
so its cube neighbor sum is $(|X|-10)e$. Also an input and its
complement have the same activity.

At each triple, the three pair errors sum to zero because all
four-set errors vanish. Comparing triples made by adding one of
two vertices $i,j$ to the same pair shows that the quantities
$e(\{i,v\})-e(\{j,v\})$ sum to zero for every two distinct
$v$ outside $i,j$. With at least three available vertices and
two invertible, all these differences vanish. Thus all pair errors
coincide, and the opposite signs allowed on red-red and red-blue
pairs force zero.

Now $e$ vanishes through size four and has degree at most five.
It is therefore the sum of its five-set values on every input.
Write $\alpha(S)=\chi_A(S)e(S)$ for the activity indicator.
If $a,c$ count the red and blue deletions giving active predecessors
respectively, then

$$
 c-a\equiv (k-5)\alpha(S)\pmod3.
$$

Indeed $\sum_{i\in S}e(S\setminus\{i\})=(k-5)e(S)$ since each
five-set survives $k-5$ deletions. Multiplying by $\chi_A(S)$
gives the identity. The number $d$ of sign-changing deletions
is $r-a+c$ if ordinary and $s+a-c$ if active. Thus modulo three
it is $r$ if ordinary and $5-r$ if active.

Put $F^c(S)=F(X\setminus S)$. In $\mathbf F_7$ define

$$
 D_R(Y)=F^c(S)-2^{5-2r}F(S)
       =\big(2^{5-2d}-2^{5-2r}\big)F(S)
$$

by reflection. Since $2$ has order three, $D_R$ vanishes on
ordinary inputs and on every input with $r=1$ or $4$. For other
$r$ it is nonzero on every active input.

The coefficient of a degree-five blue monomial in $F$ is a
constant $u$ by total degree. In $F^c$ it is $-u$. At $r=1$
the corresponding coefficient of $D_R$ is $-2u=0$, so the blue
degree is at most four. As $D_\varnothing$ vanishes through size
four, it is zero everywhere. There are no active all-blue inputs.

For a degree-four blue monomial, the red coefficient in $F$ is
$L(x)=a+\sum_i b_i x_i$. Its reflected coefficient is $L(1-x)$.
At zero reds $D_\varnothing=0$ gives $\sum_i b_i=3a$.
At each single red $i$ we obtain $2b_i=\sum_j b_j$. Summing
forces $\sum_j b_j=0$ in $\mathbf F_7$, hence all coefficients
vanish. This proves blue degree at most three.

## The cubic for a red pair

Let $H_i$ consist of the blue four-sets active with the single
red $i$. Write $p_i(Y)$ for their count inside $Y$. By interpolation
of $e$, the activity on that face is $p_i(Y)$ modulo three.
It follows that $p_i(Y)\not\equiv2\pmod3$ and $p_i(B)\equiv0$
by complementing to the four other reds.

Fix two reds $i,j$. The polynomial $D_{\{i,j\}}$ vanishes
below blue size three, so it is a homogeneous cubic. Let
$\lambda_T$ be its value on the triple $T$ of blues, which is
also its monomial coefficient. With $U=\{1,2,4\}$, write

$$
 L(Y)=\sum_{T\subseteq Y}\lambda_T,\qquad
 g(Y)=\#\{T\subseteq Y:\lambda_T\ne0\}.
$$

Here and below $T$ ranges over triples. On an active input with
two reds, $D_{\{i,j\}}=(4-2)F=2F\in U$. Thus $L(Y)$ lies in
$\{0\}\cup U$ and is nonzero exactly on active inputs.
Interpolating $e$ on this face gives

$$
 g(Y)-[L(Y)\ne0]\equiv p_i(Y)+p_j(Y)\pmod3. \tag{1}
$$

Indeed the active five-sets with both reds contribute $+1$,
those with just one of the two contribute $-1$, and all-blue
five-sets contribute zero.

For each blue four-set $Q$, let $\eta_Q$ be the least residue
of the left side of (1). It equals $[Q\in H_i]+[Q\in H_j]$ as
an integer. Consequently the following two tests hold on every
subset $Y$ and remain valid after restriction to any smaller
ground set.

$$
 L(Y)\in\{0\}\cup U,\qquad
 g(Y)-[L(Y)\ne0]\equiv\sum_{Q\subseteq Y,\ |Q|=4}\eta_Q\pmod3.
 \tag{2}
$$

Finally $L(B)=L(B\setminus\{v\})=0$ for every blue $v$, by
complementing to inputs of sizes three and four. This gives
the additional conditions on the full support

$$
 \sum_T\lambda_T=0,\qquad
 \sum_{T\ni v}\lambda_T=0\quad\text{in }\mathbf F_7,\qquad
 g(B)\equiv0\pmod3. \tag{3}
$$

The last follows from (1).

## Checking the weighted triples

A vertex is covered if some nonzero triple contains it.
If all coefficients vanish, (1) on four-sets gives
$H_i=H_j=\varnothing$. Otherwise start with one nonzero triple.
Scaling all labels by an element of $U$ preserves (2), (3) and
the $\eta_Q$, so that the initial label may be taken as one.

To verify the finite calculation, compile and run with C++20.

~~~sh
g++ -std=c++20 -O3 quintic.cpp -o quintic
./quintic
~~~

On adding vertex $n$, choose labels on triples containing it
in increasing bit-mask order of the other two vertices.
A set containing the new vertex is tested once its last pair
has been processed. For sets sharing the same last pair the
increasing mask order puts every proper subset first. Thus
the four-set residues are available when needed in (2).
There are at most $84$ triples and $126$ four-sets in a test.
The checker uses ordinary integer arithmetic and reduces
the two expressions modulo seven and three respectively.

The new vertex may be required to have minimum degree, counting
nonzero triples. Indeed a minimum-degree vertex on $n>3$ vertices
meets at most $3g/n<g$ of the $g>0$ triples, so deleting it
leaves a nonempty parent satisfying (2). Each old vertex starts
with its old degree as a counter. Decrease it by one whenever
a new nonzero triple misses that vertex. This counter is the
degree difference with the new vertex and cannot increase.
After each extension vertices are sorted by their three label
counts and equal relabelings merged. This operation only permutes
vertices, so ties are harmless.

| Vertices | Passing extensions | Stored | All vertices covered | Also satisfy (3) |
|---:|---:|---:|---:|---:|
| 4 | 36 | 11 | 10 | 0 |
| 5 | 654 | 227 | 216 | 2 |
| 6 | 703 | 437 | 210 | 7 |
| 7 | 437 | 437 | 0 | 0 |
| 8 | 437 | 437 | 0 | 0 |
| 9 | 437 | 437 | 0 | 0 |

Thus at most six vertices are covered in any dimension.
Otherwise accumulate nonzero triples until the first time their
union has at least seven vertices. It has at most nine vertices,
all covered in the restriction, contrary to the table.
A single triple on three vertices cannot satisfy (3).

Any four-set meeting an uncovered vertex contains at most one
nonzero triple, giving $\eta_Q=0$. Hence both $H_i$ and $H_j$
use only covered vertices. On the covered vertices the checker
verifies that each labeling satisfying (3) belongs to one of
the following cases.

* All $\eta_Q=0$. The nonzero triples are exactly one of the two
  families in the reduction. The checker tests their intersection
  in the five-vertex case and the two omitted triples in the
  six-vertex case.
* Three or six $\eta_Q$ equal one, the others zero. Each such
  quartet belongs to exactly one of $H_i,H_j$. To split them
  between two nonempty families, both sizes must be multiples
  of three, and each count on every subset must avoid two modulo
  three. The checker tries all these splits and verifies none works.
* Nine $\eta_Q$ equal two, the others zero. The two families coincide
  and have size nine.

If two of the five families $H_i$ are nonempty, both therefore
have size nine. Applying the list to every other pair makes
all five families identical. If only one is nonempty, every
quartet in it occurs once. Both alternatives are impossible.
The neighbor-sum equation for $e$ at each all-blue four-set
says the number of families containing it is divisible by three,
as no all-blue five-set is active. Thus all $H_i$ are empty.

## Consistency across red pairs

For a blue triple $T$ draw a graph on the reds with edge $ij$
when $T\cup\{i,j\}$ is active. At $T\cup\{i\}$ the same
neighbor-sum equation says the degree of $i$ is divisible by
three, since $H_i$ is empty. Every degree is zero or three.
The number of degree-three vertices is even and, if positive,
at least four. Hence the graph is empty or a complete graph on
four vertices.

For each red $z$, collect in $\mathcal T_z$ the triples whose
graph omits just $z$. These five families are disjoint.
The support for $ij$ is exactly the union of the three families
indexed by the other reds. Consequently every three of the five
sizes $n_z=|\mathcal T_z|$ sum to $0,6$ or $18$.

Comparing two sums with two common terms shows all five sizes
are congruent modulo six. If some vanish and at least three are
positive, those three must all be six, giving a forbidden sum
of twelve using a zero. If exactly two are positive, each is
six or eighteen by using two zeros, and their sum is forbidden.
When all are positive and their smallest three sum to eighteen,
all are six by comparing sums. If their smallest three sum to
six, they must all be two by congruence. The remaining two can
then only be two or fourteen, with at most one fourteen.

The cases with at least four sizes equal to two require two
different six-triple supports sharing four triples, obtained
by taking two triples of indices with two common indices among
these four. Two different six-triple families of the specified
shape share at most three triples. If they have the same center,
their other four vertices intersect in at most three. Otherwise
a common triple contains both centers, leaving at most three
choices for the third vertex.

Likewise five sizes equal to six would give different eighteen-triple
supports meeting in twelve triples. On different six-vertex sets
they meet in at most $\binom53=10$ triples. On the same set they
meet in at least sixteen. Thus at most one $\mathcal T_z$ is
nonempty.

With no such family, all inputs with at most two reds are
ordinary by (1) and its single-red counterpart. Complementing
gives the same for the other inputs. Otherwise take the unique
$z$ with $\mathcal T_z\ne\varnothing$. By (1) the activity with
two reds is the triple count modulo three if the selected pair
avoids $z$, and zero otherwise. Complementing gives exactly the
description in the reduction.
