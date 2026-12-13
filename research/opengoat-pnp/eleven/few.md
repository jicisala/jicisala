# At least three exceptional pairs with two red vertices

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [two-red setting](parity2.md) with eleven coordinates and degree
caps five and six. Write $A$ for the two red vertices and $B$ for the
other nine.

**Theorem.** At least three pairs $P$ satisfy $h(P)\ne |P\cap A|$.

Suppose there are at most two such pairs. All pair parities are then
correct. This follows from the [graph argument](eight56.md#the-graph-of-parity-changes), since a parity change is also an incorrect pair. The [height result](../higher/flowproof.md) gives $h(X)=5$ and $h\le8$.

## Counting the states through size three

Use the [even blue pair analysis](blueeven.md), including the notation
$(x,y)=(h(S),h(X\setminus S))$. If $m$ blue pairs have exponent two,
then
$$
1\le m\le 2-\mathbf 1_{h(A)=0}.
$$
The checker certifies the lower bound again. Append the upper bound
to the population inequalities when bounding the 18 retained counts.
These bounds exclude the blue pair state $(2,7)$. Use the same four
equations and enumeration as before, allowing $N_3<221$ since there
are only 220 pairs and triples altogether.

We make three further checks.

1. Reduce the population equations modulo seven. By row operations
   eliminate the columns of sizes four and five and require the
   remaining equations without these columns to hold.
2. Apply the supplied integer inequalities for the low counts.
   Here and below a low count means a state count at size at most
   three. The unassigned counts have sum 792, so a weighted row
   $cz\le b$ yields
   $c_{\rm low}z_{\rm low}\le b-792\min_{j\ \rm unassigned}c_j$.
3. Require a division of the one-red triples between the two red
   vertices satisfying the graph and equal-sum conditions from the
   even blue pair analysis.

Eleven profiles remain. Each has exactly one exceptional blue pair
$E$ and its state is $(2,1)$. Every other blue pair has state $(0,5)$
and every mixed pair has state $(1,4)$.

## Marking one blue vertex

Let $R(S)=(F(S)+F(X\setminus S))/3$. Write $L$ for its sum on
singletons, $P$ for its sum on pairs, and $P_i$ for its sum on pairs
containing a fixed blue vertex $i$. Then
$$
\sum_{T\ni i,\ |T|=3}R(T)
=P+5P_i-6L-15R(\{i\})+21R(\varnothing).
$$
Indeed $R$ is symmetric of degree at most four. On the remaining ten
coordinates $R(S\cup\{i\})-R(S)$ is antisymmetric of degree at most
three. Its means $d_k$ on size $k$ are cubic or lower, by averaging
each monomial. Interpolation at $0,1,9,10$ gives
$45d_2=-21d_0+60d_1$, where $d_0=R(\{i\})-R(\varnothing)$ and
$10d_1=P_i-L+R(\{i\})$. Adding $P-P_i$ proves the formula.
Here $R(\varnothing)=R(\{i\})=11$ and
$P_i=8\cdot11+2\cdot6-9\mathbf 1_{i\in E}$.

Write $W,V$ for the total numbers of wrong-parity triples with zero
and one red vertex respectively. Denote the corresponding counts
through $i$ by $w_i,v_i$ and put $u_i=h(A\cup\{i\})\bmod2$.
Equation (2) of the parity argument at each mixed pair through $i$
gives $v_i\equiv2u_i\pmod3$. On every blue pair $Q$,
$w_Q-v_Q\equiv0\pmod3$ by (3) there. This difference is nonnegative
because $v_Q\le2$. Summing over the blue pairs through $i$, and over
all blue pairs, gives
$$
0\le 2w_i-v_i\le3W-V,\qquad w_i\equiv u_i\pmod3.
$$

For each profile enumerate the star at $i$, meaning the vector
consisting of $\mathbf 1_{i\in E}$ followed by the triple state
counts through $i$. With zero, one and two red vertices the totals
are $28,16,1$ respectively. Bound each count by its global total and
apply the sum formula and parity constraints above. Grouping by
the $R$ sum and residue finds all compatible choices.

Each vector determines the low counts for the blocks
$\{i\},A,B\setminus\{i\}$. Through $i$ use the indicated counts
and away from $i$ use the differences from the global counts.
Apply the supplied inequalities with unassigned mass 792 to this
[population system](../higher/flowproof.md). Both here and in the final test
use the same reflection conditions through size three as for the
unmarked populations.

The nine stars must sum to a vector $b$ with first entry two
and with entry $(3-a)n$ for each triple state of population $n$
with $a$ red vertices. For ten profiles the checker exhibits an
integer vector $c$ with
$$
 c\cdot b<9\min_{v\ \rm surviving\ star}c\cdot v,
$$
which rules out that sum.

## The two endpoints

For the last profile enumerate every unordered pair of surviving
stars with first entry one, allowing repetition. Their common
triples have seven blue and two one-red members and satisfy
$w_E-v_E\equiv0\pmod3$. Enumerate all such counts. For each state
with endpoint counts $l,r$ and total $n$, the common count $g$
must satisfy
$$
 0\le g\le\min(l,r),\qquad l+r-g\le n.
$$
For the blocks $E,A,B\setminus E$, the counts with zero, one
and two endpoints are respectively $n-l-r+g,l+r-2g,g$. The same
test with unassigned mass 792 excludes all 88 choices.

## Verification

Run `python -B few.py` using Python 3.10 or later with
[the checker](few.py), [its weights](few.json), [blueeven.py](blueeven.py)
and [flowproof.py](../higher/flowproof.py) together. The checks use standard
library integer arithmetic. Linear programming helped find the
weights. The four profile counts show the initial enumeration and
the three checks in order. The two star counts are before and after
the one-vertex population inequalities.

~~~text
(0, 1) low profiles 190 53 13 9
(0, 1) stars 1289 205 profiles left 1 pairs 88
(0, 7) low profiles 0 0 0 0
(0, 7) stars 0 0 profiles left 0 pairs 0
(2, 3) low profiles 212 56 3 2
(2, 3) stars 89 12 profiles left 0 pairs 0
~~~
