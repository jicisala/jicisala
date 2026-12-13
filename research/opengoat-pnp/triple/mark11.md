# A gap for triples containing one red when there are eleven blues

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Assume the [quartet hypotheses](quartets0.md) with $b=11$.
In particular, all four-sets have correct parity. The earlier result
gives five reds and eleven blues, with correct parity on pairs.
An active set is one with incorrect parity.

**Theorem.** The number of active triples with exactly one red is
either zero or at least seventeen. Therefore it suffices to check
any 259 of the 275 one-red triples and any 94 of the 165 all-blue
triples in addition to the quartets. Indeed [the next argument](cond11.md)
then excludes all remaining triple errors.

## Single-red faces

Write $B$ for the blues, $\mathcal L$ for the active all-blue triples,
and $K_i$ for the graph on $B$ whose edges are the pairs active with
red $i$. Write $L(Y)$ and $K_i(Y)$ for the counts contained in
$Y\subseteq B$. Let $s=|Y|$. On a fixed one-red face set
$$
 P^i(Y)=F^c(\{i\}\cup Y)-F(\{i\}\cup Y)
$$
over $\mathbf F_7$. Write $P=P^i$ and $P_j(Y)$ for the sum of
$P$ on the $j$-subsets of $Y$.

By [formula (2)](quartets0.md), the signed triple count on this
face is $H=K_i(Y)-L(Y)$ modulo three. The polynomial $P$ vanishes
when $s\equiv1\pmod3$, and on other sizes it vanishes exactly
when $H=0$. Indeed the term $5-2r$ is zero modulo three and the
other multiplier is a unit on these other sizes. In particular
$P$ vanishes at sizes zero, one, four, seven and ten.

At size two its value $w_i(E)$ is zero off $K_i$ and is $1$ or $4$
on an edge $E$. In the latter case the exponent is zero or two,
$d-r\equiv1$, and $P=F$ by reflection. At size three the full
four-set is ordinary, with exponent one or three and $d-r=H$ in
the field of three elements. Hence the values modulo seven obey

| $K_i(T)-L(T)\bmod3$ | Possible $P^i(T)$ |
|---:|---|
| 0 | 0 |
| 1 | 1 or 2 |
| 2 | 3 or 6 |

## The common residue of the edge counts

Interpolation through degree five gives for $s\ge5$
$$
 P(Y)=-\binom{s-3}3P_2(Y)+\binom{s-4}2P_3(Y)+P_5(Y).
$$
At size seven this gives $P_5=4P_2-3P_3$. Summing inside a
ten-set yields $10P_5=4\binom85P_2-3\binom74P_3=0$ modulo seven.
Then $P_3=0$ on each ten-set by interpolation there. Summing
over all ten-sets gives $P_5(B)=P_3(B)=0$ since the multiplicities
are six and eight. As $\binom83=56$, we get $P(B)=0$. Thus
$$
 |K_i|\equiv |\mathcal L|\pmod3
$$
for every red, where bars count edges or triples.
For later use, summing the seven-set equations within a nine-set
gives $6P_5=4\binom75P_2-3\binom64P_3$, so $P_5=3P_3$ there.
Substituting into the interpolation identity gives
$$
 P(Y)=P_2(Y)-P_3(Y) \qquad (s=9).                     \tag{1}
$$

## Comparing two reds

For reds $i,j$ write $Q=P^j-P^i$ with analogous notation for its
sums. Its degree is at most four since the blue coefficients of
degree five are independent of the red inputs. Interpolation gives
$$
 Q(Y)=\binom{s-3}2Q_2(Y)-(s-4)Q_3(Y) \qquad (s\ge4).
$$
Thus $Q_3=2Q_2$ on seven-sets. Summing this equation in an eight-set
gives $5Q_3=12Q_2$, hence $Q_3=Q_2$. Summing in a nine-set gives
$15Q_3=42Q_2$, hence $Q_3=0$. We already know $Q_3$ vanishes
on ten-sets and on $B$. Inclusion-exclusion on deleting the three
points of $T$ now gives $Q_3(B\setminus T)=-Q(T)$. Consequently
$$
 P^i(T)-P^j(T)=\sum_{E\subseteq B\setminus T,\ |E|=2}
                     (w_j(E)-w_i(E)).                  \tag{2}
