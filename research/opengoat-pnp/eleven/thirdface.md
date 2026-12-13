# Three incorrect pairs force both complementary exponents

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

Let $X$ have eleven elements. Suppose $h$ is integer valued with
$0\le h(S)\le |S|$ and the multilinear degrees of $F(S)=2^{h(S)}$
and $G(S)=2^{|S|-h(S)}$ are at most five and six respectively.
Let $A$ be the five red vertices, where the singleton exponent is one,
and $B$ the six blue vertices. Write $(x,y)=(h(S),h(X\setminus S))$.

**Theorem.** If exactly three pairs $P$ have $h(P)\ne|P\cap A|$, their
complementary exponents are $1,1,7$ in some order.

The [three-pair reduction](three.md) shows that all three pairs retain
parity and have complementary exponents one or seven, with at least two
ones. We exclude the branch with three ones. The existence of a table
in the other branch remains open here.

## Placement of blue triples

Use the [six blue links](links.md) and their notation. Thirteen divisions
of the triple inventories by color remain. For each, the blue inputs
through size three all have state $(0,5)$ apart from

* the unique exceptional pair $E$ of state $(2,1)$,
* the triple $H$ of state $(1,6)$,
* $3-l$ triples of state $(1,0)$ and $n+l-1$ of state $(3,2)$.

Run the vertex and pair tests from that argument through the symmetric
multiplicity test, stopping before the separate red graph assignments
used there for $W=6$. In detail, the [checker](thirdface.py) applies
133 new integer inequalities at a marked blue vertex. Of the 4,384
candidate vertex rows, 2,034 pass. Fix $H=012$ and place the lists of
triples and $E$ up to permutations preserving $H$. Keep a placement if
there is a graph $g$ giving the blue pair counts $b_{vw}$, with
compatible vertex rows. Require the same bound $a_v\le W/3+2n$,
the local binary matrix test, $\sum a_v=W$, $\sum u_v=U$ and the
existence of symmetric multiplicities $z_{vw}\le b_{vw}$ with row sums
$y_v$. These are necessary by the link proof. This leaves 225
division and placement combinations, with 120 distinct placements.
For each placement retain a bit for every compatible division.

## Extending to every subset of the six blues

Let $V^c(S)=V(X\setminus S)$ and put

$$
R=(F+F^c)/3,\qquad T=(G-G^c)/3 .
$$

Both are integral by [reflection](ranks.md). Complementation cancels
the highest degree in each numerator, so $R$ has degree at most four
and $T$ at most five. Use the [blue face method](blueface.md) with
the new input states and predecessor checks at every step.

Index each blue quartet by the omitted pair $ij$, and each blue
quintet by the omitted vertex $i$. For $k=|S|$ write

$$
c_i=\sum_{\substack{S\subseteq B\setminus\{i\}\\ k\le3}}(-1)^kR(S),
\qquad
c=\sum_{\substack{S\subseteq B\\k\le3}}(-1)^k(5-k)R(S).
$$

Then

$$
R_i=c_i+\sum_{j\ne i}R_{ij},\qquad R(B)=c+\sum_{i<j}R_{ij}.
$$

The first identity is the vanishing fifth difference. Substitute
it for all six quintets in the vanishing sixth difference. A set of
size $k\le3$ is in $6-k$ quintets and a quartet in two, yielding the
second identity. For each $V=F,T$ also require
$\sum_{S\subseteq B}(-1)^{|S|}V(S)=0$.

Enumerate states $0\le x\le k$, $0\le y\le11-k$ with $x+y$ odd.
For a state let $r=(x+5-y)/2$. The number of odd immediate predecessors
is congruent to $r$ for even $x$ and $k-r$ for odd $x$, modulo three.
On a blue input all these predecessors are blue. Each quartet has at
most seven options after this test. The values of $R$ lie in $[1,48]$
on quartets and $[1,32]$ on quintets and $B$.

The [C++ enumerator](thirdface.cpp) completes one star at a time in
the graph of omitted pairs. At vertices $0,1,2$ the base-seven key
requires agreement with every previously assigned incident edge.
Keep a star precisely when some quintet state gives the required
$R_i$ and predecessor residue. Add each quartet once to the running
sums, when first assigned. At least three quartets remain, so the
partial value of $R(B)$ plus three cannot exceed 32.

The three unassigned edges are $34,35,45$. Loop over at most $7^3$
triangles and precompute four bit sets of admissible completions for
the partial values at $3,4,5$ and $B$. For each vertex the triangle
adds two quartet values and two parity bits. The full set receives
all three values. A partial vertex value outside $[-95,30]$ cannot
reach $[1,32]$ after adding two numbers in $[1,48]$. The corresponding
interval for the full set is $[-143,29]$. All indices after adding
210 lie in the allocated table. Intersect the four bit sets.

For every surviving triangle try each allowed state at $B$ and all
quintet states with the specified $R_i$ and predecessor residues.
Test both remaining alternating sums and the predecessor residue of
$B$. For $j$ unassigned quintets the required sum of their $F$ values
must lie in $[j,32j]$.

## Marking two blue vertices

Use the [population inequalities](parity.md) with blocks of sizes
$(2,5,4)$ for two marked blues, the reds and all remaining blues.
Append the 30 division counts. Impose all counts of states of pure
blue inputs of sizes two to five by size and marked count. The state
on $B$ fixes the state on $A$ with the exponents exchanged.

For a population system $Mz\le b$ with some equality rows, weights
$w$ nonnegative on upper bounds give

$$
wb-1024\min_j(wM)_j\ge0
$$

since $z$ is nonnegative of total mass 1,024. Python checks the
[integer weights](thirdface.json) and separates each expression into
a constant for each division and one term per blue input of size at
least two. There are 57 such inputs. Each term depends on the state,
size and marked count. The checker bounds the largest absolute constant
plus 57 times the largest absolute term by less than $2^{63}$.
The C++ code tries the 263 inequalities on the 15 possible marks,
removing a division whenever a negative sum occurs. The order of the
inequalities may change to try useful ones earlier. Every division is
removed for every face.

The face and case counters fit in 64 bits. A fixed $R$ determines the
unordered pair of exponents by binary expansion, hence at most two
orientations per quintet and for $B$. A crude bound on cases is
$120\cdot13\cdot7^{15}\cdot2^7<2^{63}$.

## Verification

Use Python 3.10 or later and a C++20 compiler in this directory.
Numerical optimization helped find the weights. Verification uses
integer arithmetic and no external libraries.

~~~sh
c++ -std=c++20 -O3 thirdface.cpp -o thirdface
python -u -B thirdface.py ./thirdface
~~~

The final line counts all extended blue faces and all pairings of
such a face with a compatible division.

~~~text
patterns 120 faces 5947378 cases 10254345
~~~
