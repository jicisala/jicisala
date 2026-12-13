# Excluding exactly nine exceptional quintets

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Keep the hypotheses and notation of the [distance proof](distance.md).
With exactly five reds and $b\ge5$, any positive number of exceptional
quintets is **at least ten**. It remains to exclude $d=9$. This
step only uses the ternary Walsh hypotheses.

## Vanishing pair sums

Suppose $s(P)=0$ for every pair. Each vertex splitting the nine
quintets into two nonempty groups gives groups of sizes four and
five, by the support bound with $j=1$ on each group. The four have
two signs of each kind, and the five have four of one sign and one
of the other. Thus six columns have the majority sign and three
have the minority sign.

Orient each splitting vertex's incidence row to select the four
columns on its smaller side, complementing the row if needed.
The signed sum on the intersection of any two oriented rows is
still zero modulo three, by subtraction from the zero singleton
and total sums. Each oriented row selects two columns of each
sign. Thus the two intersection sizes are in $\{0,1,2\}$ and
are exactly equal.

There are only three possible minority pairs. Equal minority pairs
force equal majority pairs, and distinct ones force intersecting
majority pairs. At most three pairwise intersecting pairs cover
at most four columns. This leaves two majority columns identical
in every oriented row. Undoing the complements and restoring the
constant rows leaves them identical, contrary to distinctness.

## A nonzero pair sum

Fix $P=\{u,v\}$ with $s(P)\ne0$. The [unused vertex bounds](distance.md#unused-vertices)
apply unchanged when $m\ne0$ in the field. When $m=0$, an unused
vertex would again give zero triple and quartet sums, with at least
seven exceptional quintets through $P$. Some exceptional quintet
must contain $u$ and miss $v$ by the zero singleton sum. Choose
two other points $x,y$ in it. The sum
$$
 s(\{u,x,y\})-s(\{u,v,x,y\})=0
$$
forces a second exceptional quintet containing $u$ and missing $v$.
Interchanging $u,v$ gives at least eleven quintets in total.

Thus all five reds are used. Write $\mu=m\bmod3$ in $\{0,1,2\}$.
Since $b\ge5+3c+\mu$, the number of used blues is at least
$5+3c+\mu-L_\mu$ where $(L_0,L_1,L_2)=(0,1,5)$.
The [checker](ninth.py) repeats the [incidence enumeration](distance.md#a-small-incidence-enumeration)
for nine columns, testing each triple as soon as its final vertex
is chosen. A used blue vertex meets at least two columns by the
singleton sum. Stop a branch if even half the remaining column
deficit would give too few used blues.

The numbers of red prefixes before the blue search are shown by
the number $p$ of positive columns. Only multiples of three occur
since $2p-9=0$ in the field.

| $c$ | $\mu$ | $p=0$ | $p=3$ | $p=6$ | $p=9$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 28 | 124 | 70 | 41 |
| 1 | 1 | 45 | 109 | 74 | 27 |
| 1 | 2 | 28 | 61 | 42 | 27 |
| 2 | 0 | 63 | 239 | 150 | 36 |
| 2 | 1 | 46 | 116 | 82 | 27 |
| 2 | 2 | 63 | 139 | 97 | 27 |

No completed table has distinct columns and a nonzero pair sum.
Run `python -B ninth.py` with Python 3.10 or later to reproduce this
calculation using only the standard library.
