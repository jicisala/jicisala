# Incidence restrictions on triple swaps

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume the integer twelve-cube hypotheses with both degrees at most
six and agreement on all pairs. Use the [triple reduction](triples12.md).
There are six red coordinates and six blue coordinates. For a triple
with $i$ red elements the two possible values of $(x,y)=(h(S),h(S^c))$
are $(i,6-i)$ and $(3-i,3+i)$. Let $O_i$ be the number of triples of
the second kind, called swaps.

**Proposition.** The counts satisfy
$$
 O_0=O_3=d,\qquad O_1=O_2=3k.
$$
A nonsplit has one of the following ranges.

| $d$ | Minimum $k$ | Maximum $k$ |
|---:|---:|---:|
| 0 | 3 | 17 |
| 1 | 3 | 15 |
| 2 | 2 | 11 |
| 3 | 2 | 8 |

In particular it has at least sixteen swaps. The argument only gives
necessary conditions for the remaining cases.

## The arithmetic

Write $F_0(S)=2^{|S\cap A|}$ for the standard red factor, and set
$D=F-F_0$. Its rank averages form a polynomial of degree at most six
in the rank, since the rank-$j$ average of a monomial of size $t$ is
$\binom jt/\binom{12}t$. The averages vanish at ranks
$0,1,2,10,11,12$. Consequently this polynomial is a multiple of the
product of the six corresponding linear factors and is invariant
under $j\mapsto12-j$. Yet on triples $D(S^c)=-8D(S)$ by the two
possible states. Thus the rank-three sum vanishes, giving
$$
 7(O_0-O_3)=2(O_2-O_1).
$$

For every pair, the numbers of swaps formed by adjoining one red or
one blue element are congruent modulo three, by the signed pair
identity in the [earlier proof](triples12.md). Sum over all red
pairs to get $O_2\equiv 3O_3\equiv0\pmod3$, and similarly
$O_1\equiv0\pmod3$. Hence $6$ divides $O_0-O_3$.

At a vertex $v$, let $r_v$ count monochromatic swaps, $m_v$ mixed
swaps where $v$ is the only vertex of its color, and $l_v$ other
mixed swaps, always counting triples containing $v$. Summing the
pair congruences at $v$ over pairs of its color gives
$l_v\equiv2r_v\pmod3$. Summing over mixed pairs gives
$l_v\equiv2m_v\pmod3$, so $r_v\equiv m_v\pmod3$.

## The incidence system

The [integer checker](incidence.py) starts with the [ordinary
population system](twelve.md) at $a=p=6$ with the established states
through triples. For $h$ marked red vertices use group sizes
$P=(h,0,6-h,6)$. For a composition $s$ write $r(s)=s_0+s_2$,
using zero-based group indices.

Add three families of nonnegative counts.

1. For a pair of composition $s$, record the vector $B$ of numbers of
   swaps obtained by adjoining an element of each group. Use
   $0\le B\le P-s$ and $|B|-2r(B)\equiv0\pmod3$. The count for a
   given $s$, summed over $B$, is $\binom Ps$. For each group $g$,
   the sum of $B_g$ counts all swaps of composition $s+e_g$, each
   with multiplicity $s_g+1$. Here $e_g$ is the unit vector.
2. For a triple, record its composition $s$, its swap indicator and
   the number $\ell$ of odd-exponent four-sets containing it. If
   $r=r(s)$, the number of odd pair predecessors is $j=r$ for even
   $r$ and $j=3-r$ for odd $r$. Each vertex of the cube has a multiple
   of three odd-exponent neighbors by the level-six adjacency identity
   modulo three. Hence $0\le\ell\le9$ and $\ell+j\equiv0\pmod3$.
   The counts summed over $\ell$ agree with the original populations.
3. For a four-set of composition $s$, record the parity of $x$ and a
   vector $0\le W\le s$. Here $W_g$ counts deletions from group $g$
   leaving a swapped triple. With $r=r(s)$ the number of odd triples
   below the four-set equals
   $$
    \begin{cases}r&r\text{ even},\\4-r&r\text{ odd}\end{cases}
        +(-1)^r(|W|-2r(W)).
   $$
   For each composition and parity, equate the counts by this residue
   modulo three to the original populations, whose residue is given
   by reflection. Count incidences of a triple and a four-set in two
   ways, fixing the triple composition, swap indicator and added
   group $g$. A given four-set contributes $W_g$ for swapped triples
   and $s_g-W_g$ for ordinary triples. Likewise count incident odd
   four-sets, summed over the added group, to recover the sums of
   $\ell$ for each composition and swap indicator.

