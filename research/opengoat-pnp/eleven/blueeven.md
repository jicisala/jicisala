# Two reds and only even exponents on blue pairs

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [two-red setting](parity2.md) on eleven coordinates with
degree caps five and six. Thus $A$ consists of two red vertices and
$B$ of nine blue vertices. Suppose $h(X)=5$ and $h$ is even on every
pair contained in $B$. Let $N_k$ count inputs of size at most $k$
where $h(S)\ne|S\cap A|$. Here we count discrepancies of the actual
exponent, including discrepancies of two.

**Theorem.** Some blue pair has exponent two. Write $m$ for the number
of such pairs. Every mixed pair has exponent one. The following bounds
hold, with all possibilities for the state of the red pair listed.

| $(h(A),h(B))$ | $m$ | $N_3$ at least | $N_4$ at least |
|---|---:|---:|---:|
| $(0,1)$ | 1 to 8 | 42 | 94 |
| $(0,7)$ | 1 to 8 | 61 | 167 |
| $(2,3)$ | 1 to 9 | 45 | 90 |

These are necessary conditions. The proof leaves open whether any of
the three cases exists.

## The count system

The [height bound](../higher/flowproof.md) gives $h\le8$. At each blue
singleton the number of wrong mixed pairs is zero modulo three
by (2) of the [parity argument](parity2.md). It is at most two,
hence zero. Applying (2) at a red singleton now forces the red pair
to be even. Reflection gives precisely the three states in the table.

Use the population system from the height bound with blocks $A,B$,
discarding columns incompatible with $h\le8$, the red-pair state,
or the prescribed pair parities. We represent a complement pair
by its member of size at most five. Write $i,j$ for its red and blue
counts and $(x,y)$ for its exponent and the complementary exponent.
For a triple exactly $ij$ predecessors are odd, so impose the
corresponding reflection residue on each triple.

With $M,b$ denoting the equations followed by the upper inequalities,
let $w$ be an integer row vector with nonnegative weights on the
inequalities. Nonnegative integral populations $z$ have sum 1024,
so for an integer row $g$ and $K=10^{15}$,
$$
 K g z\le wb-1024\min_l((wM)_l-Kg_l).
$$
The [checker](blueeven.py) uses [supplied weights](blueeven.json)
to verify the lower and upper bounds on $m$ and the lower bound on
$N_4$ directly. For each row of the table, let $Q$ be the proposed
lower bound on $N_3$. To prove this bound, append $N_3\le Q-1$
temporarily and use the same inequality to bound the 18 counts below.

## The integer enumeration

At size at most three retain the populations in the following order.
One other state remains in each row and its count is determined by
the row total. Every stratum not listed has a fixed state through
these sizes.

| $(i,j)$ | Retained states $(x,y)$ | Omitted |
|---|---|---|
| $(0,2)$ | $(2,1),(2,7)$ | $(0,5)$ |
| $(0,3)$ | $(1,0),(1,6),(2,1),(2,7),(3,2),(3,8)$ | $(0,5)$ |
| $(1,2)$ | $(0,1),(0,7),(2,3),(3,0),(3,6)$ | $(1,4)$ |
| $(2,1)$ | $(0,1),(0,7),(1,4),(3,0),(3,6)$ | $(2,3)$ |

Thus $N_3$ is the sum of these 18 entries plus one if $h(A)=0$.
The [parity argument](parity2.md) requires the following sums modulo
three, by (1) and (2) there.

* In the blue triples the counts of odd exponents sum to one modulo
  three.
* In the one-red triples the counts of even exponents sum to zero
  modulo three.
* In the two-red triples the counts of odd exponents sum to zero
  modulo three.

Four supplied combinations of equality rows have coefficients zero
outside the 18 entries. The checker verifies the combinations before
using them. After division by the indicated positive integers, the
columns on blue triples $(a,b,c,d,e,f)$ give the vector
$$
 378(a+2L,\ c-5L,\ e+2L,\ 0),\qquad L=b+3d+7f.
$$
Thus the contributions from the other three rows and the constants
must cancel exactly in the fourth coordinate and modulo 378 in
the first three. The checker groups one-red possibilities by those
four keys, then loops over blue pairs and two-red triples to look up
every compatible group. Given such a choice, enumeration of $b,d,f$
determines $a,c,e$ exactly. The checker enforces the upper bounds,
row sizes, parity sums and $N_3<Q$.

The entries through size three now have total mass 232. For each
candidate, write $z_{\rm low}$ for those entries. With $w$ as before,
a necessary inequality is
$$
 (wM)_{\rm low}\, z_{\rm low}
 \le wb-792\min_{l\ {\rm above\ size\ three}}(wM)_l,
$$
because $1024-232=792$. Apply the first list of these tests.

## Separating the red vertices

Name the two red vertices $r,s$. Enumerate every division of the six
one-red triple counts between $r$ and $s$, totaling 36 for each.
For the triples containing $r$, form the graph on $B$ of pairs
giving even exponent with $r$. Do likewise for $s$. Let $u$ be the
number of odd two-red triples. Each graph has edge count divisible
by three by (2) of the parity argument. More specifically, at
$\{r,v\}$ for $v\in B$, (2) says the graph degree at $v$ is
congruent to the parity of $h(\{r,s,v\})$. Consequently twice each
edge count is at least $u$. For $u=0$ a graph with three edges is
impossible since every nonzero degree would be at least three.

There is one more equality. Put $R=(F+F^c)/3$, symmetric of degree
at most four. On the blue variables the function
$$
 U(T)=R(T\cup\{r\})-R(T\cup\{s\})
$$
is antisymmetric under blue complementation and has degree at most
three. Its values at sizes zero and one are zero because both red
singletons have the same state and all mixed pairs have state $(1,4)$.
Its rank means are polynomial of degree at most three, as the mean
of a monomial of size $j$ at rank $k$ equals
$\binom{k}{j}/\binom9j$. They vanish at $0,1,8,9$, hence also at
two. This gives equal sums of $2^x+2^y$ on the two groups of 36.

For every remaining division, use the three blocks $\{r\},\{s\},B$.
Apply the same test with mass 792, using only stratum totals and the
degree equations of [the height bound](../higher/flowproof.md). All possibilities
are excluded.

## Verification

Run `python -B blueeven.py` with Python 3.10 or later, alongside
the certificate and [flowproof.py](../higher/flowproof.py). Numerical linear
programming and rational elimination helped find the certificates.
The checks use integer arithmetic and the standard library.

~~~text
(0, 1) profiles 52 after cuts 8 splits 14
(0, 7) profiles 152 after cuts 2 splits 0
(2, 3) profiles 40 after cuts 8 splits 0
~~~
