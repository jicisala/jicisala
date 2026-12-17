# Exact triples determine a modular quintic split on ten bits

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof and finite check. This research
note has not undergone peer review or Lean verification.

Let $X$ have ten elements. Suppose $0\le h(S)\le |S|$ is integral,
and $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear
membership degrees at most five modulo 63. Let $A$ consist of the
red bits, those with singleton exponent one. The others are blue.
Write $s(S)=|S\cap A|$.

**Theorem.** Assume $h(T)=s(T)$ on every triple. Then $|A|=5$ and
$h(S)\equiv s(S)\pmod6$ for every input. There is no hypothesis on
pairs or on any larger inputs.

The [triple sum argument](star55.md#counting-pure-triples) already
gives $|A|=5$ from triple parity. We recover pairs from the exact
triple values using two symmetric quartics.

## Pair graphs and discrepancies

Write $P=F+F^c$ and $Q=G+G^c$, with the superscript denoting
complementation of inputs. Their discrepancies $\delta P,\delta Q$
from the standard values $2^s+2^{5-s}$ and $2^{|S|-s}+2^{5-|S|+s}$
are symmetric quartics modulo 63 and vanish through singletons.

Join two points when their pair exponent is one. At each point $v$
let $d_v$ count its neighbors of the same color, and $c_v$ count
its missing neighbors of the opposite color. The number of sign-changing
flips at that singleton is $5-d_v+c_v$ if red and $5+d_v-c_v$ if blue.
By the [neighbor identity](../frontier/balanced.md#reflection),
$$
                          c_v\equiv d_v\pmod3.
$$

The graph determines the raw triple discrepancies. Indeed on a triple
with $i$ reds and $o$ edges, its exponent is $i$, so the number $r$
of parity-changing deletions is $o$ for even $i$ and $3-o$ otherwise.
By reflection the complementary exponent is
$y=(i+5-2r)\bmod6$. Thus
$$
 \delta P=2^y-2^{5-i},\qquad
 \delta Q=2^{7-y}-2^{2+i}\pmod{63}.
$$
On a pair the same reflection calculation gives the following table.
Correct pairs have zero discrepancy.

| Incorrect pair | $\delta P$ | $\delta Q$ |
| --- | ---: | ---: |
| Both red, exponent zero or one | $-9$ | $-27$ |
| Both blue, exponent one or two | $-27$ | $-9$ |
| Mixed, exponent zero | $-9$ | $18$ |
| Mixed, exponent two | $18$ | $-9$ |

Write $w_v$ for the number of wrong same-color pairs through $v$,
and $z_v$ for the number of mixed pairs of exponent two through it.
These satisfy $d_v\le w_v\le4$ and $0\le z_v\le c_v\le5$.
Let $U_v,V_v$ be the sums through $v$ of the pair discrepancies
in $\delta P,\delta Q$, respectively. Put $(a_v,b_v)=(9,27)$ on
reds and $(27,9)$ on blues. The table gives
$$
        U_v=-a_v w_v-9c_v+27z_v,\qquad
        V_v=-b_v w_v+18c_v-27z_v\pmod{63}.
$$

## Recovering the counts

Let $p_v,q_v$ denote the sums through $v$ of the raw triple
discrepancies in $\delta P,\delta Q$. Write $p,q$ for their totals
over all triples, and $U,V$ for the analogous totals over all pairs.
Apply the [singleton incidence identity](parity23.md#1-incidences-at-singletons)
to each quartic separately. It gives
$$
                  p_v=4U_v+U,\qquad q_v=4V_v+V\pmod{63}.
$$
Summing the first equation gives $3p=18U$, since every pair
appears twice and every triple three times. Hence $U=-p$ modulo
seven. Similarly $V=-q$ modulo seven. Taking the inverse of four
in that field gives
$$
           U_v=2(p_v+p),\qquad V_v=2(q_v+q)\pmod7.
$$
Since $a_v+b_v=36$, the pair table then forces
$$
           w_v=2c_v-U_v-V_v,\qquad
           z_v=-U_v-a_vw_v-9c_v\pmod7.
$$
The integer bounds on $w_v,z_v$ admit at most one lift of these
residues. Reject any graph failing those bounds. For every remaining
graph recompute $U_v,V_v$ modulo 63 and check the two incidence
identities there, using $2U=\sum_vU_v$ and $2V=\sum_vV_v$.
Also require the sum of $z_v$ over the red points to equal the sum
over the blue points since each indicated pair meets each class once.

## Enumeration and conclusion

The [Python checker](exact3.py) represents a graph on five points
by a ten-bit integer using pairs in lexicographic order. Try all
$2^{10}$ graphs, keeping those with minimum code under the 120 point
permutations. Choose a pair of these representatives with repetition,
in nondecreasing order. This is permissible since permutations
within each color and exchanging the factors preserve the hypotheses.
Their edge counts must agree modulo three by summing $d_v\equiv c_v$
over each color.

For each such pair of graphs fill the five-by-five matrix of missing
mixed edges. Try all first four rows with the prescribed sums modulo
three. Each column sum condition forces its last entry modulo three.
Reject residue two, then check the last row sum. Thus every possible
graph occurs after some allowed relabeling. The procedure does not
require that every accepted set of numerical counts be realizable.

Run **python -B exact3.py** with Python 3.10 or later. The output is
`34 365592 391 1`. There are 34 same-color representatives and
365,592 combined graphs. The bounds after reduction modulo seven
leave 391 graphs. The remaining checks leave one, with $w_v=c_v=0$
at every point. Thus all pairs are correct and the
[exact-pair and triple-parity theorem](star55.md) applies.
