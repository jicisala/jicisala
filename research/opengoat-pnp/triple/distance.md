# A lower bound on the number of quintet parity errors

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [quintet hypotheses](quintets.md) with five red vertices,
$b\ge5$ blue vertices and degree bounds $5,b$. Write $A$ for the
red set. A quintet is a five-element set. Call it exceptional if
$h$ and the number of red vertices have different parities there.

**Theorem.** If any quintet is exceptional, at least nine are.
The level-five Walsh condition modulo three, together with agreement
at the origin and singletons, already forces at least eight. We give
a sharp example for those ternary conditions. The step from eight
to nine uses the integer hypotheses.

## Sums through a fixed set

Write $m=b-5$ and use arithmetic modulo three. As in the
[coefficient identity](quintets.md#recovering-lower-ranks),
$$
 e(S)=(-1)^{h(S)}-\chi_A(S)
 \quad\text{belongs to}\quad \{0,\chi_A(S)\}.
$$
It has Walsh level five and vanishes through size one. Let $d$ be
the positive number of exceptional quintets, and call a vertex used
when some exceptional quintet contains it. Put
$$
 s(J)=\sum_{H\supseteq J,\ |H|=5} e(H),\qquad
 c=\binom m3\bmod3.
$$
Thus each exceptional quintet has weight $+1$ or $-1$ according
to its red count. Taking coefficients in that identity gives
$s(\varnothing)=s(\{v\})=0$ and, for pairs, triples and quartets,
$$
\begin{aligned}
 s(P)&=c\,e(P),\\
 s(T)&=\left(\binom m2-2\right)e(T)-m\sum_{P\subset T}e(P),\\
 s(Q)&=m\,e(Q)-\sum_{T\subset Q}e(T).
\end{aligned}
$$
The triple multiplier is one when $m=0$ in the field, and $m$
otherwise.

A nonzero weighted family with all sums through sets of size at most
$j$ equal to zero has at least $2^{j+1}$ members of nonzero weight.
For $j=0$ the zero total requires at least two. For $j>0$ choose a
vertex that belongs to one member and misses another. Split according
to its presence and remove it in the first group. Both resulting
families have vanishing sums through size $j-1$, the second by
subtraction. This proves the bound by induction.

Suppose $d\le8$. Then $d\ge4$. We first treat the case where
some pair $P$ has $s(P)\ne0$.
In particular $c\ne0$, $e(P)\ne0$ and $b\ge8$.

## Unused vertices

First take $m\ne0$ in the field. A pair meeting an unused vertex
has zero error. Thus for any unused $v$ the triple equation gives
$e(P\cup\{v\})=e(P)$. Its sign forces $v$ to be blue. For two
unused vertices $u,v$, the quartet equation similarly gives
$$
 e(P\cup\{u,v\})=-m\,e(P).
$$
This requires $m=-1$ in the field. On the unused vertices let
$L(Z)=e(P\cup Z)/e(P)$. Its values through size three are
$1,1,1,0$ in increasing order of size.

The triple equation gives zero error on
every triple containing at most one point of $P$ and otherwise
unused vertices. The quartet equation then gives the same conclusion
for such quartets. This also holds for quintets by definition.
Interpolation of $e$ of degree at most five therefore gives zero
identically on those two faces, with either endpoint of $P$ omitted.
On the face with both endpoints available every nonzero monomial
must contain both. Hence $L$ has degree at most three.
It follows that $L(Z)=1-\binom{|Z|}{3}$. Six unused vertices
would give $L=2$, impossible on blue vertices. So all five reds
are used and there are at most five unused blues, at most one if
$m=1$ in the field.

Next take $m=0$ in the field. Here $s(T)=e(T)$. An unused vertex
$v$ would give $e(T)=0$ for every triple through it, and applying
the quartet equation at $T\cup\{v\}$ would give this also for all
other triples. Thus $s(T)=s(Q)=0$ everywhere. Consider the signed
triples obtained by removing $P$ from the exceptional quintets
containing it. At each vertex appearing in these triples, the
incident triples with that vertex removed form a nonempty family
of pairs with vanishing total and singleton sums, by the identities
for $s(T),s(Q)$. Each such vertex therefore lies on at least four
triples. There are at least five vertices, since four vertices allow
at most three triples at a given vertex. The family has at least
$\lceil 5\cdot4/3\rceil=7$ triples. Since $s(P)\ne0$ and the
singleton sums at both endpoints vanish, each endpoint must also
occur in some exceptional quintet missing the other. That needs
two more quintets. Thus all vertices are used in this case.

## A small incidence enumeration

The [integer checker](distance.py) takes $4\le d\le8$. Number the
exceptional quintets with the $p$ positive ones first. The empty
sum condition requires $2p-d=0$ in the field. Encode each used
vertex by its nonempty subset of the $d$ columns. Its signed sum
must vanish. For two vertices the signed sum on their intersection
must be zero or $c$ for equal colors and zero or $-c$ for different
colors, by the pair equation.

Enumerate the five red subsets in nondecreasing integer mask order,
allowing repetition and checking these intersection conditions.
Among columns of the same sign and identical red prefix, each new
red vertex must select an initial segment in increasing bit order.
Indeed take the lexicographically least red sequence over permutations
of the red vertices and permutations within each sign of columns.
An inversion within such a group would allow a swap decreasing the
next mask without changing earlier masks. Check the
prescribed sign of each column from the number of red vertices in
it. Add blue subsets until every column has size five. At each
step choose the first column of largest remaining deficit and try
all legal choices for the smallest remaining blue subset containing
it, using integer mask order. Within that branch one may omit
smaller choices containing that column, keeping the chosen subset
itself available. This retains every multiset by taking its smallest
such choice first. Require distinct columns.

The counts for tables with some nonzero pair sum are as follows.
A column heading gives the number of used blue vertices.

| $c$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 83 | 603 | 1794 | 3225 | 2925 | 1833 | 726 | 110 |
| 2 | 3 | 3 | 207 | 1627 | 3764 | 3653 | 1408 | 312 | 0 |

For $\mu=m\bmod3$ in $\{0,1,2\}$, the possible blue counts are
$b=5+3c+\mu+9j$ for $j\ge0$. This follows by taking the cubic
coefficient of $(1+z)^m$ in characteristic three. If $\mu=0$
require that all $b$ blue vertices are used. Test $e(T)=s(T)$ in
that case. For $\mu\ne0$ the triple equation gives
$$
 e(T)=m\,s(T)+c\sum_{P\subset T}s(P).
$$
The checker requires $e(T)\in\{0,\chi_A(T)\}$ for all triples
of used vertices. There are no survivors for $\mu=0$. For $c=1$
only 22 tables remain, all with $\mu=1$ and at most five used
blues. Since $b\ge9$ there would be at least four unused blues.
For $c=2$ there are 15 remaining tables, all with at most five
used blues and $b\ge12$. Both conclusions violate the unused
vertex bounds.

Thus all pair sums vanish. The support bound with $j=2$ gives
$d=8$. The [eight-term calculation](endpoint.md) excludes this
last possibility for integer tables. Run `python -B distance.py`
and `python -B endpoint.py` with Python 3.10 or later. The checks
use only the standard library.

## Sharpness under the ternary Walsh hypotheses

Suppose $3\mid b$. Match three red vertices $u_i$ with three
blue vertices $v_i$ in disjoint pairs. Let $r,s$ count the selected
vertices among the two remaining reds and the $t=b-3$ remaining
blues respectively. For the membership indicators $x_w$, define
$$
 g(r,s)=(-1)^r+rs-\binom{s}{2},\qquad
 e=\left(\prod_{i=1}^3(x_{v_i}-x_{u_i})\right)g(r,s)
 \quad\text{over }\mathbb F_3.
$$
The table of $(-1)^r g(r,s)$ with rows $r=0,1,2$ and columns
$s=0,1,2\bmod3$ is
$$
 \begin{pmatrix}1&1&0\\1&0&0\\1&0&1\end{pmatrix}.
$$
The product vanishes unless exactly one vertex of each pair is
present. In the latter case it is the sign of the selected paired
reds. Hence $e/\chi_A$ always lies in $\{0,1\}$. For a quintet we
then need $r+s=2$, and the sole nonzero case has both remaining
reds present. This gives exactly eight exceptional quintets.

Each factor of the product has Walsh level one. In $g$ the first
term is a level-two character. Write $x_w=(1-\chi_{\{w\}})/2$
and $\binom{s}{2}$ as the sum of products of distinct remaining
blue indicators. In $4(rs-\binom{s}{2})$ the constant, red linear
and blue linear Walsh coefficients are $2t-\binom{t}{2}$, $-t$
and $t-3$ respectively. All vanish in the field. Thus $g$ has
level two, and disjointness gives level five for $e$. The sign
function $\chi_A+e$ has the required origin and singletons. This
establishes sharpness for the ternary conditions alone.
