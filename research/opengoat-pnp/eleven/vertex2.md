# A maximal eight-set limits all-blue eight-sets to exponent six

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [seven-subset result](rim2.md) for caps five and six, with
two red vertices and exactly three pairs whose exponent differs
from their red count. Suppose some eight-set $U$ has exponent eight.

**Theorem.** Every eight-set consisting entirely of blue vertices
has exponent at most six. Among the five remaining inventories in
the previous result, only indices 15, 16, 27 and 37 can occur.
Existence in those four cases remains open here.

There are also restrictions on the two changed pairs of state $(2,1)$.
At least one meets $T=X\setminus U$ and at least one meets $U$.
The vertex $c$ of $T$ outside the unique pair $E$ of state $(2,7)$
lies in at most one of these two pairs. If any seven-subset of $U$
has exponent below seven, at least one of the two pairs meets $E$.

Write a state as $(x,y)=(h(S),h(X\setminus S))$. The complement of
an all-blue eight-set is a triple with both reds. Its second exponent
is at most eight by the [height bound](../higher/flowproof.md), and
the [triple lists](ranks.md#theorem-2) allow a value above six just
in state $(0,7)$. Of the five inventories, only index 25 has this
state on a triple with both reds. In the [usual order](blueeven.md)
its counts are

~~~
2 1 | 0 16 3 1 23 1 | 0 0 30 2 2 | 0 1 6 0 0
~~~

We exclude this inventory. By the previous result, $T=X\setminus U$
is a blue triple of state $(3,8)$ containing the unique pair $E$
of state $(2,7)$. Put $T=E\cup\{c\}$. Every extension $T\cup\{i\}$
has $y=7$ in inventory 25, and at least one has state $(4,7)$.

## Counts at the vertex and at the pair

Use the same population constraints as in the previous result for
$d=0$ with blocks $E,\{c\}$, the six blues of $U$, and the two reds.
At each step add the specified counts as equality rows. Write
$R=(F+F^c)/3$ with $F^c(S)=F(X\setminus S)$.

First enumerate counts through $c$ using the
[blue vertex calculation](few.md#marking-one-blue-vertex). Allow
$g=0,1,2$ incident pairs of state $(2,1)$. The pair $E$ misses
$c$. The singleton and pair sums of $R$ are 111 and 523, and
the sum over pairs at $c$ is $100-9g$. Thus triples through $c$
have total $R$ equal to
$$
 523+5(100-9g)-6\cdot111+66 .
$$
Enumerate their state counts with zero, one or two reds separately
with totals 28, 16, 1. Require the unique $(3,8)$ triple and apply
the same parity conditions at $c$ as in the blue vertex calculation.
Of 1,632 vectors, six pass the population test.

Next record the states of the triples $E\cup\{i\}$ for $i\in U$,
six with blue $i$ and two with red $i$. Take sublists of the counts
avoiding $c$. The number of odd first exponents among these eight
triples is one modulo three. Indeed the pair $E$ is even with two
even predecessors, and the remaining extension $T$ is odd. These
1,318 possibilities reduce to fifteen.

## All three pairs of the triple

Let $j,w$ count the pairs of state $(2,1)$ contained in $T$ or
meeting $T$ exactly once, respectively. Use $0\le j\le g$ and
$g-j\le w\le 2-j$.

For each color of $i\in U$, let $n$ be the number of such vertices.
For each $i$ there are three triples $P\cup\{i\}$ with $P$ a pair
in $T$. We know the counts for $P=E$. Choose the other $2n$ states
as a sublist of the corresponding counts through $c$, removing
$T$ itself. Let $p$ be the number of odd first exponents in the
combined list of $3n$ states, and $e$ the number in the list for $E$.

Enumerate counts $l,m,h$ of $T\cup\{i\}$ with first exponent $0,2,4$
respectively, totaling $n$. Reflection at $T\cup\{i\}$ and oddness
of $T$ show that among its three other predecessors the number
of odd ones is respectively one, two, or either zero or three.
Thus the number $q$ for which all three are odd satisfies
$$
 3q=p-l-2m,\qquad 0\le q\le h,\qquad q\le e\le q+l+m .
$$
Require $q$ integral. The two colors together must have $h$ totaling
at least one.

There is an exact relation between the two lists. Let $D(Y)$ on
$Y\subseteq U$ be the third difference of $R$ in the coordinates
of $T$, taking the sign of $R(Y\cup T)$ positive. Because $R$ is
symmetric under complementation and has degree at most four,
$D$ is affine and negated by complementation in $U$. Consequently
$$
 \sum_{i\in U}D(\{i\})=6D(\varnothing),\qquad
 D(\varnothing)=88-44-(22-9j)+33-11=44+9j.
$$
At $i$ the difference equals $R(T\cup\{i\})$ minus the sum of $R$
on the three triples above, plus the sum on the three pairs joining
$i$ to $T$ minus $R(\{i\})$. The last two terms total $6\cdot22+2\cdot12-9w$
over all eight vertices. Therefore the combined sum of $43l+44m+48h$
over both colors, less the sum of $R$ on all 24 triples, is exactly
$$
 108+54j+9w .
$$
The 312 records meeting these restrictions all fail the population
test. This excludes inventory 25 and proves the bound for all-blue eight-sets.

## Positions of the two other changed pairs

Return to the four remaining inventories. Let $d$ count vertices
$v\in U$ with $h(U\setminus\{v\})<7$, and let $r$ count the red ones.
We know $d\le1$. As in the [previous test](rim2.md), use the blocks
$E,\{c\}$ followed by blocks of sizes $6-d+r,d-r,2-r,r$ for ordinary
and deficient blues and then ordinary and deficient reds. Drop empty
blocks. Use the same constraints with these specified classes,
including the state restrictions on all eight extensions of $T$.

For the two changed pairs of state $(2,1)$ let $j,k,l$ count
respectively those joining $E$ to $c$, $E$ to $U$, and $c$ to $U$.
The remaining $2-j-k-l$ pairs are inside $U$. Try all ten
nonnegative triples with $j+k+l\le2$ and append their three
counts to the inventory equations. This gives forty inputs for
each choice of $(d,r)$.

| $(d,r)$ | Integer inequalities | Remaining inputs |
|---|---:|---:|
| $(0,0)$ | 11 | 19 |
| $(1,1)$ | 16 | 8 |
| $(1,0)$ | 17 | 8 |

In every remaining input, $1\le 2j+k+l\le3$ and $j+l\le1$.
For $d=1$ also $j+k\ge1$. These are exactly the stated incidence
restrictions since $2j+k+l$ counts endpoints inside $T$ with
multiplicity and $j+l$ counts occurrences of $c$.

## Verification

Run the [previous checks](rim2.md#verification) and then
`python -B vertex2.py`. The [checker](vertex2.py) uses
[integer weights](vertex2.json) for the population tests,
with 19, 35 and 14 vectors for the three tests on inventory 25
and the counts in the last table for the remaining inventories. For a system $Mz\le b$
with equalities first and a weight vector $u$ nonnegative on
upper bounds, nonnegative populations with total 1,024 require
$ub\ge1024\min_k(uM)_k$. Numerical optimization supplied the
weights. Verification uses only standard Python integer arithmetic.
