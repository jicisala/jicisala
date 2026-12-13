# Quartic rigidity from agreement on triples and below

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Suppose $|X|=4+b$, $h$ is integral, $0\le h(S)\le |S|$, $F(S)=2^{h(S)}$, and
$G(S)=2^{|S|-h(S)}$. Assume $\deg F\le4,\deg G\le b$ modulo 63.
Let $A$ consist of the doubled singletons of $F$, and put
$B=X\setminus A$, $s(S)=|S\cap A|$. If $h=s$ through size three,
then $|A|=4$ and $h\equiv s\pmod6$ everywhere.

All coefficient calculations are in the ring modulo 63. We use the
[reflection congruence](nine.md#1-one-face-determines-all-residues) from the degree conditions modulo nine. Its proof also applies with $n=4+b$, replacing the level-four adjacency eigenvalue by $n-8$ and using $2|S|=n-\sum_i\chi_{\{i\}}$. Thus
$$
 h(\bar S)\equiv h(S)+4-2r(S)\pmod6,
$$
where $r$ counts deletions changing the exponent parity and the
complement is taken in $X$.

## The quartic discrepancy

Let $R(S)=F(S)-F(\bar S)$. The quartic terms cancel. Through size
three we have $r=s$ and $R=2^s-2^{4-s}$. Interpolation by multilinear
coefficients therefore gives
$$
 R=-15+9s-3\binom{s}{2}+3\binom{s}{3}.
$$
On a four-set only $s=2$ allows an exponent different from $s$.
Indeed the formula gives the five values $-15,-6,0,6,15$. Two powers
from $1,2,4,8,16,32$ have a difference of magnitude at most 31, so
the residue specifies the integer difference uniquely. A nonzero
difference determines the two powers by factoring out its exact
power of two.

If there were five elements of $A$, all subsets of that five-set
through size four would be standard. The degree bound on $F$ forces
$F=32-1=31$ there, since the coefficient of degree five of
$\prod_{i=1}^5(1+x_i)$ is one and has to be subtracted. But 31 is
not a power of two modulo 63. Thus $|A|\le4$. By reflection
$R(X)=15$, forcing $|A|=4$.

Put $z_A=2^s$ and $D=F-z_A$. Its only possibly nonzero coefficients
are on two elements of each part. Write these as $d_{ij;uv}$ with
$i,j\in A$ and $u,v\in B$. Choose the representatives
$$
 d_{ij;uv}\in\{-3,-2,0,4,12\},
$$
obtained by subtracting four from the possible values on that four-set.
Since $R=z_A-z_A(\bar S)$ throughout, $D(S)=D(\bar S)$. Comparing
cubic coefficients yields
$$
 \sum_{j\in A\setminus\{i\}} d_{ij;uv}=0,\qquad
 \sum_{v\in B\setminus\{u\}} d_{ij;uv}=0\pmod{63}.
$$

## A graph on the second part

The first sum has only three terms and vanishes as an integer.
Its entries must all vanish or be $-2,-2,4$ in some order. For a fixed
pair $uv$, if any entry is nonzero, all four vertices in $A$ see
nonzero entries. The edges of weight four then form a perfect
matching on $A$, and the other edges have weight $-2$.
Call $uv$ active and color it by that matching, one of three colors.

Two active edges in $B$ sharing a vertex cannot have the same color.
To see this, take a triangle containing these edges. For each of the
two other colors choose an $A$-pair of that color. At the union of
the $A$-pair and the triangle we get
$$
 F=4-2-2+d
$$
with $d$ the entry on the third edge. Of $0,-2,4$ only four is
allowed, so the third edge would have to be both other colors.
Likewise, two active edges of different colors force the third edge
active with the remaining color.

Hence active components are cliques on at most four vertices.
The second coefficient sum at each active vertex has at most three
nonzero terms and vanishes exactly. For a color present there the
sum contains a four, so it must also contain two entries $-2$.
Every nontrivial component is therefore a four-clique.

## Using the other factor

There cannot be two nontrivial components. Take an edge from each
and an $A$-pair of a color different from both. At these six vertices
we obtain $F=4-2-2=0$, impossible. If one component remains, delete
all isolated $B$ vertices. The table $F$ is independent of them
modulo 63, so $G$ factors off their standard factors $1+x_i$.
Extracting the product of those bits leaves $\deg G\le4$ on the eight
remaining vertices.

On that cube $G-z_B$, where $z_B(S)=2^{|S\cap B|}$ and $B$ is now
the four-clique, vanishes through size three and on unbalanced
four-sets. Its coefficients on balanced four-sets are $-2$ when
$d=4$ and $4$ when $d=-2$, by the product identity. Fix a $B$-edge
and three vertices in $A$. Their three $A$-pairs include exactly one
edge in the matching for the $B$-edge. Thus $D=4-2-2=0$ on this
five-set, so the actual discrepancy of $G$ vanishes. Its degree-four
expansion instead gives $-2+4+4=6$, a contradiction.

No active edge exists. Thus $D=0$ and the order of two modulo 63
proves the assertion.
