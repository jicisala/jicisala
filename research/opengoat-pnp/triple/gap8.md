# Omitting fourteen triple checks with eight blues

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Under the [quartet hypotheses](quartets0.md) with $b=8$, there
are five reds and eight blues. Assume all four-sets have correct
parity. The following extra tests suffice to force an exact split.

* Check any 135 of the 140 triples with one red.
* Check any 47 of the 56 all-blue triples.

Indeed the argument below proves that every triple with at most
one red is ordinary. Then [the marked-pair classification](marks.md)
proves the result. No information is required about the triples
with two or three reds.

## The possible all-blue families

Let $\mathcal L$ be the active all-blue triples and $K_i$ the graph
on the blues whose edges are the pairs active with red $i$.
Put $h_0=|\mathcal L|\le9$ and $m=\sum_i|K_i|\le5$.
The neighbor sum at a blue pair $E$ gives
$$
 \deg_{\mathcal L}(E)\equiv\sum_i [E\in K_i]\pmod3 .
$$
Hence $3\mid m$ by summing over pairs, so $m=0$ or $3$.
Let $r_E$ be the least nonnegative residue of this degree.
Then $\sum_E r_E\le3$.

For a blue vertex $v$ occurring in the family, write $a_v$ for
its triple degree and $r_v=\sum_{E\ni v}r_E$. The link of $v$ is
a simple graph with $a_v$ edges whose vertex degrees are the
pair degrees through $v$. In particular $r_v\le3$,
$r_v\equiv 2a_v\bmod3$ and $\sum_v r_v\le6$.

A link with at most five edges has maximum degree at most five,
so its residue sum equals twice its edge count minus three times
the number of vertices of degree at least three. With two edges
the sum is four. With four edges at most one vertex has degree at
least three, as two would require at least five edges. With five
edges at most two can have degree at least three, since three
would require at least $9-3=6$ edges. These cases exceed the
limit on $r_v$. Thus the only possible positive $a_v$ below six
are one and three. In particular $r_v=1$ implies $a_v\ge8$.

With three edges the link must be a star, giving $r_v=3$.
Thus the entire residue sum on pairs comes from the three edges
joining $v$ to the leaves of this star. Each leaf has residue
sum one and triple degree at least eight. The center also has
triple degree at least three. This would give
$\sum_v a_v\ge3+3\cdot8+3>27$, impossible.

If a used vertex has $r_v=0$, its link has at least four nonisolated
vertices, all of degree at least three. These four vertices and
$v$ have triple degree at least six each, exceeding the same
budget. If a used vertex has $r_v=1$, its at least eight incident
triples require at least six used vertices, since $\binom42<8$.
All used vertices now have positive residue sum, so they must be
exactly six and all have residue sum one. Again this is impossible.
Thus every used vertex has $r_v\ge2$. At most three vertices occur,
so $\mathcal L$ is empty or consists of one triple.

## Comparing faces on seven blues

Some $K_j$ is empty because $m\le3$. For any red $i$ put
$P^i(Y)=F^c(\{i\}\cup Y)-F(\{i\}\cup Y)$ over $\mathbf F_7$.
The [small-input table](mark11.md#single-red-faces) for this
polynomial is independent of $b$ when $b\equiv2\pmod3$.
For $Q=P^i-P^j$ the degree is at most four. It vanishes on
blue layers zero, one, four and seven, and therefore on any
seven-set $Y$ the values satisfy
$$
 \sum_{T\subset Y,\ |T|=3} Q(T)
 =2\sum_{E\subset Y,\ |E|=2} Q(E).                     \tag{1}
$$
Indeed degree-four interpolation at size seven gives multipliers
$6,-3$ on the pair and triple sums.

Suppose $\mathcal L$ is empty but $m=3$. By the pair congruences,
three graphs contain the same single edge $E$, and two are empty.
Take a red $i$ with this edge. Then $Q(E)=w\in\{1,4\}$ and
the only nonzero triple values are the six values on extensions
of $E$, each in $\{1,2\}$. Deleting each of the six possible
extra vertices from the eight blues, (1) says any five of these
values sum to $2w$ modulo seven. All six must agree. But neither
$5$ nor $10$ equals $2$ or $8$ modulo seven.

Finally suppose $\mathcal L=\{T_0\}$. The three edges of $T_0$
must each occur in exactly one of the five graphs. Pick $i$ with
one edge if possible, and otherwise take the red having all three.
These cases exhaust the partitions of three. Let $k=1$ or $3$
be this graph's size. For an edge $E$ of $K_i$ put $w_E=Q(E)$.
On $E$ with an outside vertex $v\notin T_0$ write
$x_{E,v}=Q(E\cup\{v\})\in\{1,2\}$. The only other possible
nonzero triple value is $z=Q(T_0)$.

Delete the point of $T_0$ opposite $E$. Equation (1) gives
$\sum_v x_{E,v}=2w_E$ modulo seven. As an integer each row sum
is eight or nine. Instead delete an outside vertex $v$. Subtract
the row equations to obtain $\sum_E x_{E,v}=z$ modulo seven.
The five column sums are therefore equal as integers since each
is between $k$ and $2k$.

For one row its sum eight or nine cannot be divisible by five.
For three rows their total between 24 and 27 must be 25 and
$z=5$ modulo seven. But the two faces at $T_0$ both have
$K(T_0)-L(T_0)\equiv-1\pmod3$, so each has value three or six.
Their difference cannot be five. This finishes the proof.
