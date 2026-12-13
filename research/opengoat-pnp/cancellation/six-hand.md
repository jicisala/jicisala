# A direct proof of positivity on six vertices

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this argument. It has not undergone peer review or formal verification.

This argument replaces the enumeration in Section 3 of the
[first-discrepancy proof](first-six.md). It uses the two power identities for four
and five vertices from that section.

Label a $K_{3,3}$ component by $L_1,L_2,L_3$ and $R_1,R_2,R_3$.
Pairs on the same side have weight $4$. The three pairs $L_iR_i$
have weight $-2$ and the other cross pairs have weight $-3$.
For a set $T$ of vertices, let $D(T)$ sum its pair weights and
$E(T)$ sum its triple corrections. We will prove $E(T)>0$ when
$T$ consists of all six vertices.

## 1. The necessary four-vertex tests

A mixed triple meets both sides. Call it matched if it contains some
$L_iR_i$. A pure triple lies on one side. Call the larger choice of
correction **high** and the smaller **low**. The choices follow from
the triple identity (3) in Section 2.

| Triple type | Number | Pair sum | Low | High |
|---|---:|---:|---:|---:|
| Matched mixed | 12 | $-1$ | $-2$ | 5 |
| Unmatched mixed | 6 | $-2$ | 0 | 2 |
| Pure | 2 | 12 | 0 | 16 |

Write $m,p,c$ for the numbers of high triples of these three types
in that order. Use subscripts for counts inside a subset. The total
correction is

$$
 E=-24+7m+2p+16c.
$$

For a four-set $C$, the second power minus the first is
$v=3(4+D(C)-E(C))$. If $v\ne0$, let $\lambda$ denote the largest
power of two dividing $|v|$. The smaller of the two powers must be
$\lambda$, so $\lambda+|v|$ must also be a power of two.

Call a four-set with two vertices on each side aligned if both sides
use the same pair of indices. Otherwise the two index pairs meet in
exactly one index. The possible four-set types give the following
formulas by summing the six edge weights and four triple corrections.

| Type of $C$ | $D(C)$ | $E(C)$ | $v/3$ |
|---|---:|---|---|
| Three on one side | $4$ | $-4+7m_C+2p_C+16c_C$ | $12-7m_C-2p_C-16c_C$ |
| Aligned | $-2$ | $-8+7m_C$ | $10-7m_C$ |
| Two on each side, unaligned | $-3$ | $-4+7m_C+2p_C$ | $5-7m_C-2p_C$ |

We need only three consequences.

1. With three on one side, $p_C$ is zero or one. If $c_C=0$ and
   $m_C=0$ or $1$, then $p_C=1-m_C$. If $c_C=1$ and $m_C=0$,
   then $p_C=0$. Indeed the excluded triples $(c_C,m_C,p_C)$ are
   $(0,0,0),(0,1,1),(1,0,1)$, giving $v=36,9,-18$. The respective
   values of $\lambda+|v|$ are $40,10,20$.
2. For an aligned set, $m_C=0$ or $2$. The other choices $1,3,4$
   give $v=9,-33,-54$ and $\lambda+|v|=10,34,56$.
3. For an unaligned set with two on each side, if $m_C=0$, then
   $p_C$ is even. Indeed $p_C=1$ would give $v=9$.

## 2. Reducing to one configuration on five vertices

Each matched mixed triple lies in exactly one aligned four-set.
By consequence 2, $m$ is even. Suppose $E\le0$. The formula for
$E$ forces $m=0$ or $2$.

Call the configuration with all matched mixed triples low, all
unmatched mixed triples high and both pure triples low the reference
configuration. For $i=1,2,3$ let $a_i$ be the high indicator of the
unmatched triple consisting of $R_i$ and the two left vertices with
indices different from $i$. Let $b_i$ be the indicator after exchanging
left and right.

**Case $m=0$.** By consequence 1 on all three left vertices together
with $R_i$, all $a_i$ equal one minus the high indicator of the pure
left triple. The symmetric assertion holds for all $b_i$. Any
unaligned set with two on each side contains one unmatched mixed
triple of each orientation. Consequence 3 forces their indicators
to agree. Hence the two pure triples have the same indicator. If
both are high, $E=-24+32=8$. Otherwise we have the reference
configuration.

**Case $m=2$.** Both pure triples are low since $-24+14+16>0$.
By consequence 2 the two high matched triples occupy one aligned
four-set, say $L_1,L_2,R_1,R_2$. Let $x_i$ be the high indicator
of $L_1,L_2,R_i$ and $y_i$ that of $R_1,R_2,L_i$, for $i=1,2$.
Then $x_1+x_2+y_1+y_2=2$. By consequence 1,

$$
 a_i=1-x_i,\quad b_i=1-y_i\quad(i=1,2),\qquad a_3=b_3=1.
$$

The set $L_1,L_3,R_2,R_3$ contains no high matched triple, so
consequence 3 gives $a_2=b_1$, or $x_2=y_1$. Similarly
$L_2,L_3,R_1,R_3$ gives $x_1=y_2$. After interchanging indices
one and two if necessary, $x_1=y_2=1$ and $x_2=y_1=0$.
The only changes from the reference configuration are the high
matched triples recorded by $x_1,y_2$ and the low unmatched triples
recorded by $a_1,b_2$. All four contain $R_1$.

## 3. The five-set contradiction

In either case the five vertices $T=\{L_1,L_2,L_3,R_2,R_3\}$ carry
the reference configuration. Their four within-side pairs, two
matched cross pairs and four other cross pairs give $D(T)=0$.
There are six matched mixed triples, three unmatched mixed triples
and one pure triple, giving $E(T)=-6$.

For each four-set $C\subset T$, the first power is
$4+D(C)+E(C)+g_C$. The values of $v$ are positive here, so this
first power equals $\lambda$. This determines all five corrections.

| Type | Number | $D(C)$ | $E(C)$ | $v$ | First power | $g_C$ |
|---|---:|---:|---:|---:|---:|---:|
| Three on one side | 2 | 4 | $-2$ | 30 | 2 | $-4$ |
| Aligned | 1 | $-2$ | $-8$ | 30 | 2 | 8 |
| Two on each side, unaligned | 2 | $-3$ | 0 | 3 | 1 | 0 |

Thus $\sum_{C\subset T,\,|C|=4}g_C=0$. The five-set identity requires
the sum of two powers of two to equal

$$
36+9D(T)-3E(T)+3\sum_{C\subset T,\,|C|=4}g_C=36+18=54.
$$

But $54=32+16+4+2$ has four ones in binary. This contradiction
proves strict positivity on the component.
