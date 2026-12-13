# At least eight parity discrepancies among the triples

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume the [two-red problem](parity2.md) on eleven vertices with
degree caps five and six. No pair condition is imposed. Write
$r,s$ for the red vertices and label the nine blue vertices
$0,\ldots,8$. A discrepancy is a set on which the exponent $h$
has parity different from its number of red vertices.

**Theorem.** There are at least eight triple discrepancies. If the
red pair is even, or if at most nine pairs are discrepancies, there
are at least ten. With exactly eight, the red pair and the full blue
set have exponents one and six respectively. Also, up to
relabeling the full lists of discrepancies on pairs and triples are
$$
\begin{aligned}
 &rs,\ r1,\ s2,\ s3,\ s4,\ s5,\ 01,\ 04,\ 05,\ 23,\\
 &rs0,\ r01,\ s01,\ s12,\ s13,\ s45,\ 045,\ 123.
\end{aligned}
$$
Here juxtaposition denotes a set. In particular two of the eight
triples are entirely blue, and these two are disjoint. This is a
necessary pattern, with no assertion that it extends.

## Recovering pair parities from the triples

Let $e$ indicate whether $rs$ is a discrepancy. Represent the triple
discrepancies by a subset $U$ of blue vertices, two simple graphs
$V_r,V_s$ on the blue vertices and a family $W$ of blue triples.
Membership of $i$ in $U$ records $rsi$, and membership of $ij$ in
$V_a$ records $aij$. Use $u,v_r,v_s,w$ for the four sizes.
The [parity argument](parity2.md) gives, modulo three,
$$
 u\equiv v_r\equiv v_s\equiv e,\qquad w\equiv 1+e.
$$

Write $u_i$ for the indicator of $U$, $v_{ai}$ for the degree at $i$
in $V_a$, $w_i$ for the number of triples of $W$ through $i$, and
$v_{ij},w_{ij}$ for the respective multiplicities of the pair $ij$
in the two graphs combined and in $W$. Let $m_{ai},H_{ij}$ be the
discrepancy indicators for $ai,ij$. The neighbor equations at pairs
give
$$
 m_{ai}\equiv v_{ai}-u_i,\qquad H_{ij}\equiv w_{ij}-v_{ij}.
$$
Thus residue two is forbidden in both differences. In particular
each $i\in U$ is incident to both graphs, so $2v_a\ge u$. At the
singletons we have
$$
 \sum_i m_{ai}\equiv e,\qquad
 \sum_{j\ne i}H_{ij}\equiv m_{ri}+m_{si}.
$$
Summing the blue pair equation at $i$ and substituting gives
$$
 w_i\equiv m_{ri}+m_{si}+u_i.
$$

## Enumerating the patterns

For every total from zero through nine enumerate the four sizes
subject to the preceding restrictions. Exchange the red names if
necessary to have $v_r\le v_s$. Take $U$ to be the first $u$ vertices.
List the edges of $V_r$ and then of $V_s$ in increasing lexicographic
order within each list. When a vertex outside $U$ occurs for the first
time, use the next unused label, taking the smaller endpoint first.
This retains a representative of every possibility. In a lexicographically
minimal pair of edge lists a skipped unused label could be exchanged
with the new vertex to decrease the list. Earlier edges would be
unchanged.

The mixed indicators now follow from the degrees. Enumerate all
$w_i$ from zero to $w$ with the required residues and sum $3w$.
On the vertices unused so far, arrange these counts in nonincreasing
order. Generate $W$ in lexicographic order using the specified counts.
The next triple must start at the smallest vertex with positive
remaining count. No count can exceed the number of triples left.
A pair with forbidden residue two must still be usable in a later
triple, so neither endpoint can have exhausted its count.

The [checker](eight2.py) finds no pattern below seven, 135 labeled
outputs at seven, one at eight and none at nine. The 135 need not be inequivalent.

## Excluding seven

Use the [population system](../higher/flowproof.md) on the two color
blocks of sizes two and nine, with height at most eight as established
there. For each input of size two, three or four, record its size,
red count and the number of odd immediate predecessors modulo three.
For inputs of size two or three also record the parity of $h$.
All this information follows from the pattern and the singleton
colors. Count the occurrences of each record. Only two different
count tables arise among the 135 outputs.

For each table omit incompatible state columns and require its counts
as additional equations. A candidate state $(x,y)$ determines the
predecessor residue by reflection, exactly as in the population
system. For rows $Mz\le b$ with the equations first, the
[integer certificates](eight2.json) have nonnegative weights on
upper inequalities. The populations sum to 1024, so
$$
 0\le wb-1024\min_j(wM)_j
$$
is necessary. Both tables give strictly negative values.

This proves the bound of eight. When $e=0$ the total is one modulo
three, hence at least ten. The unique eight-triple output gives the
displayed lists. They contain ten pair discrepancies, so at most
nine pair discrepancies force at least ten triple discrepancies.

In this unique pattern the red pair has odd exponent and hence
exponent one. Its two immediate predecessors have exponent one,
so reflection forces the exponent of the nine-element blue set to
be zero or six. For zero, fix the state of the red pair to $(1,0)$
by discarding its other columns. Using the eight-triple count table
with this additional restriction gives a third strictly negative
certificate value. The blue set must therefore have exponent six.

Run `python -B eight2.py` with Python 3.10 or later. Linear programming
helped find the three certificates. Verification uses only integer
arithmetic and the standard library.

~~~text
Seven discrepancies, certificate value -39044364246238
Seven discrepancies, certificate value -941632458607
Eight with blue exponent zero, certificate value -2184562480937
Eight discrepancies, one pattern up to relabeling
~~~
