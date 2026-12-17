# Each red has at least three even one-red triples

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the argument and the integer
certificates. This research note has not undergone peer review or
formal verification.

Assume the [eleven-coordinate problem](three2.md) with integer
degree caps five and six, two reds $A$ and exactly three pairs whose
first exponent differs from the number of reds in the pair. Write
$B$ for the nine blues and $(x,y)=(h(S),h(X\setminus S))$ for a
state. A triple changes parity if $x$ differs in parity from its
red count.

**Theorem.** Each red occurs in at least three one-red triples
of even first exponent. At least 37 triples change parity.

We exclude inventories 40 and 45, indexed from zero in the last
list of the [inventory data](three2.json). The [preceding 27
inventories](orbit38.md) reduce to 25 necessary possibilities.
Existence in those 25 remains open here.

## The two exceptional inventories

Run the [two-red division test](blueeven.md) on the 27 inventories,
including the division inequalities of [the inventory calculation](three2.md).
For each red the number of even one-red triples is divisible by three.
Only inventories 40 and 45 permit zero. In all the others, adding
the numbers of odd blue, even one-red and odd two-red triples gives
at least 37. These checks are included in the [enumerator](quiet2.py).

In 40 and 45 the same division is forced up to exchange of the reds.
Name them $r,s$. Both inventories have three blue pairs of state
$(2,1)$, called low pairs, and every other pair has state $(a,5-a)$
for its red count $a$. The two-red triples consist of one $(0,1)$
and eight $(2,3)$. The one-red counts are

| Red | $(0,1)$ | $(0,7)$ | $(1,4)$ | $(2,3)$ | $(3,0)$ | $(3,6)$ |
|---|---:|---:|---:|---:|---:|---:|
| $r$ | 0 | 0 | 35 | 0 | 1 | 0 |
| $s$ | 2 | 1 | 18 | 15 | 0 | 0 |

Let $E=\{u,v\}$ be the blue pair with $s\cup E$ of state $(0,7)$,
writing a vertex for its singleton. In particular $E$ need not itself
be low.

## Four-set restrictions

Write $p(k,x,y)$ for the residue modulo three of the number of
odd immediate predecessors given by reflection. With
$a=(x+5-y)/2$ this is $a$ for even $x$ and $k-a$ for odd $x$,
using the least nonnegative residue.

For any blue triple $T$ the three one-red predecessors of
$r\cup T$ are odd, so
$$
 p(4,x(r\cup T),y(r\cup T))=x(T)\bmod 2.
$$
Exclude residue two and require the number of residue-one extensions
to equal the number of odd blue triples, separately at each blue
block composition. Here $x(S),y(S)$ denote the two entries of its
state.

For $i,j\in B$ distinct put $Q_{ij}=A\cup\{i,j\}$ and let $b_{ij}$
indicate that $s\cup\{i,j\}$ is even. The two two-red predecessors
of $Q_{ij}$ are even. Thus its predecessor count is $2-b_{ij}$.
In particular its residue is one or two, each occurring 18 times,
and the residue on $Q_{uv}$ is one.

