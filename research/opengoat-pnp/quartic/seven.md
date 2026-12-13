# At most four doubled singletons for quartic caps, in every dimension

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ be a finite set of size $n=4+b$. The input is an integer
$0\le h(S)\le |S|$ at each $S\subseteq X$. Write $F(S)=2^{h(S)}$,
$G(S)=2^{|S|-h(S)}$. Assume the multilinear degrees of $F,G$ are
at most $4,b$, respectively, over the integers. Color a coordinate red
if its singleton doubles $F$ and blue otherwise.

**Theorem.** The number $p$ of red coordinates is either one or four.
The proof uses a finite calculation independent of $n$. Neither
the number of blue coordinates nor the behavior of any pair is assumed.

## The obstruction on seven coordinates

For any table $H$, put $H^c(S)=H(X\setminus S)$. The
[height theorem](../mixed/eight.md) gives $h\le8$.
By the [reflection law](../unpaired/nine.md#1-one-face-determines-all-residues)
and the [level-four adjacency identity](../mixed/cross.md),
$p\equiv4\pmod3$. It suffices to exclude seven red coordinates.

Fix any seven of them, supposing they exist. For subsets $S$ of these
coordinates use the state $(x,y)=(h(S),h(X\setminus S))$.
The complement here and throughout uses the **whole** ground set.
The following are necessary conditions on this smaller table.

* For $k=|S|$ use $0\le x\le k$ and $0\le y\le8$. Fix $x=1$
  at each singleton. Even when $n-k$ is small, we allow $y$ up to
  eight for the test.
* With $j$ the number of immediate predecessors with odd first
  exponent, put $r=j$ for even $x$ and $r=k-j$ for odd $x$.
  Require $y\equiv x+4-2r\pmod6$.
* The table $F=2^x$ has degree at most four, and
  $R=(F-F^c)/3=(2^x-2^y)/3$ is an integer table of degree at most
  three. Indeed reflection gives integrality and complementation
  preserves the leading degree-four terms.

Only subsets through size six will be needed. We impose no
constraints on how the degrees of the quotient behave after restriction.

## Choosing the first four coordinates

For each **ordered** selection of four of the seven, encode the states
on its subsets by $16x+y$ in increasing bit-mask order from 0 to 15.
Pick a selection with lexicographically least word $a$. Call it the base.
For another red coordinate $i$ its column records the 16 analogous
states on $S\cup\{i\}$ for $S$ contained in the base.

The [checker](seven.cpp) enumerates all base states and columns in
increasing mask order. To test degree, subtract from the value the
sum of coefficients at proper subsets and require the resulting
coefficient to vanish above the cap. For the base, compare with all
24 permutations. For a column, compare $a$ with every word obtained
by replacing one base coordinate by $i$, in all orders. Discard the
column if any replacement has a smaller word. An early version of
this test compares each new pair with entry 3 of $a$. Every pair can
occupy this position and all earlier entries are fixed. Ties are kept.

## Pair test

For two columns $i,j$ and $V$ equal to $R$ or $F$ set
$$
 d_V(S)=V(S\cup\{i,j\})-V(S\cup\{i\})-V(S\cup\{j\})+V(S).
$$
Its degree on the base is at most one for $R$ and two for $F$,
because both extra coordinates are removed from each retained
monomial. For $m=|S|$ the required relations are
$$
\begin{aligned}
 d_R(S)&=\sum_{u\in S}d_R(\{u\})-(m-1)d_R(\varnothing)
 &&(m\ge2),\\
 d_F(S)&=\sum_{e\subseteq S,\ |e|=2}d_F(e)
 -(m-2)\sum_{u\in S}d_F(\{u\})
 +\binom{m-1}{2}d_F(\varnothing)
 &&(m\ge3).
\end{aligned}
$$
These follow by expanding a polynomial from its values up to its
degree. Enumerate states at $S\cup\{i,j\}$ in mask order, testing
reflection and these formulas. At $m\ge3$, $F$ and $R$ together
determine the state uniquely if it exists.

The implementation first does this on each of the four three-coordinate
restrictions of the base. It stores choices at $m=0,1,2$ as positions
in the lists ordered by $16x+y$, using three bits per index. The
respective list lengths are at most five, six and five, where the
last list uses the forced $R$. It uses common tables for equal
restrictions up to permutation. A pair of projections needs a table
entry only if both occur in the same restriction of the same base.

Translate all four lists back to base labels and join on overlaps.
Agreement of lower-rank choices ensures that indices on an overlap
refer to the same list, since the parity count and any forced $R$
are then common. Finally recheck the joined choices on the full
base, including $m=4$. All actual pairs pass these tests.
The operations are detailed further in the [ten-variable proof](../mixed/red46.md),
where an additional equation for the quotient was used.

## Conclusion and reproduction

Make a graph on the columns with an edge for a compatible unordered
pair. Include loops, since two distinct coordinates can give identical
columns. Permutations preserving $a$ act on the columns. To cover all
unordered pairs, move the member with larger orbit minimum to that
minimum and try every partner having smaller or equal orbit minimum.
Restore every image of each successful pair.

For each edge $i\le j$ and each edge $j\le k$ test for the edge
$i\le k$. This includes all repetitions. The three unchosen red
coordinates would have to provide such a triple in some order.

| Stage | Count |
| --- | ---: |
| Four-coordinate bases | 43,321 |
| Bases with at least one column | 20,220 |
| Columns after the replacement test | 547,837 |
| Distinct tables on three base coordinates | 175 |
| Direct pair tests | 33,546,999 |
| Compatible unordered pairs including loops, after restoring permutations | 24 |
| Compatible three-column multisets | 0 |

This contradiction excludes seven red coordinates for every $b$.
The computation only enumerates necessary conditions. In particular
there is no assumption that a surviving pair extends to all seven
coordinates. The remaining case of one red coordinate must be
investigated separately.

The [output](seven.txt) can be reproduced with a C++17 compiler and
no input files. The optional argument sets the number of threads.

~~~text
g++ -std=c++17 -O3 -pthread seven.cpp -o seven
./seven 4
~~~
