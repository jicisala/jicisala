# Exact pairs and triple parity for two degree-five factors modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof and arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $|X|=10$ and $0\le h(S)\le |S|$ be an integer on each subset.
Suppose the multilinear membership degrees of $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$ are both at most five **modulo 63**.
Write $A$ for the set of red bits, those with singleton exponent one,
and $s(S)=|S\cap A|$. Other bits are blue.

**Theorem.** Assume $h=s$ on pairs and $h\equiv s\pmod2$ on triples.
Then $|A|=5$ and $h\equiv s\pmod6$ on all inputs.

## Counting pure triples

By [the reflection argument](../frontier/balanced.md#reflection),
$t=(-1)^h$ has only Walsh level five modulo three and
$p=|A|\in\{2,5,8\}$. Its sum over triples is zero modulo three,
since the sum there of any level-five character is the coefficient
of $z^3$ in $(1-z)^5(1+z)^5$. By hypothesis the same sum is the
coefficient of $z^3$ in $(1-z)^p(1+z)^{10-p}$. This is $8$ or $-8$
at $p=2,8$, respectively. Thus $p=5$.

Write $S^c=X\setminus S$, $x=h(S)\bmod6$ and $y=h(S^c)\bmod6$,
using the representatives from zero to five. If $o$ immediate
predecessors have odd exponents and $l=|S|$, reflection gives
$$
 y\equiv x+5-2r\pmod6,\qquad
 r=\begin{cases}o&x\text{ even},\\ l-o&x\text{ odd}.\end{cases}
$$

The two symmetric sums $P=F+F^c$ and $Q=G+G^c$ have degree at most
four by cancellation. Their standard values are $H(s)$ and $H(l-s)$,
respectively, where $H(j)=2^j+2^{5-j}$ for $0\le j\le5$.
These standard tables are also symmetric quartics. Denote the
discrepancy from a standard value by $\delta$, using the standard
values $2^s$ for $F$ and $2^{l-s}$ for $G$.

The discrepancies $\delta P,\delta Q$ vanish through pairs. For a
symmetric quartic with coefficients $c_K$ vanishing through pairs,
comparing coefficients under complement at a singleton $v$ and
at a triple $T$ gives
$$
 \sum_{\substack{K\ni v\\ |K|=3,4}}c_K=0,\qquad
 2c_T+\sum_{\substack{K\supset T\\ |K|=4}}c_K=0.
$$
Sum the second equation over $T$ through $v$ and subtract it from
three times the first. It follows that the sum of the cubic
coefficients through each point vanishes modulo 63.

A wrong triple exponent differs from the standard one by two in
absolute value. Reflection determines the cubic coefficients
$(\delta P,\delta Q)$ at such a triple, according to the number of reds.

| Reds | Exponent | $\delta P$ | $\delta Q$ |
| ---: | ---: | ---: | ---: |
| 0 | 2 | $-27$ | $-9$ |
| 1 | 3 | $-9$ | $-9$ |
| 2 | 0 | $-9$ | $-9$ |
| 3 | 1 | $-9$ | $-27$ |

Subtracting the two cubic sums at each red bit shows that 18
times the number of wrong all-red triples there is zero modulo 63.
The count is a multiple of seven and at most six, so is zero.
Likewise all-blue triples are correct.

## A six-bit restriction

Fix one red bit and all five blues. Number the blues from 1 to 5.
Only the ten triples containing the red bit can still be wrong on
this restriction. Record them as edges of a graph on the five
blues, and let $m$ be its number of edges. Each wrong triple has
$$
       (\delta F,\delta G,\delta P,\delta Q)=(6,-3,-9,-9)
                       \pmod{63}.
$$

Denote by $u_i$ the exponent on the four blues omitting $i$.
Denote by $w_{ij}$ the exponent on the red bit and the three blues
omitting $i,j$. Thus $w$ is an edge coloring of the complete graph
on five points, with colors $0,\ldots,4$. The exponent on all five
blues is $b_0$, and that on the five-set omitting blue $i$ is $a_i$.
On a four-set with $s=0,1$ reds and exponent $x$, the correct parity
on triples gives $r=s$ if $x\equiv s\pmod2$, and $r=4-s$ otherwise.
Thus the four discrepancies on each four-set follow from its color
composition and exponent alone.

On a five-set, the predicted value of $\delta P$ is the sum of
its four-set discrepancies minus the sum of its triple discrepancies.
This follows from the vanishing fifth coefficient since the discrepancies
vanish through pairs. The same holds for $\delta Q$. In particular
the five blue bits give a test on the multiset of the $u_i$ and $b_0$.

For the full six-set let $x,y$ be its exponent and that of its
complement, the four remaining reds. Test reflection using the six
exponents $a_i,b_0$ at the immediate predecessors. Also require
$y\le4$ and reflection in the reverse direction, with four odd
predecessors at the all-red quartet.

Use subscripts to denote sums of raw discrepancies at the indicated
sizes inside the six-set. The necessary tests are
$$
\begin{aligned}
 2^x &\equiv 2+\delta F_5-\delta F_4+6m,\\
 2^{6-x} &\equiv 32+\delta G_5-\delta G_4-3m,\\
 2^x+2^y &\equiv 18+\delta P_4+18m,\\
 2^{6-x}+2^{4-y} &\equiv 33+\delta Q_4+18m
 \qquad\pmod{63}.
\end{aligned}
$$
The first two equations use the vanishing sixth coefficient. The
last two use quartic interpolation, which gives the sum at size
four minus twice the sum at size three. These tests only depend on
the multisets of $u,w,a$, on $b_0,m$, and on $x,y$. The
[Python checker](star55.py) enumerates these multisets and groups
the candidate five-set exponents by the four target residues, so it
can compare with the lower inputs by dictionary lookup.

## Incidence constraints and result

There are 1,639 surviving records before assigning the multisets
to labeled positions. By permuting blues put $u$ in sorted order.
Try all orderings of the $a_i$, sorted within ties in $u$.

For each $i$, consider the five-set omitting $i$. Its four-set
exponents are $u_i$ and the four colors incident to $i$. Its number
$d_i$ of wrong triples is the number of graph edges avoiding $i$.
Enumerate every sorted row of four incident colors and $0\le d_i\le6$.
Require reflection at $a_i$ and the two fifth-coefficient tests above.
Both $P$ and $Q$ have baseline 18 here, and each prediction adds
$9d_i$ to the sum of its four-set discrepancies.

The five incident rows together must use each color twice its
multiplicity in $w$, and $\sum_i d_i=3m$ since each edge avoids
three points. The vector of degrees $m-d_i$ must be realizable
by a simple graph, checked against all $2^{10}$ graphs.
The rows must also be realizable by a coloring of the ten edges.
The checker tries every color still available at both endpoints of
each successive edge. These tests preserve every true assignment.

Run **python -B star55.py** with Python 3.10 or later. The result
is `1639 1`. The sole surviving record has $m=0$, all $u_i=b_0=0$,
and all $w_{ij}=a_i=1$. Thus all triples with one red are correct.
Exchanging $F$ and $G$ preserves both degree caps and the hypotheses,
so all triples with two reds are correct as well. Now apply the
[triple criterion](through3.md) on ten bits to conclude.
