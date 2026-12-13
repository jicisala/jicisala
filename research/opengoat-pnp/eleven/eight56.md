# Pair restrictions with eight red vertices and height at most eight

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the argument and checked the integer certificates.
This research note has not undergone peer review or formal verification.

Let $|X|=11$, with integer $0\le h(S)\le |S|$ and multilinear degrees
of $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ at most five and six.
Suppose the set $A$ of vertices of singleton exponent one has size eight
and $h\le8$ throughout the cube. The other three vertices form $B$.
This is one of the alternatives in the [height theorem](../higher/flowproof.md).
Write $i=|S\cap A|$, $k=|S|$, $x=h(S)$ and $y=h(X\setminus S)$.
Call a pair changed if $x\ne i$.

**Theorem.** At least two pairs are changed. If exactly two are changed,
both are red pairs, with states $(0,1)$ and $(0,7)$. More generally,
one of the following holds.

* Some pairs change parity. At least four do so. If all red pairs
  retain parity then at least nine pairs change parity.
* All pairs retain parity. Between two and eight pairs are changed,
  including at least one red pair. At least one changed pair has
  $y=7$. The possible counts are further restricted by the checker.

In particular if all red pairs have $x=2$, at least nine other pairs
must change parity. These are necessary conditions only.

## The graph of parity changes

Draw an edge whenever $x-i$ is odd on a pair. At each vertex the
number of graph edges to vertices of its own color and the number
to vertices of the other color are congruent modulo three. Indeed,
the [neighbor law](../general/README.md#1-proof-of-the-reflection-lemma)
says that the number of opposite-parity neighbors of any input is
five modulo three. At a singleton the reference exponent $i$ has
eight such neighbors. Each graph edge changes that count by one,
with opposite signs for the two kinds of edges.

A vertex cannot have degree one. A nonempty graph on at most three
edges would be a triangle and each vertex would have exactly one
neighbor of each color, impossible. If there are no red-red edges,
every red vertex has either zero or all three blue neighbors. Let
$w$ count the red vertices having all three. All blue degrees within $B$ are equal to
$w\bmod3$. This common degree cannot be one on three vertices.
In a nonempty graph $w=2$ gives six mixed edges and three blue
edges, and $w\ge3$ already gives at least nine mixed edges.

## The population equations

For the rest of the proof suppose all pairs retain parity. Use the
[height and incidence equations](../higher/flowproof.md) for blocks of a single
color. The states are $(S,x,y)$ where here $S$ denotes the vector
of block counts and $\sum S_j=k\le5$. In every stratum require total
population $\prod_j\binom{P_j}{S_j}$ for block sizes $P_j$.
Require $x+y$ odd, the singleton values and the reflection formula
through triples. In detail,
$$
 r=(x+5-y)/2,\qquad
 \#\{\text{odd immediate predecessors}\}
 \equiv\begin{cases}r& x\text{ even},\\k-r&x\text{ odd}\end{cases}
 \pmod3 .
$$
The predecessor count is zero through singletons, $i$ at a pair,
and $i(3-i)$ at a triple since precisely the mixed pairs are odd.
Apply both incidence inequalities from the height theorem for every
stratum and direction.

The degree equations are those of the [all-red proof](../higher/allred56.md).
Use $R=(F+F^c)/3$, $T=(G-G^c)/3$, with superscript $c$ indicating
complementation. For each $F^r R^s G^u T^v$ with
$0<d=5r+4s+6u+5v<11$ and each binomial multiplier
$\prod_j\binom{S_j}{J_j}$ of degree below $11-d$, set the full
alternating sum to zero, including both members of every complementary
pair. The checker needs no symmetry assumption.

Let $M$ be the column matrix of these tests with right side $b$.
Equality rows come first, followed by the inequalities in the
direction $\le$. Fix some columns $L$ with candidate counts $z$,
and let $N$ denote the remaining columns. Every integer row vector
$w$ with nonnegative weights on the inequalities gives
$$
 wLz\le wb-1024\min(0,\min_j(wN)_j).
$$
This follows from nonnegative populations of total mass $1024$
over the retained half of the cube. The [checker](eight56.py)
applies [48 vectors](eight56.json) using Python integer arithmetic.

## Classifying changed pairs

By reflection the mixed pairs all have state $(1,4)$. Red pairs
have state $(2,3)$ unless changed to $(0,1)$ or $(0,7)$. Blue pairs
have state $(0,5)$ unless changed to $(2,1)$ or $(2,7)$.
Record the counts of the two changes in their stated order for
blue pairs first and then red pairs.

1. Use two blocks of sizes eight and three. There are
   $\binom52\binom{30}2=4350$ possible count vectors. The first
   32 certificates leave 108. Each has one to eight changes and
   at least one with $y=7$. The only single change would be a red
   $(0,7)$. Two changed red pairs with no other change must have
   one of each type.
2. The only remaining vector without a red change has one blue
   $(2,1)$ and two blue $(2,7)$. Distinguish the three blue vertices
   individually and assign each pair by the blue vertex it omits.
   Try all seven states of the blue triple from $L_0$ below.
   Three vectors exclude them all.
3. Two changes, one of each color, have only two candidate vectors.
   Use four blocks consisting of each changed pair and the other
   vertices of each color. Fix both changed pairs and all other pairs.
   Two certificates exclude both possibilities.

## The single changed red pair

Let $e$ be the sole changed pair, with state $(0,7)$. Take blocks
$e,A\setminus e,B$ of sizes two, six and three. The triple lists
from reflection are
$$
\begin{aligned}
 L_0&=((0,5),(1,0),(1,6),(2,1),(2,7),(3,2),(3,8)),\\
 L_2&=((0,1),(0,7),(1,4),(2,3),(3,0),(3,6)).
\end{aligned}
$$
Here $L_0$ is for a triple of one color and $L_2$ for a mixed triple.
Choose the state of $B$ in $L_0$. Choose the population $q$ of the
three blue extensions of $e$ in $L_2$ and $r$ of its six red
extensions in $L_0$. The number of odd extensions must be divisible
by three by the neighbor law at $e$, since both deletions are odd.

Of 120,792 choices satisfying this condition, nine vectors leave
three. In each, $B$ has state $(0,5)$ and $q=(0,1,0,0,0,2)$.
The remaining $r$ are
$$
 (1,0,4,0,1,0,0),\quad
 (3,0,1,0,2,0,0),\quad
 (5,0,0,0,0,0,1).
$$
Separate the unique blue vertex extending $e$ to $(0,7)$ from the
other two, which extend it to $(3,6)$. Impose the fixed extensions
and try the three choices again with blocks of sizes two, six, one
and two. The last two certificates exclude all three, proving the theorem.

Run with Python 3.10 or later using only its standard library.

~~~sh
python -B eight56.py
~~~
