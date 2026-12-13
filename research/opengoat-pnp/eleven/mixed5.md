# Mixed pair errors with five red vertices

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the argument and checked the integer certificates.
This note has not undergone peer review or formal verification.

Let $X$ have eleven vertices, with $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$ of multilinear degrees at most five and six,
where $0\le h(S)\le |S|$ is integral. Suppose five red vertices
have singleton exponent one and the six blue vertices have singleton
exponent zero. Suppose also $h=2$ on red pairs and $h=0$ on blue pairs.
Form the bipartite graph of mixed pairs with $h\ne1$.

**Theorem.** Unless the split is fixed, this graph has at least two
edges with exponent zero and at least three with exponent two. Some
red vertex has degree three. At least two triples have one of the
exceptional states specified below. The table gives further restrictions.

## Graph and states

Write $(x,y)=(h(S),h(S^c))$. By the [height theorem](../higher/flowproof.md)
we have $h(X)=5$ and $h\le8$ everywhere. In the absence of graph edges
the [two-point theorem](../mixed/pairs11.md) gives a fixed split.
Otherwise each vertex has degree divisible by three by the
[neighbor law](../general/README.md#1-proof-of-the-reflection-lemma).
Indeed at a singleton the reference split changes parity in five
directions, and all graph edges incident there change this count in
the same direction.

Let $u,v$ count red vertices of degrees three and six respectively.
There are $w=u+2v$ blue vertices of degree three and $m=3w$ edges.
We have $3\le w\le6$ and $u+v\le5$. A red vertex of degree six
forces $w=6$. These conditions give exactly the six rows below.
Write $t$ for the number of graph edges with exponent zero.

By reflection, red, blue and correct mixed pairs have respective
states $(2,3),(0,5),(1,4)$. The graph edges have states $(0,3)$
or $(2,5)$. On a triple at most two pairs have odd exponent. Thus
the residue provided by reflection determines their number $j$
exactly. The lists of triple states by $j$ are
$$
\begin{aligned}
 L_0&=((0,5),(1,0),(1,6),(2,1),(2,7),(3,2),(3,8)),\\
 L_1&=((0,3),(1,2),(1,8),(2,5),(3,4)),\\
 L_2&=((0,1),(0,7),(1,4),(2,3),(3,0),(3,6)).
\end{aligned}
$$
Assign each state a cost, using the following vectors in list order.
Call a triple exceptional if this cost is positive.
$$
 c_0=(0,34,10,11,30,0,70),\qquad
 c_1=(0,0,75,0,0),\qquad
 c_2=(15,33,0,0,37,12).
$$

| $(u,v)$ | $m$ | Cost at most | Candidate profiles | Minimum exceptions | Possible $t$ |
|---|---:|---:|---:|---:|---|
| $(3,0)$ | 9 | 96 | 611 | 2 | 2, 3, 4, 6 |
| $(4,0)$ | 12 | 129 | 1584 | 3 | 2–9 |
| $(5,0)$ | 15 | 160 | 4529 | 2 | 2–12 |
| $(0,3)$ | 18 | 45 | 0 | — | none |
| $(2,2)$ | 18 | 98 | 198 | 2 | 6–11 |
| $(4,1)$ | 18 | 145 | 1292 | 2 | 4–13 |

A profile records $t$ and the eighteen triple counts. These are
necessary conditions only. In particular the excluded row is the
complete bipartite error graph between three reds and all six blues.

## Bounding the total cost

Use the [population and incidence equations](eight56.md#the-population-equations)
with the pair and triple rules above in place of the assumption that
pair parities are correct. The two blocks are red and blue. Fix
the mixed pair parity counts to $m$ even and $30-m$ odd. The counts
of triples with $j=0,1,2$ are fixed within each color composition.

* All monochromatic triples have $j=0$.
* With one blue vertex, the counts are $3w,6w,10(6-w)+w$.
* With one red vertex, the counts are $3u+15v,9u,15(5-u-v)+3u$.

Indeed a vertex having $d$ graph neighbors among $N$ vertices of
the other color has $\binom d2,d(N-d),\binom{N-d}2$ choices of
two such vertices yielding the respective classes.

When $(u,v)=(0,3)$, separate the three degree-six red vertices
from the other two reds. In a pair or triple of composition
$(i,g,b)$ in the three blocks, the number of odd pairs is $gb$.
The checker imposes this count separately at each composition.

For the system $Mz\le b$ with equality in its initial rows,
the [integer weights](mixed5.json) are nonnegative in all inequality
rows. With $c$ the cost row, each supplied vector $a$ proves
$$
 10^{15}cz\le ab-1024\min\bigl(0,\min_j((aM)_j-10^{15}c_j)\bigr).
$$
Here the total population is $1024$. The right side is strictly
below $10^{15}$ times one more than the stated cost bound.

## Enumeration with five moments

Let $f=2m-3t$ and $g=3t-m$. Relative to the fixed split, the sums
of $F,F^c,G,G^c$ on pairs change by $f,8f,g,16g$, respectively,
where superscript $c$ denotes evaluation at the complement.
Use the [rank-three equations](../higher/allred56.md#triple-arithmetic).
Rank means of $F,F^c,T=(G-G^c)/3$ have degree at most five and
can be interpolated from ranks $0,1,2,9,10,11$. For $G$ modulo
seven the rank polynomial is divisible by $(1+z)^5(1+2z)$, so
the first and last three coefficients suffice. This gives
$$
\begin{aligned}
 \sum F &=490+14f, &\sum F^c &=2360+49f,\\
 \sum T &=-1110-25g, &\sum G &\equiv2+8g\pmod7
\end{aligned}
$$
on triples. For example the change in $\sum F$ is $6f+8f$,
and that in $\sum T$ is $5(g-16g)/3$. Modulo seven, the change
in $\sum G$ is $7g+16g/2$ by comparing coefficients at both
ends of the rank polynomial. The number of odd triples is $85$
modulo three. Indeed $(-1)^h$ is supported modulo three on
Walsh level five by the [reflection proof](../general/README.md#1-proof-of-the-reflection-lemma).
Every character on that level has the same sum on triples,
and the coefficients sum to one by evaluation at the empty set.
A fixed five-set meets $5\binom62+\binom53=85$ triples oddly.

Enumerate all nonnegative counts of the ten exceptional states
within the cost bound. Let $U,V,W$ be the remaining totals in
$L_0,L_1,L_2$. Put their counts in zero-cost state order equal to
$$
 (U-r,r),\qquad (V-e-d+k,e-k,k,d-k),\qquad (W-q,q).
$$
These parameters cover every nonnegative count vector. For each
$0\le t\le m$, subtract the exceptional contributions from the
first three moment targets. Further subtract the contributions
of placing all remaining mass in the first zero-cost state
of each list, namely $U+V+2W,32U+8V+16W,-8V-4W$.
Call the resulting three residuals $A,B,C$. Direct substitution gives
$$
 36d=4A+B,\qquad 9e=24d-C-3A,\qquad
 2q=y+5k-7r,\qquad y=A-e-7d .
$$
If $O,G_*$ denote the odd count and the $G$ sum on exceptional
triples, the two modular tests become
$$
\begin{aligned}
 2(O+e+d+W-85)-y&\equiv0\pmod3,\\
 8U+8V-4e-7d+4W-y+G_*&\equiv 2+8g\pmod7 .
\end{aligned}
$$
In fact the omitted terms in twice the odd count are $9(r-k)$.
Enumerate $\max(0,e+d-V)\le k\le\min(d,e)$ and
$0\le r\le U$, retaining integral $q$ in $[0,W]$.

Finally let $O_j$ count all odd triples in $L_j$. An odd pair
has six odd neighbors modulo three and exactly one odd singleton
predecessor. Thus it belongs to two odd triples modulo three.
There are $30-m$ odd pairs, a multiple of three. Counting incidences
between odd pairs and odd triples gives the last test
$$
 O_1+2O_2\equiv2(30-m)\equiv0\pmod3.
$$
This yields the table and proves the theorem.

Run the [checker](mixed5.py) alongside the earlier files with
Python 3.10 or later. It uses only the standard library.

~~~sh
python -B mixed5.py
~~~
