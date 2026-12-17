# A majority argument for blue degree 65

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and arithmetic checks. This research note has not undergone peer review or Lean verification.

Use the [odd-cap setting and small-input hypothesis](odd87.md).
The first exceptional integer rank $k$, if any, cannot have blue
degree $m=a-k=65$ while its discrepancies vanish modulo 63.
This conclusion allows arbitrarily small negative powers of 64
in the normalized row. It reduces the possible early ranks to
$$
                         16\le k\le a-66.
$$
In particular at $a=81$ the first discrepancy would have gap three
or nine and $b\ge a+k$. This proves a fixed split for $a=81,b\le116$.
The assumption on inputs of size less than $a$ is retained throughout.

## A counting lemma

Let $\mathcal A$ be a family of 65-subsets of a finite set $B$.
Write $n(Y)$ for the number of its members contained in $Y$. Assume
$$
                       n(Y)\equiv0,1\pmod{65}
                  \qquad(Y\subseteq B).
$$

**Lemma.** There is a set $C$ of size at most 70 containing every
member of $\mathcal A$.

Label a 65-set high if it belongs to $\mathcal A$, low otherwise.
Recursively label each larger set by the majority of the labels of
its one-point deletions. In fact **at most one deletion disagrees**.
For 66-sets the possible counts are $0,1,65,66$, proving this claim.

For a set $Y$ of size $s\ge67$, make a graph on its points with
edge $xy$ when $Y\setminus\{x,y\}$ is high. By induction, the vertex $x$
has degree at least $s-2$ if $Y\setminus\{x\}$ is high and at most
one otherwise. If there are $h$ vertices of the first kind and $l$ of
the second, counting edges across the two classes gives
$h(l-1)\le l$. If both counts are at least two this forces $h=l=2$,
impossible. The majority is therefore well defined with the stated
property.

### Maximal subsets of the opposite label

Every low set $Y$ contains at most one inclusion-maximal high subset.
Every high set of size at most 69 similarly contains at most one
inclusion-maximal low subset. Here all labels concern sets of size
at least 65.

Prove each assertion by induction on $s=|Y|$. Both hold at sizes
65 and 66. For a low $Y$ count high 65-sets inside $Y$, and for a high
$Y$ count low 65-sets. In the respective ranges the count is always
zero or one modulo 65, since
$\binom{s}{65}\equiv1\pmod{65}$ for $65\le s\le69$.

Let $F_1,F_2$ be distinct maximal subsets of label opposite to $Y$.
They must have union $Y$. Indeed a proper union would either have
their label, contradicting maximality, or the label of $Y$, contradicting
the induction hypothesis on that union.

If at least one such maximal subset has size greater than 65, order
the pair so that $|F_1|>65$ and $|Y\setminus F_2|\ge2$. This can always
be done because at most one opposite subset has size $s-1$. Choose
$x\in Y\setminus F_2\subseteq F_1$ such that $F_1\setminus\{x\}$ keeps
the label of $F_1$, using the one-deletion property. The set
$Y\setminus\{x\}$ strictly contains $F_2$ and has the label of $Y$
by maximality. By induction $F_2$ is its unique maximal opposite
subset, so must contain $F_1\setminus\{x\}$. This contradicts the
presence of another point in $Y\setminus F_2$.

Thus if there are several maximal opposite subsets, they are all
65-sets, with pairwise disjoint complements in $Y$. Their number
is between two and $\lfloor s/(s-65)\rfloor\le33$ for $s\ge67$.
This contradicts the required residue, proving the two assertions.

### No high 71-set

For a high 70-set the number of low 65-subsets is 13 or 14 modulo 65
because $\binom{70}{65}\equiv14$. There must be several maximal low
subsets. If there were just one, of size at most 69, all the low
65-subsets would lie inside it, giving residue zero or one instead.
The preceding union and deletion arguments still apply, as they
only require uniqueness on proper high subsets. All the maximal low
subsets are therefore 65-sets with disjoint five-point complements.
There are exactly 13 or 14 of them. In particular every 69-subset
contains at most one low 65-set, so is high. Indeed a low 69-set has
a chain of low deletions down to a low 66-set, which itself has at
least 65 low 65-subsets.

A high 71-set would have at least 70 high 70-subsets. The remaining
one, if low, would have all its 69-subsets high, because each is in
a second 70-subset. This is impossible, so all 71 deletions are high.
If $D$ is the number of low 65-subsets of the 71-set, each occurs
in six of these deletions. Consequently
$$
                    71\cdot13\le6D\le71\cdot14.
$$
This leaves $154\le D\le165$, whereas $\binom{71}{65}\equiv14$
forces $D\equiv13,14\pmod{65}$. No such $D$ exists.

There are no larger high sets either, since any such set would have
a high 71-subset. If $|B|\ge71$ then $B$ is low, and its unique maximal
high subset, if present, contains every member of $\mathcal A$.
For $|B|\le70$ take $C=B$. This proves the lemma, with $C$ empty if
the family is empty.

## Application to the reciprocal

Let $k$ be the first exceptional red rank and suppose it has no
flipped coefficient. By [the earlier integer bounds](odd87.md#2-earlier-integer-discrepancies)
we have $k\ge16$. Suppose $m=a-k=65$. On a witnessing red row let
$f=2^{h-k}$, $P=f-1$, $V=1/f-1$ be functions on the blue subsets.
We use their multilinear extensions. The values of $f$ are integer
powers of 64. The polynomial $P$ is homogeneous of degree 65, $V$
vanishes to order at least $k$ at the all-twos point, and
$f(B\setminus W)=1$ for $|W|<k$.

The maximum is at most 64. Otherwise an inclusion-minimal maximizer
$T$ of value $M\ge4096$ satisfies
$65\le |T|\le\lfloor64\cdot65/63\rfloor=66$
by the [deletion estimate](zeros.md#three-zeros). For $Y$ strictly
containing $T$ put $u=|Y|-|T|$. Inductively all $u$ deletions keeping
$T$ attain $M$. The same identity gives
$$
        f(Y)\ge\frac{uM-65}{u+|T|-65}\ge\frac{M-65}{2}>M/64.
$$
Thus $Y$ attains $M$ as well, contradicting $f(B)=1$.

Mark a 65-set when the exponent of $f$ to base 64 is odd. Work in the
dyadic rationals modulo 65. Since $64\equiv-1$, the value of $-P/2$
is zero or one on every set, and indicates the marked sets at size
65. Homogeneity makes the number of marked sets inside any input
congruent to this same value. By the counting lemma all marked sets lie on
some $C$ of size at most 70.

A positive coefficient of $P$ is $64-1$ and is therefore on a
marked set. For any $x\in B$ the sum of coefficients involving $x$
is $P(B)-P(B\setminus\{x\})=0$. Thus a point occurring in a negative
coefficient must occur in a positive coefficient as well. It follows
that $P,f,V$ depend only on $C$.

Apply the [three-zero argument](zeros.md#three-zeros) on $C$. The
diagonal of $V$ has zeros of orders at least $65,k,k$ at zero, one
and two. The conditions at the latter two points persist because the
other coordinates do not occur. At $1/2$ this polynomial is strictly
positive by averaging $V+P=P^2/f$ and using $P(C)=0$. Hence its degree
is at least $65+2k>70$, impossible on $C$. This excludes $m=65$.

Run **python -B majority65.py** for the [arithmetic checks](majority65.py).
The counting argument and polynomial deductions are proved in the text.
