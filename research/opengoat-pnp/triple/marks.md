# Two-red triples on eight blues

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

**Result.** Under the [quartet hypotheses](quartets0.md) with
$b=8$, suppose in addition that every triple with zero or one
red is ordinary. Then the table splits exactly.

A finite part of the proof uses [marks.cpp](marks.cpp), which
includes [quintic.cpp](quintic.cpp) from the same directory.
Compile only the first file with C++20, for example

~~~sh
g++ -O3 -std=c++20 marks.cpp -o marks
./marks
~~~

## The marked vertices

Use the notation and formulas (1), (2) of [the quartet argument](quartets0.md).
The first part of that argument gives five reds and ordinary pairs.
The signed triple count $H$ is zero on all inputs with zero or
one red. Thus $D_i=0$ for every single red by (2). The
[blue degree argument](quartets0.md#the-other-triples) now gives
$D_\varnothing=0$ and blue degree at most three for $F$ modulo
seven. All blue-only inputs are ordinary since for $r=0$ and
$H=0$ an active input would give $d-r=2$ modulo three.
The identity on one red and complementation also give
$F^c=F$ modulo seven on every four-red face.

Fix two reds $i,j$. Mark a blue vertex $v$ if $\{i,j,v\}$ is
active. Let $m$ be the number of marks and write $g,u$ for the
numbers of selected marked and unmarked blues. Use $F$ and
$F^c$ on this fixed red face, and put
$$
 E=F^c-F,\qquad D=F^c-2F
$$
modulo seven. Their blue degrees are at most three. Here $H=g$
modulo three. As in (4) of the quartet argument,
$$
 d-2\equiv2\pmod3
 \quad\Longleftrightarrow\quad
 g\not\equiv0\pmod3,\quad u\equiv0\pmod3.                \tag{1}
$$
Write $U=\{1,2,4\}$. The following table follows from reflection.

| $d-2$ modulo three | $E$ | $D$ |
|---:|---:|---:|
| 0 | $F$ | $0$ |
| 1 | $3F$ | $2F$ |
| 2 | $0$ | $-F$ |

Thus $E$ vanishes exactly on (1), and elsewhere determines $F$.
In the code, $\operatorname{decode}(e)=e$ for $e\in U$ and
$e/3$ for $e\in -U$. Likewise $D\in -U$ exactly on (1).
We can multiply $F,F^c$ together by any fixed element of $U$
without changing these rules.

The [five-mark argument](quartets0.md#the-other-triples) uses
only degree three and (1), and gives $m\le4$.
To restrict $m$ further, draw a graph on the reds, with an
edge precisely when the complementary red triple is active.
The number of active predecessors of each all-red four-set is
divisible by three because $F^c=F$ there and the input is ordinary.
Consequently all degrees are zero or three. The graph is empty or
a complete graph on four vertices, since the number of degree-three
vertices must be even.

The neighbor sum at $\{i,j\}$ implies $m$ is congruent modulo
three to the number of active red triples through this pair.
For the empty graph that count is zero. For a graph omitting
just one red $z$, the active triples are exactly those containing
$z$, so the count is three if $z$ is in the pair and one otherwise.
In particular $m=0,1,3$ or $4$, and the red triple complementary
to $i,j$ has activity indicator $m\bmod3$.

At each blue vertex $v$ there is a second graph, joining red pairs
for which $v$ is marked. At a red-blue pair the neighbor sum says
that this graph too has degrees zero or three, by the hypothesis
on one-red triples. Thus a marked $v$ has a complete graph on four
reds, containing $i,j$. On the remaining three reds there is
exactly one edge.

## One mark

Let $v$ be the unique mark. Write $D^-,D^+$ for $D$ on the seven
unmarked bits with $v$ respectively absent and present.

When $v$ is absent, $H=0$ on the two-red face. Thus $D^-$
vanishes through size two and is a homogeneous cubic. It takes
values in $\{0\}\cup U$ and is nonzero exactly on active inputs.
Its triple coefficients satisfy the two local tests (2) of the
[weighted triple enumeration](quintic.md#checking-the-weighted-triples).
Indeed formula (1) of the quartet argument gives the sign error
on this face as a sum of five-set errors. There are no all-blue
errors, so the active triple count minus the activity indicator
is the sum of the two one-red quartet counts, just as in that
enumeration. Only the tests on subsets are used here. The code
calls `weighted_triples(7)` to obtain all the stored rows, including
ones with uncovered vertices, before imposing any further tests.

On the full set of seven unmarked bits, $D^-=0$. In the complement
the other three reds and $v$ are selected. The all-red triple
there is active because $m=1$, and exactly one of its red pairs
forms an active triple with $v$. Hence $H=1-1=0$. The four-set is
ordinary, so $F^c=4F$ at the complement, giving the claim.

Normalize $F$ at the input with only the mark selected among blues
to one. Then $K=D^+-D^-$ has degree at most two and
$K(\varnothing)=-1$. The search includes all three scalings of
each stored cubic, and also includes the zero cubic. At an
unmarked singleton $D^+\in U$ because the input has size four,
is ordinary and has $d-2=1$ modulo three by (2) of the quartet
argument. At an unmarked pair $D^+\in\{0\}\cup U$ by (1).
Since $D^-$ vanishes there, these are exactly the domains used
to enumerate $K$ at singletons and pairs.

At larger sets $Y$ of size $u$ evaluate
$$
 K(Y)=\sum_{P\subseteq Y,\ |P|=2}K(P)
 -(u-2)\sum_{w\in Y}K(\{w\})-\binom{u-1}2 .
$$
The code orders the singletons and pairs by integer mask and
tests each larger set once its last pair is assigned. It requires
$D^+=D^-+K$ to be in $-U$ at multiples of three and in
$\{0\}\cup U$ elsewhere. There are 309 scaled base rows and 153
quadratic completions, counting repeats. At every nonzero $D^+$
the table above fixes the value of $F$ with the mark present.
In all 153 cases Gaussian elimination modulo seven shows these
values are inconsistent with a cubic polynomial in the seven
unmarked bits. The system uses the 64 monomials of degrees zero
through three.

## Rows for three or four marks

For each subset $Y$ of the unmarked bits, denote by $E_Y,F_Y$
the tables on the marked bits with exactly $Y$ selected outside
them. A coefficient of marked degree $j$ varies with $Y$ as a
polynomial of degree at most $3-j$. This follows by collecting
the monomials in the full blue polynomial. In particular the
cubic coefficients are constant and the quadratic coefficients
are affine in the unmarked bits.

For both searches normalize $F_\varnothing(\varnothing)=1$.
Before scaling this input has exponent zero or two, so the
scaling factor $\sigma$ is one or two. At a single selected
mark with no other blues the exponent is odd and at most three.
Hence $F_\varnothing$ at each singleton is in
$\{\sigma,2\sigma\}$. With no marks selected and one unmarked
bit, the exponent is even and at most three, giving
$F_Y(\varnothing)\in\{\sigma,4\sigma\}$. For $|Y|=1,2$ and
no marks, $E_Y(\varnothing)=F_Y(\varnothing)$ by the ordinary
triple or four-set condition. On these two layers $E_Y$ is
nonzero everywhere by (1). For $|Y|=1$ it lies in $-U$ on
the marked singletons, by the same ordinary four-set calculation
as for one mark.

## Three marks

For $|Y|=0,3$, $E_Y$ is zero at all marked singletons and pairs
by (1). Its three quadratic coefficients therefore all equal
$E_Y(\varnothing)$. They coincide for all $Y$, because their
pairwise differences are affine and vanish at the empty set and
all triples of five bits. Comparing triples gives equal linear
coefficients, and three is invertible. Denote the common affine
function by $d_Y$, so $d_\varnothing=1$.

Choose $t=E_\varnothing(111)$ from all six nonzero residues.
The marked cubic coefficient is $t-1$. The base $F_\varnothing$
is enumerated by its normalized empty and singleton values,
arbitrary pair values in $U$, and the decoded value at $111$.
For a row on one or two unmarked bits, choose
$a=E_Y(\varnothing)\in U$ and the three nonzero singleton
values $x_1,x_2,x_3$. For each possible $d_Y$, the remaining
entries are
$$
 E_Y(ij)=d_Y+x_i+x_j-a,\qquad
 E_Y(111)=t-1+3d_Y+x_1+x_2+x_3-2a.
$$
Discard zeros and decode $F_Y$ everywhere. For one-bit rows
also impose the restrictions for singletons above. In all rows
match the marked cubic coefficient of $F$ with the base value.

The search takes four of the five unmarked variables. Their
one-bit rows can be chosen in nondecreasing order by permuting
these four variables. For a two-bit row both $d_Y$ and the three
marked quadratic coefficients of $F_Y$ are the sum of the two
one-bit coefficients minus the base coefficient. The code
looks up every compatible row by these four residues and the
marked cubic coefficient of $F_Y$.

For three unmarked bits, the values of each table are determined
from the proper subsets by interpolation up to a common additive
constant, since the coefficient using all three unmarked bits
is independent of the marks. Here $E_Y(\varnothing)=d_Y$ is
known by affinity, and $F_Y(\varnothing)$ is its decoded value.
This fixes both constants. For four unmarked bits, the alternating
sum is zero outright. The code checks (1), the nonzero root
condition on $F$, and the decoding rule wherever $E\ne0$.

The partial list counts for one through four unmarked variables
are $83328,281697,1348872,713980$ respectively, counted after
the one- and two-bit tests at each stage and before the current
three- and four-bit tests. No four-variable list survives.

## Four marks

For $|Y|=0,3$, $E_Y$ can be nonzero only at the empty input and
the four triples of marks. Its degree is at most three, so those
four triple values sum to the empty value. Its four cubic
coefficients are the respective triple values minus the empty
value. Their sum is therefore minus three times the empty value.
Since the cubic coefficients are constant, all such $E_Y$
coincide. The marked quadratic coefficients of $E_Y$ are affine
in four unmarked bits and constant at zero and all triples.
They are therefore constant everywhere.

Up to permutation there are 18 possible lists of four nonzero
base triple values summing to one. For each such list, on
unmarked layers one and two the table $E_Y$ differs from the
base by an affine function of the marks. Enumerate by its
empty and singleton values as above. Require $E_Y$ nonzero
everywhere, decode $F_Y$, and require zero degree-four
coefficient in this table.

Take two one-bit rows $a,b$ in nondecreasing order, with repeats
allowed, and one two-bit row $c$. Require the same marked cubic
coefficients for the three $F$ tables. There are 291 such joins.
Now $F_\varnothing-(F_a+F_b-F_c)$ is affine in the marks.
Its values are known at the empty input and the four triples,
since the corresponding $F_\varnothing$ values are fixed.
These determine the affine function. After subtracting its
constant, the four triple sums of its linear coefficients
add up to three times their total. Thus multiplying their sum
by five modulo seven gives that total, from which each linear
coefficient is recovered by subtraction.

Every resulting $F_\varnothing$ either takes a value outside
$U$ or has singleton values containing both one and four.
The latter is impossible for either choice of $\sigma$.
This completes the last exclusion.

With no marked pair of reds, all two-red triples are ordinary.
If the red graph were nonempty, a pair avoiding its omitted
vertex would require one mark modulo three. Thus all red
triples too are ordinary. The [triple and quartet criterion](lifting.md)
finishes the proof.