$$

For each triple, require that the right side of (2) be allowed by
the table for the two graphs with a common value $L(T)=0$ or $1$.
We may try both choices independently for every triple and pair of
reds, since these tests are necessary.

## Finite comparison of small graphs

Suppose $\sum_i|K_i|\le16$ and choose the smallest graph first.
The [C++20 checker](mark11.cpp) uses two searches. For an edge
weight difference $w=w_j-w_i$, write $W$ for the total and $D_v$
for the weighted degree. The sum in (2) is
$$
 W-\sum_{v\in T}D_v+\sum_{E\subset T,\ |E|=2}w(E).
$$

**Empty first graph.** The second size must be a multiple of three.
Allow up to eighteen edges. Guess the eleven degree residues modulo
seven in nondecreasing order, so $W=4\sum_v D_v$ modulo seven.
Fill the upper triangle by rows with $0,1,4$. In columns of equal
degree and identical earlier entries, try nondecreasing values.
This is complete by choosing the lexicographically smallest upper
triangle over permutations preserving the degree list. Swapping two
still tied columns and their vertices preserves every earlier row.
Check (2) immediately on closing a triangle, and check each degree
as its last edge enters. The 12,376 degree lists give 428,962,889
recursive calls and three complete assignments before the final size
test. No positive multiple of three survives.

**Nonempty first graph.** Let $u,v$ be the edge counts of the
first and second graphs. We have $1\le u\le3$, $v\ge u$,
$4u+v\le16$ and $u\equiv v\bmod3$. Enumerate both weighted edge
lists in lexicographic order, the first graph before the second.
A vertex may receive the next unused number on its first appearance.
To see completeness, process the smaller endpoints in increasing
order. For each, visit already numbered larger neighbors first.
Then give its as yet unnumbered neighbors consecutive numbers.
If no numbered row can add an edge and an edge remains among
unnumbered vertices, give one endpoint the next number and continue.
Use the same procedure starting again from row zero on the second
graph, retaining all numbers assigned on the first.

Guess the integer total $W$ between $v-4u$ and $4v-u$ in steps of
three. Stop if the remaining edge weights cannot attain it. Once
the next smaller endpoint is $x$ in the second graph, all degrees
at vertices numbered below $x$ are final, so check (2) among them.
At completion check all triples. The counts below are search counts,
allowing repetitions. Equal supports need not have equal labels.

| $u$ | $v$ | Final tests | Equal supports passing | Distinct supports passing |
|---:|---:|---:|---:|---:|
| 1 | 1 | 16 | 4 | 0 |
| 1 | 4 | 2540 | 0 | 0 |
| 1 | 7 | 373160 | 0 | 0 |
| 1 | 10 | 68845079 | 0 | 0 |
| 2 | 2 | 1736 | 32 | 0 |
| 2 | 5 | 469937 | 0 | 0 |
| 2 | 8 | 91634294 | 0 | 0 |
| 3 | 3 | 218578 | 226 | 0 |

## Excluding a common nonempty support

All five graphs now have an identical edge set $K$ of size at most
three. At a blue pair $E$ the neighbor sum modulo three gives
$\deg_{\mathcal L}(E)\equiv5[E\in K]$. At a vertex $v$ summing this
over incident pairs gives $2\deg_{\mathcal L}(v)\equiv5\deg_K(v)$,
so the two vertex degrees agree modulo three.

Choose an isolated vertex $a$ of $K$, possible since three edges
touch at most six vertices. For every $b'\in B\setminus\{a\}$
the counts $K_i(Y)$ and $L(Y)$ agree modulo three at
$Y=B\setminus\{a,b'\}$, by inclusion-exclusion using the total,
vertex and pair congruences. Hence $P(Y)=0$ there. Sum (1) over
these ten choices. Each pair avoiding $a$ occurs eight times, and
each triple avoiding it seven times. Thus the total weight of
$K$ is zero modulo seven. No sum of one, two or three elements
of $\{1,4\}$ is zero modulo seven. This proves that $K$ is empty
and establishes the claimed gap.