On the 36 four-sets $Q_{ij}$ the sums of $F,F^c,G-G^c$ are
$165,267,-864$ respectively, by [the same interpolation](orbit38.md#three-sums-on-four-sets).
Enumerate their state counts with these three sums. Use
$0\le x\le4$, $0\le y\le7$ and $x+y$ odd. For each residue list
the ways to distribute 18 sets among the allowed states, joining
the two lists on the three sums. There are 57 count vectors. This
uses no linear-programming bounds.

## Counts at the two endpoints

The first population test below already excludes 40. For 45 we
refine the remaining six count vectors. Put $R=(F+F^c)/3$ and
write $D(Y)$ for its second difference in the two reds. Let $c_i$
indicate $x(A\cup i)=0$. We have $D(\varnothing)=3$ and
$D(i)=3-3c_i$, so the [quadratic identity](orbit38.md#the-eight-four-sets-through-the-marked-triple)
gives
$$
 \sum_{j\ne i}D(\{i,j\})=5D(i)+\sum_jD(j)-6D(\varnothing)=21-15c_i.
$$

For an endpoint $i$ of $E$, let $l_i$ count incident low pairs.
Let $a_i$ count triples through $i$ joined to $s$ of state $(0,1)$,
and $f_i$ triples through $i$ joined to $r$ of state $(3,0)$.
Both counts refer only to one-red triples. Let $v_i=\sum_{j\ne i}b_{ij}$.
Record the multiset of the eight $Q_{ij}$ states at this endpoint,
followed by $(c_i,l_i,a_i,f_i,v_i)$.

The number $v_i$ is three or six. Indeed it is divisible by three
by adjacency at $\{s,i\}$ since $A\cup i$ is even, and is positive
since $i\in E$. Also $a_i<v_i$ since one even triple is $s\cup E$.
The number of odd $Q_{ij}$ at $i$ is divisible by three by adjacency
at $A\cup i$. We require
$$
 \sum_{j\ne i}\bigl(R(Q_{ij})-1+2b_{ij}\bigr)
 =21-15c_i+39+9l_i-3a_i-3f_i .
$$
In fact the blue pair values have sum $88-9l_i$. The two one-red
triples at each edge would contribute $12-2b_{ij}$ to $R$ together
in states $(1,4)$ and $(2,3)$. The corrections sum to $39-3a_i-3f_i$
from the three exceptional types. Substituting into the formula
for $D$ gives the displayed condition.

Enumerate the endpoint records with these constraints, with $c_i,f_i$
in $\{0,1\}$, $l_i\le3$ and $a_i\le2$. They must use submultisets
of the global vector. Join two records on a common state of residue
one for $Q_{uv}$, subtracting its single repeated copy before
checking the global upper bounds. Require $c_u+c_v\le1$ and
$a_u+a_v\le2$. If $e$ indicates that $E$ is low, require
$e\le\min(l_u,l_v)$ and $l_u+l_v-e\le3$. Either order of the two
endpoints gives the same problem, so take the lexicographically
smaller record first. Repetition is allowed.

## Blue triples through the endpoints

For each surviving division into endpoints enumerate the 28 blue
triples through each endpoint by state and the seven containing both.
Their common counts must be no larger than either individual count.
The sum of the two individual counts minus their common part must
not exceed the global count, state by state.

Use the [blue vertex formula](few.md#marking-one-blue-vertex).
With $H,L$ the global sums of $R$ over pairs and singletons, the
sum over triples through $i$ is $H+5(100-9l_i)-6L+66$. Subtract
$1$ or $4$ for $A\cup i$ according as $c_i=1$ or $0$. Also subtract
the one-red sum
$$
 6(16-v_i)-3f_i+43+a_i+4(v_i-1-a_i).
$$
The result is the required sum for the 28 blue triples. If $w_i$
of these are odd and $W$ is the global odd blue count, also require
$w_i\equiv0\pmod3$ and $0\le2w_i-v_i\le3W-18$ by the same vertex
calculation. Among the seven common blue triples the odd count is
one modulo three since $E$ has one odd extension by a red.

## Population checks

Use the [population equations and inequalities](../higher/flowproof.md)
with height bound seven. The initial blocks are $E,B\setminus E,r,s$.
Fix the pair and triple totals described above, the state of
$s\cup E$ and all other triple totals by color and state. Impose
the four-set restrictions including the transfer from $T$ to
$r\cup T$.

Initially prescribe one of the 57 four-set count vectors. Next
prescribe also the sum of the two endpoint records, the state of
$Q_{uv}$ and $e$. In the endpoint sum each relevant set contributes
with multiplicity equal to its number of vertices in $E$. In the
third test separate $E$ into two singleton blocks and additionally
prescribe the first record. Finally add the counts of blue triples
through each endpoint and through both.

| Inventory | Prescribed data through | Inputs | Inequalities | Remaining |
|---|---|---:|---:|---:|
| 40 | Four-set counts | 57 | 3 | 0 |
| 45 | Four-set counts | 57 | 3 | 6 |
| 45 | Sum of endpoint records | 8,111 | 56 | 19 |
| 45 | Separate endpoints | 158 | 28 | 2 |
| 45 | Blue triples through endpoints | 492 | 5 | 0 |

For the system $Mz\le b$ with equality rows first, nonnegative
populations of mass 1,024 require $wb\ge1024\min_j(wM)_j$ whenever
$w$ is nonnegative on inequalities. The [checker](quietcheck.py)
uses [integer weights](quietcheck.json) to verify strict violations
for the discarded rows. Numerical optimization helped find the
weights. Verification uses standard-library integer arithmetic.

Run [the preceding checks](orbit38.md#verification), followed by

~~~sh
python -B quiet2.py
python -B quietcheck.py
~~~
