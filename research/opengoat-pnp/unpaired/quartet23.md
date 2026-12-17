# Triple parity and up to 23 quartet parity errors at caps five and five

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this computer-assisted argument and its verifier.
This note has not undergone peer review or Lean verification.

Let $|X|=10$ and $0\le h(S)\le |S|$ be integral. Suppose both
$F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear membership
degree at most five modulo 63. A point is red when its singleton
exponent is one and blue otherwise. Write $A,B$ for the color classes
and $s(S)=|S\cap A|$. Mark a set when $h(S)\not\equiv s(S)\pmod2$.

**Theorem.** Suppose there are no marked triples and at most 23 marked
quartets. Then $|A|=5$ and $h(S)\equiv s(S)\pmod6$ everywhere. There
are no checks on pairs and no restriction on how many triple values
are wrong by two.

In particular, in a nonstandard table with correct triple parity
there must be at least 24 marked quartets. This restriction can
be combined with the [bounds on erroneous triple values](sparse55.md).
It leaves the case of unrestricted quartet errors open.

## 1. Signed degrees on eight points

By [summing the signs on triples](star55.md#counting-pure-triples)
we have five points of each color. If no pair is marked, the
[pair and triple parity theorem](parity23.md) applies. We therefore
search only for tables with at least one marked pair.

Put $c_i=-1$ on reds and $+1$ on blues. Let $q_S$ be the indicator of
a mark. Both $(-1)^h$ and $(-1)^s$ have zero neighbor sum modulo
three by [the level-five argument](../frontier/balanced.md#reflection).
Their difference is $q_S\prod_{i\in S}c_i$ in that field. At a
singleton this gives $\sum_{j\ne i}c_jq_{ij}=0$.

Fix a pair $ij$. Marked quartets through it give a graph on the
remaining eight points, joining $k,l$ when $ijkl$ is marked.
Give that edge the sign $c_k c_l$. At each triple $ijk$ the
neighbor equation, multiplied by $c_i c_j$, gives its prescribed
signed degree at $k$,
$$
 \sum_{l\notin\{i,j,k\}}c_kc_lq_{ijkl}
 =-q_{ij}-c_jc_kq_{ik}-c_ic_kq_{jk}\pmod3.               \tag{1}
$$
This formula uses all 45 pairs, including unmarked ones.

For each pair type (zero, one or two reds) order the eight remaining
points with reds first, preserving the original order. Use lexicographic
edge order. For every suffix of the 28 edges and each of the $3^8$
possible target vectors, compute the minimum number of edges needed.
The empty suffix has minimum zero at the zero vector and infinity
elsewhere. With a new first edge, either skip it or count one and
subtract its sign at its two endpoints before consulting the shorter
suffix. The [checker](quartet23.cpp) uses 200 for infinity, larger
than six times the budget.

For the full suffix denote the minimum by $m_{ij}$. Every marked
quartet containing $i$ counts for three pair graphs through $i$.
Summing over vertices, a lower bound on the number of marked quartets
is therefore
$$
 \left\lceil \frac14\sum_i
          \left\lceil\frac13\sum_{j\ne i} m_{ij}\right\rceil
 \right\rceil .
$$

## 2. The remaining parity patterns

The first part of the checker repeats the
[pair graph enumeration](sparse55.md#enumeration). Join two points
when the pair exponent is one. The marks are its differences from
the complete bipartite graph. For each color take a least graph code
under its 120 permutations, using lexicographic pair order from the
low bit. Use nondecreasing codes under factor exchange. Inside a color,
the degree at each point must agree modulo three with the number
of missing mixed edges there by the singleton equation. Try all
admissible first four rows of the missing-edge matrix, force its last
row by the column residues, and check the final row sum. Retain the
lexicographically least sequence of row masks under automorphisms
of the two color graphs. This gives 32,534 graphs.

Of the graphs with at least one marked pair, 44 pass the lower bound.
For each, traverse the 210 quartets in lexicographic order and try
each as marked or unmarked. For any fixed pair this induces exactly
the lexicographic edge order used in Section 1, since adjoining the
same two fixed points preserves the order of equal-sized subsets.
Maintain the remaining target and suffix for each pair. Only six
pairs change at each step. If $n$ marks have already been placed,
the sum of the remaining minima must be at most $6(23-n)$, since
each further mark counts in six graphs.

This leaves 21 patterns satisfying (1). Identify two patterns on the
same pair graph only when permutations preserving both color graphs
and the missing-edge matrix carry one set of marks to the other.
Four remain, having 12, 16, 21 and 22 marked quartets. For the
22-mark case exchange factors and colors to reduce the next search.
The actual exponents need not have any of the symmetries used to
reduce the parity data.

## 3. Separating pure and mixed contributions

Write $P=F+F^c$, $Q=G+G^c$, where $c$ complements the input.
These are symmetric quartics modulo 63. Write $\delta P,\delta Q$
for discrepancies from the corresponding quartics of the standard
split. Both vanish through singletons. Use
$$
                      D=5(\delta P-\delta Q)\pmod7.
$$
The normalization makes $D=1$ on every incorrect blue pair.
All entries can be computed by [reflection](../frontier/balanced.md#reflection).
On an $m$-set of exponent $x$ with $o$ odd immediate predecessors put
$$
 r=\begin{cases}o&x\text{ even},\\m-o&x\text{ odd},\end{cases}
 \qquad y=(x+5-2r)\bmod6 .
$$
Then $(P,Q)=(2^x+2^y,2^{m-x}+2^{10-m-y})$ modulo 63. For the
standard pair of values take $x=r=s(S)$ and $y=5-s(S)$.
The parity data through quartets suffice to compute $o$ even at
size five.

Apply the [quartic incidence identity](sparse55.md#quartets-at-a-monochromatic-triple)
to every triple $T\subset B$. Write $U_i$ for the sum of $D$ on
blue pairs through $i$ and $V_i$ for the sum on mixed pairs through
$i$. Transpose the mixed terms to obtain
$$
\begin{aligned}
 &\sum_{T\subset K\subset B,\ |K|=4}D(K)-5D(T)
       -\sum_{T'\subset B,\ |T'|=3,\ |T'\cap T|=2}D(T')\\
 &\qquad +3\sum_{J\subset T,\ |J|=2}D(J)+\sum_{i\in T}U_i\\
 &=\sum_{J\subset T,\ |J|=2}\sum_{a\in A}D(J\cup\{a\})
    -\sum_{a\in A}D(T\cup\{a\})-\sum_{i\in T}V_i
                           \pmod7 .                       \tag{2}
\end{aligned}
$$
The two sides form ten-entry vectors that can be computed independently.
For completeness the starting identity is $2d_T+\sum_{K\supset T,\ |K|=4}d_K=0$
for membership coefficients of $D$, by complement symmetry.
In the seven fourth coefficients, the raw discrepancy at $T$ occurs
seven times and every neighboring triple occurs once, all negatively.
An internal pair occurs seven times and a pair meeting $T$ once
occurs once, positively. Adding $2d_T$ gives (2).

**Mixed side.** The necessary values of $D$ from reflection are

| Mixed set | Exponent choices | $D$ in the same order |
|---|---|---|
| Pair | $0,1,2$ | $5,0,2$ |
| Triple with one red, $o=0$ or $3$ | $1,3$ | $4,5$ |
| Triple with one red, $o=1$ | $1,3$ | $2,3$ |
| Triple with one red, $o=2$ | $1,3$ | $0,0$ |
| Quartet with one red | $0,1,2,3,4$ | $3,0,2,0,3$ |

Try zero and two on each missing mixed edge. All other mixed pairs
have exponent one. For each blue pair $J$, the five mixed triples
extending it have exponents one or three. Call one of them active
when changing its exponent to three increases $D$ by one. The sum
of the five contributions is their sum at exponent one plus the
number of active triples at exponent three. Thus simply try every
count from zero through the active total. For every marked one-red
quartet record whether its exponent is two. All other options on
such a quartet contribute three. Unmarked one-red quartets contribute
zero. Store every resulting record indexed by the right-hand vector
of (2), using ten base-seven digits and retaining all ties.

**Blue side.** Enumerate exact exponents on blue pairs, triples,
quartets and the five-set, trying every choice in range with the
known parity through size four. For either $R=\delta P$ or
$R=\delta Q$ on a set $S$, let $R_j(S)$ be the sum of its raw
values on the contained $j$-sets. On every five-set require
$$
             R(S)=R_4(S)-R_3(S)+R_2(S)\pmod{63},           \tag{3}
$$
which is its vanishing fifth coefficient. For $S=B$ the checker
indexes quartet and five-set assignments by $R(S)-R_4(S)$ for
both quartics and compares these with $R_2(S)-R_3(S)$.
For each survivor compute the left vector of (2) and retrieve
all matching mixed records.

## 4. Tests with one more point

For each match add one red $a$ at a time to $B$. In the ten mixed
triples allow either exponent except that an active triple must
use one if its recorded count is zero and three if that count equals
the active total. At an intermediate count either is possible for
this particular red. For the ten mixed quartets, try precisely the
exponents of the prescribed parity and recorded status. This means
one or three if unmarked, and either two alone or the options zero
and four if marked.

Test (3) on each of the five mixed five-sets. Its exponent ranges
from zero through five. The checker precomputes, for each omitted
blue point and each trial exponent, the required discrepancy minus
the contributions of the four mixed quartets there. It indexes
the labeled mixed quartet assignments by this difference for the
two quartics. The target for lookup is the pure quartet contribution
minus the triple sum plus the pair sum. Require the same quartet
assignment to pass all five tests.

On $S=B\cup\{a\}$ require also
$$
            R(S)=R_4(S)-2R_3(S)+3R_2(S)\pmod{63}.          \tag{4}
$$
This follows by summing (3) on the six five-sets and substituting
into the vanishing sixth coefficient. To compute the left side try
every exponent $y$ of the prescribed parity on the complementary
all-red quartet. Its four predecessors are odd, so reflection
determines $x=h(S)\bmod6$. The standard values at $S$ are
$P_0=18$, $Q_0=33$.

Since every genuine table restricts to such assignments, it is safe
to test reds separately, even if some local choices would be mutually
inconsistent. Process reds by decreasing number of missing mixed
edges, preserving the original order within ties. The counts below
give pure blue assignments passing (3), mixed records, matches in (2),
and the numbers of matches still possible after successive reds.

| Quartet marks | Blue | Mixed | Matches | After each red |
|---:|---:|---:|---:|---|
| 12 | 15,346,228 | 8,192 | 1,126 | 0, 0, 0, 0, 0 |
| 16 | 2,957,074 | 2,097,152 | 51,892 | 108, 0, 0, 0, 0 |
| 21 | 15,346,228 | 6,291,456 | 446,382 | 168, 0, 0, 0, 0 |
| 22 | 11,382,156 | 32,768 | 4,288 | 48, 24, 0, 0, 0 |

Every nonempty pattern of marked pairs under the hypotheses has
therefore been excluded. Applying the pair and triple parity theorem
proves the claim.

## Reproduction

Compile [quartet23.cpp](quartet23.cpp) using C++17 with optimization
and run it without arguments. The program is single-threaded and uses
only the standard library. Compare with [the reference output](quartet23.txt).

~~~sh
c++ -O3 -std=c++17 quartet23.cpp -o quartet23
./quartet23
~~~