There is one more identity. For $g\ge j$, let
$C_{gj}(B)=B_gB_j$ for $g\ne j$ and $C_{gg}(B)=\binom{B_g}2$.
Sum $C_{gj}(B)$ over pairs of composition $s$. The result equals
the sum of $C_{gj}(W)$ over four-sets of composition $s+e_g+e_j$.
Both count unordered pairs of distinct swapped triples whose common
pair has composition $s$ and whose remaining two elements have
groups $g,j$.

## Exact bounds

All variables together have sum $2048+66+220+495=2829$. For the
equations $Mz=b$, a cost row $c$ and integer weights $w$, the
[certificates](incidence.json) use
$$
 10^{13}cz\le wb-2829\min_j((wM)_j-10^{13}c_j).
$$
With no marks the three upper numerators are as follows.

| Cost | Upper numerator |
|---|---:|
| $O_0-O_3$ | 52193021724075 |
| $O_0+O_3$ | 94935615105345 |
| $21(O_0+O_3)+2(O_1+O_2)$ | 2244000031957208 |

Exchange colors and factors to bound the opposite difference as
well. The difference is divisible by six and has magnitude less
than six, proving $O_0=O_3=d$ and $O_1=O_2=3k$. The next two rows
give $d\le4$ and $42d+12k\le224$.

When $d=0$, each red pair occurs in zero, three or six swaps.
If $k\ge18$, some red pair occurs six times since $15\cdot3<54$.
Mark those two vertices and require this pair type to have count
one. With $O_0=O_3=0$, the bound on $O_1$ has numerator
$534241799403586$, strictly below $54\cdot10^{13}$.

To exclude $d=4$, enumerate the $\binom{20}4=4845$ choices of the
four monochromatic red swaps. Mark any three red vertices. Fix
$O_0=O_3=4$, then impose the counts of red swaps by their numbers of
marked vertices. For four-sets entirely red, impose counts by the
number of marked vertices and the number $|W|$ of swaps below
the four-set. These data follow directly from the chosen four triples.
For each choice try all marks, rejecting it whenever any of four
zero-cost certificates gives a negative upper numerator.

Thirty choices survive. Direct inspection in the checker shows
that every red four-set then has $|W|\le1$. Color exchange gives
the same conclusion for blue four-sets. A fifth certificate uses
the additional equation that no all-blue four-set has $|W|\ge2$.
For each of the thirty remaining red choices some marking makes the
upper numerator negative. This excludes $d=4$.

## Lower bounds

For $d=0$, each mixed swap with two red vertices uses one of at
most $k$ active red pairs, since each such pair has at least three
swapped extensions. Every blue vertex has $m_v\equiv0\pmod3$.
If any such swap occurs, some blue $m_v$ is positive and at most
$k$, giving $k\ge3$. With no swaps the table splits.

For $d=1$, the [ten-swap lower bound](triples12.md) gives $k\ge2$.
For $d=2,3$, let $a_e$ be the number of all-red swaps through a red
pair $e$, and $b_e$ the number of swapped blue extensions. Then
$b_e\equiv a_e\pmod3$ and $\sum_e a_e=3d$. If $d=2$ we have
$b_e\ge a_e$ on every pair. If $d=3$ this can fail only when all
three red triples share $e$, which can happen for at most one pair.
In either case $3k=\sum_e b_e\ge6$.

## Excluding fourteen swaps

The remaining case below sixteen is $d=1,k=2$. Label each color
from zero to five so its unique monochromatic swap is $012$. On the
red side the blue extension count of a pair is one modulo three
inside $012$ and zero modulo three elsewhere. The counts sum to six.
Thus start with one on the three pairs of $012$ and add three on
one arbitrary pair. Enumerate all choices of blue extension sets
of the prescribed sizes, retaining $m_v\equiv r_v\pmod3$ at the
blue vertices. Repeat with colors exchanged.

For each choice on the first side record the six-by-six matrix
of counts modulo three on mixed pairs. A choice on the second
side can match it only if its matrix is the transpose. This gives
81 combinations. Mark the three vertices of each monochromatic
swap. Count swaps by composition, and four-sets by composition
and the residue of the number of odd triples. All 81 combinations
give identical counts.

For this last test use just the original populations with the
known triple states and these extra totals. Their mass is 2048.
The final zero-cost certificate has upper numerator
$-6741218586810$, ruling out the common profile.

Run `python -B incidence.py` with `twelve.py` and `incidence.json`
in the same directory. The checker uses only the standard library.
