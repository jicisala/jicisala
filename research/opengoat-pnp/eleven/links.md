# Combining the six blue links

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

Assume caps $(5,6)$ in eleven coordinates, five red singletons, and exactly
three incorrect pairs, each of complementary exponent one. Write a state
as $(h(S),h(X\setminus S))$. The number of triples where $h(S)$ differs
in parity from the red count belongs to

$$
\{30,32,36,42,48,54\}.
$$

At least one all-red triple has state $(1,0)$. These are necessary conditions.

## The six divisions to exclude

Use the 19 divisions from [the triple inventory argument](ranges.md).
Write $A,B$ for red and blue, and $E$ for the unique incorrect blue pair.
Let $n,l$ count $AAA$ triples of states $(0,5),(1,0)$. The others have
state $(3,2)$. Among blue triples the odd ones are $H$ of state $(1,6)$,
a list $L$ of $3-l$ triples of state $(1,0)$ and a list $T$ of $l+n-1$
triples of state $(3,2)$. In order $(0,1),(1,4),(2,3)$, the mixed counts are

$$
 AAB:(U,W,60-U-W),\qquad ABB:(25-U,66-W,9+W-(25-U)).
$$

The number of parity changes is $12+2(n+W)$. We exclude the following
six divisions, leaving thirteen. The last column counts records before
the final two population checks.

| $n$ | $l$ | $W$ | $U$ | Records |
|---:|---:|---:|---:|---:|
|0|2|6|12|0|
|0|2|21|22|0|
|1|0|6|25|0|
|1|1|6|22|0|
|1|2|6|19|36|
|1|2|12|23|0|

## Vertex and pair restrictions

For blue $v$ let $c_v=L_v+h_v+T_v$ count incident triples in $L,H,T$
and $e_v$ indicate membership in $E$. Let $a_v,d_v$ count odd $AAB$ and
even $ABB$ triples through $v$, respectively. Let $u_v,y_v$ count those
of state $(0,1)$ through $v$ in classes $AAB,ABB$ respectively.
The [vertex equations](ranges.md#excluding-three-odd-mixed-triples-with-two-reds)
hold for every $W$ by the same incidence sums. They give

$$
a_v\equiv c_v,\quad d_v\equiv 2c_v\pmod3,\qquad
3(u_v+y_v)=2a_v+50-2d_v-(35+10L_v+7T_v-11h_v)+45e_v.
$$

Enumerate these counts within the available inventories. Mark one blue
in the [population equations](parity.md), with block sizes $(1,5,5)$
for that vertex, the reds and the remaining blues. Append the division
counts and $(e_v,L_v,h_v,T_v,u_v,a_v,y_v,25-d_v)$ as equalities.
Integer inequalities reduce 1,505 rows to 618. Throughout, a certificate
combines the rows of the population matrix $M$ with weights $w$,
nonnegative on upper bounds and unrestricted on equalities. With
right sides $b$ and total population 1,024, feasibility implies
$wb\ge1024\min_j(wM)_j$.

Fix $H=012$ and place the distinct triples in $L,T$ and the pair $E$
up to permutations preserving $H$. Let $m_{vw}$ count odd blue triples
containing $vw$. Let $B_{vw}$ consist of the reds giving an even extension
of $vw$, and put $b_{vw}=|B_{vw}|$. By the blue pair congruence,

$$
b_{vw}=[m_{vw}]_3+3g_{vw},\qquad g_{vw}\in\{0,1\},
$$

where brackets denote the least nonnegative residue. Enumerate the simple
graphs $g$ with $\sum_{v<w} b_{vw}=9+W$ and row sums of $b$ equal to
$d_v$. At each $v$ let $P_v$ be the graph of red pairs giving an odd
extension by $v$. It has $a_v$ edges. The mixed and red pair congruences give

$$
\deg_{P_v}(i)\equiv\sum_{w\ne v}[i\in B_{vw}],\qquad
\sum_v[ij\in P_v]\equiv n_{ij}\pmod3,
$$

where $n_{ij}$ counts even $AAA$ extensions of $ij$. Indeed a mixed pair
has five odd extensions modulo three, and a red pair has zero modulo
three. Since $n\le1$, exactly $3n$ red pairs have $n_{ij}=1$, all others
zero. Thus at most $3n+(W-3n)/3$ distinct red pairs occur in the $P_v$,
bounding each $a_v$.

For a preliminary test at $v$, consider the five-by-five binary matrix
with columns the indicators of the sets $B_{vw}$ for $w\ne v$. Enumerate
sorted row sums from 0 through 5 with the correct total and residues
matching the degree residues of some $a_v$-edge graph, as multisets.
The largest $j$ column sums together cannot exceed $\sum_i\min(j,r_i)$
for row sums $r_i$. Test this for every $j$. Require $\sum a_v=W$,
$\sum u_v=U$. Also require symmetric multiplicities $0\le z_{vw}\le b_{vw}$
with row sums $y_v$, counting state $(0,1)$ through each blue pair.
The checker chooses a positive-demand vertex and branches over all
possible multiplicities on one available incident edge, then removes
that edge. Negative demand, odd total or a demand exceeding the sum of
the others is impossible.

Only $W=6$ reaches the next test. If $n=1$, label the exceptional red
triple by the first three reds. Distribute $W/3-n$ units over the ten
red pairs with repetition to give quotas $n_{ij}+3k_{ij}\le6$, up to
permutations preserving the exceptional triple when present. Fill the
graphs $P_v$ in succession, forcing any pair whose remaining quota equals
the number of graphs left. Repeat the matrix test with the actual graph.
For each resulting list try all subsets $B_{vw}$ of the required sizes.
Subtract their incidences from the degrees at both ends of the blue pair.
A remaining residue in $\{0,1,2\}$ must not exceed the number of unassigned
incident pairs. At the end all residues must vanish. Keep a record of the
blue pattern, $b$ and vertex counts if any assignment passes.

## The surviving configuration

All 36 records have $E=01$, $H=012$, $L=\{013\}$, $T=\{014,015\}$ and
$b_{01}=4$. Mark $E$ as a block with sizes $(2,5,4)$, appending its
state and all its extension counts. Try $i=0,\ldots,4$ extensions of
state $(0,1)$ by reds, giving counts $(i,1,4-i)$. Write $v=y_0+y_1$
and $D=\sum_{j=2}^5 (b_{0j}+b_{1j})$. Necessarily $v-2i\ge0$ and
$v-i\le6$ since there are only six $ABB$ triples of state $(0,1)$.
Impose counts in states $(0,1),(1,4)$ for triples meeting $E$ once.
These are $(v-2i,40-D)$ for $ABB$ and $(u_0+u_1,a_0+a_1)$ for $AAB$.
Three of six distinct rows survive.

Finally mark $j=2,3,4,5$ separately with block sizes $(2,5,1,3)$.
Append $(y_j,25-d_j,u_j,a_j)$, the three indicators for $E+j$ in $H,L,T$,
and the count $10-b_{0j}-b_{1j}$ of odd $ABB$ triples meeting both $E$
and $j$. Seven of 23 distinct rows survive. Every previous candidate
requires all four choices of $j$ to survive, and none do.

Run **python -B links.py** for the [checker](links.py) and [integer
weights](links.json). It runs the previous inventory check first and
uses only the Python standard library and the local checkers.
