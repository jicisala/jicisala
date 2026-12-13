# Four doubled singletons and a 24-pair criterion

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Take ten coordinates. Assume $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$
have integer multilinear degrees at most four and six, with
$0\le h(S)\le |S|$ integral. Color a singleton red if it doubles
$F$, blue otherwise. Let $A,B$ be the two parts and $p=|A|$.

**Theorem.** We have $p=4$. If $h$ equals one on the 24 red-blue
pairs, then $h(S)=|A\cap S|$ everywhere. No condition is imposed
on the 21 same-color pairs.

The proof uses the [ten-bit height and pair theorem](../frontier/quartic10.md).
The ten-red obstruction was also reported by 0xshuzo and the Team D
coordinator in the [OpenGoat discussion](https://opengoat.com/c/pnp/t/a2b5f67bb875.json).
We include a common check for seven and ten red vertices. This argument
still leaves open a mixed pair with exponent zero or two.

## The cubic

Put $x=h(S)$, $y=h(S^c)$, $k=|S|$ and let $j$ count the odd
exponents among the $k$ immediate predecessors. The earlier proof gives
$p\in\{1,4,7,10\}$, both $x,y\le6$ and
$$
 y\equiv x+4-2r\pmod6,\qquad
 r=\begin{cases}j&x\text{ even},\\ k-j&x\text{ odd}.\end{cases}
$$
Each vertex of the cube has four parity-changing neighbors modulo
three by the level-four adjacency identity used there. Consequently
the graph of pairs with odd exponent has degree zero modulo three
at a red vertex and one modulo three at a blue vertex.

The integral antisymmetric cubic $R=(F-F^c)/3$ has value $-5$ at
the origin and $-2,-5$ respectively at red and blue singletons.
Integrality follows from reflection, and the quartic terms cancel
under complementation. The complete pair list follows directly.

| Colors | $(x,y;R)$ |
|---|---|
| Blue-blue | $(0,4;-5),(1,1;0),(2,0;1),(2,6;-20)$ |
| Mixed | $(0,2;-1),(1,3;-2),(2,4;-4)$ |
| Red-red | $(0,0;0),(0,6;-21),(1,5;-10),(2,2;0)$ |

For a pair $e$ and monomial coefficients $\rho$ of $R$,
$$
 \sum_{T\supset e,\ |T|=3}\rho_T=-2\rho_e.                 \tag{1}
$$
This compares the quadratic terms of $R(1-x)=-R(x)$ in membership
variables. We use (1) twice.

## Population certificates

Use the complement states, ordering, totals, and seven moment
tables of [the previous calculation](../frontier/quartic10.md#necessary-equations),
with height six. In that calculation the symbol $R$ denoted $3R$
in our current notation. Group sizes and singleton colors can be
chosen anew at each test. Only the coefficients of admissible states
are retained. The [checker](quartic.py) uses the supplied
[integer vectors](quartic.json) in the following two ways. Write
$Mz=b$ for the necessary equalities. Since $z$ is nonnegative of
total mass 512, for any integer vector $w$ and cost $c$ we have
$$
 10^8cz\le wb-512\min_j\big((wM)_j-10^8c_j\big).
$$
A zero cost and negative right side excludes a case. Otherwise we
round the upper bound on an integer count down. Linear programming
was used to find weights. All verifications are integer calculations.

For some tests we add a graph profile. For each possible color
composition of a pair record its number of odd pairs. For each
composition of a triple record the numbers with one and two odd
pairs. Use increasing red count within each rank. Indeed on triples,
reflection gives $j\equiv(-1)^x(x+4-y)/2\pmod3$, so the two counts
are linear functions of the populations. Zero and three need not be
distinguished.

## Excluding seven and ten red vertices

The cost $-\sum_{e\subseteq A,\,|e|=2}R(e)$ has respective upper
bounds $15.00565248,32.62655895,29.52459990$ at $p=10,7,4$,
using just the two color groups. For ten red vertices we can take
six with all pair values zero. For seven, an edge of value $-21$
leaves room for at most one $-10$ edge. Delete an endpoint of the
former. Otherwise there are at most three $-10$ edges. Deleting one
vertex leaves at most one such edge unless we have three disjoint
edges, in which case keep all seven vertices.

The [face check](red.py) uses the following search on these red
vertices alone. Visit subsets in increasing mask order. Through
pairs the values and parities are fixed. On triples enumerate all
$R$ values given by reflection, keeping the possible parities at
each value. Store the coefficient of the current monomial by
subtracting all proper-subset coefficients. Above triples the
coefficient is zero, so the value is forced. Check reflection,
allowing any predecessor count between the sum of the lower parity
bounds and the sum of the upper bounds. Keeping an interval can
enlarge the search and cannot remove a true solution.

The entries count branches after processing all subsets of the
first four, five, six and, when needed, seven vertices.

| Vertices | Odd edges, in one-based notation | 4 | 5 | 6 | 7 |
|---:|---|---:|---:|---:|---:|
| 6 | none | 108 | 226 | 0 | |
| 6 | 12 | 81 | 1457 | 0 | |
| 7 | 12, 34, 56 | 9 | 397 | 34 | 0 |

## Excluding a single red vertex

Let $e,t$ be the numbers of odd blue-blue and odd mixed pairs,
$d,f$ the counts of blue-blue pairs with $(x,y)=(2,0),(2,6)$,
and $g$ the number of mixed pairs with $(0,2)$. The two-group
bounds on $e,d,f$ are respectively $12.32624028$, $5.45418778$
and $2.37939733$. On the nine blue vertices the sum of quadratic
coefficients is $C=5e+6d-15f$. Here $R(B)=2$ by antisymmetry,
the constant is $-5$ and all linear coefficients are zero.
The cubics therefore sum to $7-C$. Summing over the nine deletions
from $B$ gives
$$
 -45+7C+6(7-C)=C-3=g+2t+4(9-t-g),
$$
where the last equality uses the mixed pairs by antisymmetry.

Enumerate odd-pair graphs with one red vertex numbered zero and
blue vertices 1 through 9. Sort degrees within each color, allowing
$0,3,6,9$ at red and $1,4,7$ at blue. At a vertex choose its
remaining neighbors among later vertices. Within a consecutive
block of vertices with the same target degree and earlier neighbors,
one can choose an initial segment by relabeling. Trying every segment
size preserves every isomorphism class. There can still be repetitions.

For each graph try all counts $d,f,g$ within the bounds and the
identity above. Append its graph profile to the population system
and then all seven counts of the individual pair states in the
order of the first two rows of the pair list. Apply the ten
exclusion vectors in the file. From 17,221 graph leaves we get
35 surviving augmented profiles and [337 graph and count cases](p1case.txt).
The [final search](p1.md) uses (1) and the vanishing quartic
coefficients on every four-set. No solution survives. Thus $p=4$.

## The mixed-pair criterion

Assume every mixed pair is odd. A red vertex has either zero or
three odd red neighbors by the adjacency condition. Consequently
the red graph is empty or complete. Six odd red edges cost 60,
exceeding the bound 29. Each blue vertex has either zero or three
odd blue neighbors.

The seven tests in `mixed_tests` in the checker proceed as follows.

1. Mark a red pair, using groups of sizes $(2,2,6)$ with the first
   two groups red. Require red pairs even, mixed pairs odd, and on
   triples with $i\ge2$ red vertices require $j=i(3-i)$ modulo
   three. The first certificate excludes $(x,y)=(0,6)$ on the mark.
   Therefore every red pair has $R=0$.
2. For every red pair $e$ we now have $\rho_e=-1$. Of its eight
   triples, the two all-red ones have $R\le2$ and $\rho_T=R-1\le1$.
   The six others have $j=2$, hence $R\le0$ and $\rho_T=R\le0$.
   Equality is forced throughout by (1). Thus
   $3R=2^i-2^{4-i}$ on triples with $i\ge2$. With this extra
   restriction the second marked-pair certificate excludes $(0,0)$.
3. If the blue odd graph is nonempty, its nonisolated part is
   cubic, on four or six vertices. On four it is a clique. Use
   groups $(4,4,2)$ for red, clique and isolates. Every pair
   parity and triple predecessor count is known. The third test
   excludes this case.
4. On six vertices the complement is two-regular, either two
   triangles or a six-cycle. Hence the original graph is complete
   bipartite with sides of size three or the triangular prism.
   The respective numbers of blue triples with one and two edges
   are $(0,18)$ and $(6,12)$ by direct counting. With two color
   groups the full profiles are
   $(9,24,0,j,18-j,0,24,0,36,0,0)$ for $j=0,6$. The next two
   certificates exclude both profiles using the forced triple
   values of step 2.
5. All pairs now have the standard parity. Mark a blue pair with
   groups $(4,2,4)$, red first, and use $j=i(3-i)$ for every
   triple. The last two certificates exclude $(2,0)$ and $(2,6)$
   on the mark. Thus all pairs agree with the singleton split.
   The earlier pair theorem applies.

## Minimum deviation

A nonsplit would miss at least two of the 24 mixed edges and have
at least four parity errors among all pairs. In fact if $u$ is the
number of odd red edges, $v$ the number of odd blue edges and $m$
the number of missing mixed edges, then $u\le2$ by the cost bound.
At each vertex the number of odd same-color neighbors equals the
number of missing mixed neighbors modulo three, by the singleton
degree condition. Thus $2u\equiv m\equiv2v\pmod3$. When $m=1$
its unique affected red vertex would need one or more odd red
neighbors, whereas every other red vertex has odd red degree zero
since $u\le2$. When $m=2$ both $u,v$ are positive. Finally $m=3$
with $u=v=0$ would require all missing edges at one red and one
blue vertex, impossible in a simple graph. This proves the bounds.

## Reproduction

Use Python 3.10 or later and a C++17 compiler. Work in a fresh
directory for the generated four-column file, or pass a different
path to the Python checker. With the scripts in the current directory
one can run

~~~text
python -B red.py
python -B quartic.py fresh.txt
g++ -std=c++17 -O3 p1.cpp -o p1
./p1 < fresh.txt
~~~

The order of the 337 lines does not affect the search. The largest
of 53 canonical searches uses 729,752 nodes and the total is 2,004,054.
