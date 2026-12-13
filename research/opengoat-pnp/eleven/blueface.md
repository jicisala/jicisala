# The six blue coordinates exclude two exceptional red pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume the eleven-coordinate problem with caps five and six, five
red vertices $A$ and six blue vertices $B$. Suppose every pair $P$
satisfies $h(P)\equiv|P\cap A|\pmod2$.

**Theorem.** If exactly two pairs satisfy $h(P)\ne |P\cap A|$, they
cannot both be red.

## Triple counts

The [same-color reduction](same.md) leaves two disjoint red pairs
of state $(0,1)$. As there, the state of $S$ is
$(h(S),h(X\setminus S))$. Repeat the joint test from that reduction
with blocks of sizes $(2,2,1,6)$, one for each pair followed by the
remaining red vertex and all the blue vertices. The [joint checker](disjoint.py)
with its [weights](disjoint.json) takes 438 compatible joins of the
80 surviving individual rows to 86 rows.

Ignoring the two lists of extensions gives just five distinct divisions.
Write $k$ for the number of blue triples in state $(3,2)$. The tables
below give all the counts. A blank possibility has count zero.

| Triple colors | $(0,5)$ | $(1,6)$ | $(2,1)$ | $(3,2)$ |
|---|---:|---:|---:|---:|
| Red only | $k$ | 0 | 6 | $4-k$ |
| Blue only | $17-k$ | 3 | 0 | $k$ |

| Triple colors | $(0,1)$ | $(1,4)$ | $(2,3)$ |
|---|---:|---:|---:|
| Two red | $a$ | $b$ | $60-a-b$ |
| One red | $15-a$ | $66-b$ | $a+b-6$ |

The five choices of $(k,a,b)$ are
$(0,13,24),(0,15,27),(1,12,12),(1,14,15),(2,15,6)$.

In the last case the two odd all-red triples cover at least five
red pairs. Each such pair has one or two odd red extensions. The
total number of odd extensions of each red pair is divisible by
three by the neighbor law. Thus at least $3\cdot5-2\cdot3=9$
odd extensions by blue vertices are needed, whereas $b=6$.

## Restriction to the blue coordinates

Use
$$
 R=(F+F^c)/3,\qquad T=(G-G^c)/3,
$$
where complementation is in all eleven coordinates. Both functions
are integral by reflection. Complementation cancels the highest
degree in each numerator, giving degrees at most four and five
respectively. On subsets of $B$, the triples in state $(1,6)$
have $(F,R,T)=(2,22,0)$ and those in state $(3,2)$ have
$(8,4,-21)$. All other inputs through size three have state $(0,5)$.

Index each blue quartet by the two omitted blue vertices and each
blue quintet by the single omitted vertex. Write $R_{ij}$ and
$R_i$ for the respective values. Let $n_i,l_i$ count the blue triples
in states $(1,6),(3,2)$ avoiding $i$. Then
$$
 R_i=\sum_{j\ne i}R_{ij}-44-11n_i+7l_i,
 \qquad R(B)=\sum_{i<j}R_{ij}-220+14k.
$$
Indeed $R-11$ vanishes through size two. Its coefficients on triples
are the values there, and on quartets they are its values minus the
sum on the contained triples. Summing these coefficients on a quintet
subtracts each triple once from the sum of the quartet values of
$R-11$. On all six coordinates each triple is subtracted twice.

Write $U_j$ for the sum of a function $U$ on blue $j$-sets.
The two degree-five conditions imply
$$
 F_4+F(B)-F_5=13+7k,\qquad
 T_4+T(B)-T_5=21-21k.
$$
These follow by setting the alternating sums on the six coordinates
to zero. In particular $F_3=20+3+7k$ and
$(T_0,T_1,T_2,T_3)=(-21,-60,-60,-21k)$.

## Exhaustive extension

