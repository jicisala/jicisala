# How many triples can be wrong on a balanced twelve-cube?

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume the [twelve-bit hypotheses](twelve.md) at caps $(6,6)$,
with agreement on all pairs. The [group-size theorem](counts.md) then gives six red and six blue singletons.
For $S$ write $i,j$ for its red and blue counts, $x=h(S)$,
$y=h(S^c)$.

**Theorem.** Either the full table splits or at least ten triples
disagree. The disagreeing triples must involve at least three red
and at least three blue coordinates in total.

By the four extra tests in the twelve-bit proof, every triple has
$(x,y)=(i,6-i)$ or $(j,6-j)$. Call the latter triples swapped.
Exactly these triples disagree, and their exponent parity changes
since $i+j=3$. No swaps imply a split by the same proof.

## Incidences and colors

On each four-set, let $o$ count its odd triples. Its residue modulo
three is determined by reflection. Put $r=(x+6-y)/2$. Then $o$
is congruent to $r$ for even $x$ or $4-r$ for odd $x$.
Without swaps the count would be $i$ for even $i$ and $4-i$
for odd $i$. Swapping a triple with $u$ red coordinates adds
$(-1)^u$ to this count.

Suppose that the swapped triples use at most two blue coordinates.
Mark two blue coordinates containing them on the blue side. Use
the [same population equations](twelve.md) with group sizes
$(6,2,0,4)$ and the already proved conditions through rank three.
A triple with an unmarked blue coordinate cannot be swapped.
A four-set with at least two such coordinates has the ordinary
odd count. With exactly one, either the count is ordinary or it
changes by $(-1)^i$, according to whether the triple remaining
after deleting that coordinate is swapped. The two residues are
distinct. For each $i=1,2,3$, the number of four-sets of this second
kind with $i$ red coordinates and changed residue equals four times
the number of swapped triples with $i$ red coordinates.

Include these three equations. The first [integer certificate](triples12.json)
in the [checker](triples12.py) bounds the number of swapped triples by
$36969336/10^{13}<1$. This excludes any swap. Exchanging $F$ and $G$
gives the identical result when at most two red coordinates are used.

## The smallest configurations

Let $w>0$ count the swapped triples, and let $t$ count the coordinates
they use. Give each swapped triple sign $(-1)^i$. For each pair, the
sum of these signs over the swapped triples containing the pair is
zero modulo three. Indeed, at the pair both the actual and the split
tables have six parity-changing neighbors modulo three, and differ
only on those triple neighbors. Their change in the number of
parity-changing neighbors is the displayed sum up to an overall sign
depending only on the pair.

For each used coordinate $v$ form its link graph. The edges are
the pairs $e$ such that $e\cup\{v\}$ is swapped, with the sign of
that triple. Omit isolated vertices. The signed degree of every
vertex is zero modulo three. Thus all degrees are at least two.
At degree two the signs must be opposite, and at degree three
they must all agree.

* A link has at least four edges. A triangle would have to alternate
  signs around an odd cycle. With four edges it is a four-cycle.
* Five edges are impossible. On five vertices they give an odd
  cycle. On four vertices they give the complete graph minus one
  edge. Its two degree-three vertices are adjacent and hence have
  the same incident sign. This violates the condition at each
  degree-two vertex.

The sum of the link sizes is $3w$, so $4t\le3w$. Also $t\ge6$
by the first certificate and color exchange. If $w\le9$, this forces
$t=6$ and $w=8$ or $9$.

If $w=9$, five links must have four edges and one link seven, since
their total is 27 and five edges are impossible. The four-edge links
use four neighbors each. The seven-edge link needs all five possible
neighbors. Thus the graph on the six used vertices joining two when
they occur in a common swap would have degree sum $5\cdot4+5=25$,
impossible.

If $w=8$, every link is a four-cycle. The graph of used pairs is
four-regular, the complete graph on six vertices minus a perfect
matching. Each swapped triple must take one vertex from each
matched pair. There are eight such choices, so all are swapped.
Changing one choice preserves a common edge. Its two incident
triples have opposite signs. Therefore the two choices in each
matched pair have different colors.

## Excluding the eight faces of an octahedron

Use four groups of size three, in order the used reds, used blues,
remaining reds and remaining blues. Number the coordinates from
zero to eleven in these groups and pair $i$ with $i+3$ for
$i=0,1,2$. For each $i=0,1,2,3$ exactly $\binom3i$ triples in
the first two groups with $i$ reds are swapped. No other triple
is swapped. Enumerate the $\binom{12}4=495$ four-sets, counting
by group composition and odd-triple residue as determined by these
eight swaps. Require those exact totals using reflection at rank four.

The second certificate gives the strictly negative upper numerator
$-2012423051544$ for the zero objective. Thus this configuration is
impossible. The two certificates have respectively 280 rows on 711
states and 696 rows on 1,818 states. Both are checked by the same
integer inequality as in the twelve-bit proof. The extra conditions
only use counts, without assuming any symmetry of $h$.

Run `python -B twelve.py` and `python -B triples12.py` with Python 3.10
or later. The checker uses only the standard library.
