# Two-point rigidity and a height bound for caps four and six

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ have ten elements. Write $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$
for integers $0\le h(S)\le|S|$. Assume the multilinear degrees over
the integers are at most four and six respectively. Let
$A=\{i:h(\{i\})=1\}$, $p=|A|$.

**Theorem.** The exponent $h$ is at most six everywhere. If
$h(S)=|A\cap S|$ for every two-element set, then $p=4$ and this
formula holds on every input. No size assumption on $A$ is needed.

Together with the [two degree-five caps](balanced.md) and the
[smaller-degree result](../general/direct.md), this gives two
statements for **all** complementary integer degree caps on ten bits.

* Agreement with the singleton rule on all pairs suffices for a split.
* Each exponent is at most its own cap plus two. For the degree-six
  side this follows at sizes nine and ten by reflection below, and
  is automatic on smaller sets.

The ten-bit theorem uses exact equality of alternating sums. It
does not apply directly to the modular cube left by deleting matched
pairs. Nor does it rule out a nonsplit with an incorrect pair.

## Necessary equations

Color $A$ red and its complement blue. Put $S^c=X\setminus S$,
$V^c(S)=V(S^c)$, and let $r(S)$ count deletions changing the parity
of $h$. The [reflection calculation](../unpaired/nine.md#1-one-face-determines-all-residues)
applies with ten in place of nine. Indeed the adjacency eigenvalue
at level four becomes $10-8$ and $2|S|=10-\sum_i\chi_{\{i\}}$.
Consequently $p\equiv4\pmod3$ and
$$
 h(S^c)\equiv h(S)+4-2r(S)\pmod6.
$$
Thus $p$ is one of $1,4,7,10$. We start with the
[quartic bound](../general/quartic.md) $h\le9$, so $h(X)=4$.

Use any partition into groups of sizes $P=(P_1,\ldots,P_m)$,
each monochromatic. Empty groups are harmless. A state is $(s,x,y)$
where $s$ counts members of $S$ in each group, $k=\sum s_i$,
$x=h(S)$ and $y=h(S^c)$. Orient the pair by taking the smaller of
$(k,s)$ and $(10-k,P-s)$ lexicographically. On ties take $x\le y$.
Write $i$ for the total number of red members of $S$.

Let $z$ count complementary pairs in every state. These are
nonnegative integers of total 512. The total for each $s$ is
$\prod_j\binom{P_j}{s_j}$, halved in the tie case. We always impose
$x+y$ even, and $x=i$ for $k\le1$. Through rank two, reflection
uses $r=i$ except at an odd pair, where $r=2-i$.

For any table $V$ of degree at most $d$ and any index $L$ of total
size less than $10-d$, the following is a zero row of the right-hand
side, with one coefficient per state,
$$
 (-1)^k \left(
 \prod_j\binom{s_j}{L_j}\, V(S)+
 \prod_j\binom{P_j-s_j}{L_j}\, V(S^c)
 \right).
$$
Indeed the binomial product is a sum of monomials of degree
$\sum_j L_j$. The alternating sum after multiplication by $V$
vanishes since its full monomial cannot occur. The two signs coincide
because ten is even.

Use $R=F-F^c$, $T=G-G^c$. Their caps are three and five because
complementation preserves the highest even-degree terms. The rows
in the checker are for
$$
 (F,G,F^2,FF^c,R^2,RF,RT)
 \quad\text{with caps}\quad (4,6,8,8,6,7,8).
$$
All values are determined by the state. Write $Mz=b$ for the
resulting equations including group totals. For any integer vector
$w$, feasibility implies
$$
 wb\ \ge\ 512\min_j(wM)_j.
$$
A strict violation certifies impossibility. The supplied weights
were found with linear programming. The verification uses only
integer arithmetic and does not assume the optimum was found.

## Bounding the height

Marking a set means putting its red and blue parts into groups
separate from the other red and blue bits. The marked set is then
the unique subset with its count vector. Prescribing $x,y$ there
means omitting columns with incorrect values.

1. To have $y=9$, a singleton must be red, by reflection and the
   size bound. Mark that singleton. One weight per $p$ excludes
   all four cases. Thus $h\le8$.
2. A pair with $y\ge7$ must have $(i,x,y)$ among
   $(0,1,7),(1,0,8),(2,2,8)$ by reflection. Mark the pair.
   Nine weights exclude every feasible choice of colors across the
   four values of $p$.
3. A triple with $y=7$ must have $x=1$ or $3$. Mark the triple.
   Twenty weights exclude all color counts and values of $p,x$
   except $i=0,x=3,p\in\{1,4\}$.
4. For such a triple reflection gives $r\equiv0\pmod3$, so all
   three predecessor pairs are odd or all are even. For a blue
   pair the remaining $(x,y)$ options are $(1,1)$ when odd and
   $(0,4),(2,0),(2,6)$ when even. Make each of the three vertices
   its own group. All permutations of the three edges are induced
   by vertex permutations. Thus there is one all-odd pattern and
   ten multisets in the even case. The 22 remaining weights exclude
   all of them for the two choices of $p$.

This exhausts all places where an exponent above six could occur.

## The pair criterion

Assume all pairs have $x=i$. Use only the two color groups. For
each triple the number of odd predecessor pairs is now $o=i(3-i)$.
Therefore $r=o$ for even $x$, and $r=3-o$ for odd $x$. Enforce
reflection on triples too. With the height bound now proved, one
weight each excludes $p=1,7,10$.

For $p=4$ let $c_j$ be one when $x\ne i$ or $y\ne4-i$ and zero
otherwise. The last weight gives
$$
 10^8cz\le wb-512\min_j\big((wM)_j-10^8 c_j\big)
 =2339305.
$$
The nonnegative integer $cz$ is zero. The conclusion follows on
both members of every complementary pair.

Run the [checker](quartic10.py) beside its [weights](quartic10.json)
using Python 3.10 or later.

~~~text
python -B quartic10.py
Discrepancy bound 2339305 / 100000000
Verified cases by stage [4, 9, 20, 22, 4]
Agreement through pairs implies a split.
Ten coordinates, degree caps (4,6), maximum h at most 6.
~~~