Choose three distinct blue triples of state $(1,6)$ and then $k$
others of state $(3,2)$. Remove repetitions under all $6!$ permutations.
There are seven representatives at $k=0$ and 48 at $k=1$.

At rank $j$ list states $(x,y)$ with
$0\le x\le j$, $0\le y\le11-j$, and $x+y$ odd. At rank four
require the [predecessor residue](../higher/flowproof.md) to
match the number of odd contained triples modulo three. There are at
most seven options for each omitted pair. Their $R$ values lie in
$[1,48]$. At ranks five and six the range is $[1,32]$.

The [enumerator](blueface.cpp) uses the following steps.

1. Visit vertices $0,1,2$ in order. At each choose states on all five
   incident edges of the omitted-pair graph, agreeing on edges already
   specified. For each vertex group the lists by the earlier choices
   as base-seven digits. Require the resulting $R_i$ to be attained
   by a quintet state. Add each edge to the running sums at its first
   endpoint. The total quartet sum of $R$ is at most $252-14k$ and
   there are still at least three edges of value at least one.
2. Only the triangle on $3,4,5$ remains. Enumerate all its at most
   $7^3$ assignments. For each of the three missing $R_i$ and $R(B)$,
   the choice adds a known amount to a partial value. For every allowed
   final value, set the bit for this assignment at the corresponding
   partial value. Intersection of the four bit sets retains all
   choices attaining allowed values simultaneously. The partial
   $R_i$ are between $-77$ and $107$ by the displayed formula.
   For $R(B)$ only partial values from $-143$ through $29$ need be
   considered, by the range of the three missing edges.
3. Enumerate the states having the prescribed $R$ values at ranks
   six and five, enforcing the two alternating sums. The remaining
   sum of the rank-five $F$ values must lie between one and 32
   times the number of unassigned quintets.

## Marking blue vertices

For each surviving face and each of its two possible divisions,
mark a set of $d=1$ or $2$ blue vertices. Use the three blocks
of sizes $(d,5,6-d)$ in the [population inequalities](parity.md).
Append the 30 division entries as equations. In addition, fix every
state count on pure blue inputs of sizes three through five, sorted
by how many marked vertices they contain. The state on $B$ fixes the
state on $A$ with the two exponents interchanged.

For each supplied row vector $w$ use nonnegative weights on upper
inequalities. If the full system is $Mz\le b$ with the first rows
equalities, the integer check requires
$$
 wb-1024\min_j(wM)_j\ge0.
$$
The [Python verifier](blueface.py) computes this expression from
the [weights](blueface.json), leaving only the dependence on the
face. It passes the resulting four constants and a table of
coefficients indexed by size, state and marked count to the enumerator.
For each marked set the enumerator adds one term for each of the
42 blue inputs of size at least three. The verifier checks that the
largest absolute constant plus 42 times the largest absolute table
entry is below $2^{63}$. Thus every signed 64-bit sum is exact. For the assignment counters,
$48\cdot7^{15}\cdot2^7<2^{63}$ is a crude upper bound. For a fixed
$R$ the unordered pair of exponents is unique by binary expansion.
Each quintet and the full blue set thus have at most two orientations.

Every face and division violates at least one inequality.

## Reproduction

Use a C++17 compiler and Python 3.10 or later. Run from the directory
containing these files. Python verifies the preceding inventory
reductions and the integer certificates, then supplies the data to
the executable over standard input. No external libraries are needed.

~~~sh
c++ -O3 -std=c++17 blueface.cpp -o blueface
python -B blueface.py ./blueface
~~~

The last two lines are

~~~text
k=0 patterns 7 faces 3173 rejected at one mark 3173 3153
k=1 patterns 48 faces 157616 rejected at one mark 157616 157379
~~~

The two rejection counts on each line follow the order of the
divisions in the table above. Marking two vertices excludes the
remaining 20 and 237 possibilities. Numerical linear programming
helped find the weights. All verification uses integer arithmetic.
