# Fourth-rank counts at a marked two-red triple

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the argument and the integer
certificates. This research note has not undergone peer review or
formal verification.

Take the [eleven-coordinate problem](three2.md) with integer caps
five and six, two red vertices $A$, nine blues $B$ and exactly three
pairs with incorrect first exponent. Write a state as
$(x,y)=(h(S),h(X\setminus S))$.

**Theorem.** Suppose there is a blue pair of state $(2,7)$ and a
blue triple of state $(1,0)$. Then at least six blue triples have
state $(2,7)$. In particular at least six eight-sets have exponent
seven.

We exclude inventory 38 of the last list in [the data](three2.json),
reducing the [28 necessary inventories](surplus2.md) to 27. Among
the eight surviving high-blue-pair inventories in that result,
the blue triple $(1,0)$ occurs only in 34, 35 and 38. Their counts
of blue triples of state $(2,7)$ are eight, six and one respectively.
The argument leaves inventories 34 and 35 open.

In inventory 34 there is a unique blue vertex $u$ with $A\cup\{u\}$
of state $(3,6)$. We also prove that $u$ lies in both the high pair
and one low pair. The two reds occur in 15 and 14 one-red triples
of even first exponent, in some order.

## Three sums on four-sets

In inventories 34 and 38 the high pair $E$ has state $(2,7)$ and
the two low pairs have state $(2,1)$. All three are blue and the
[low pairs are disjoint](lowmatch.md). All other pairs have state
$(a,5-a)$ with $a$ reds. There is a unique $u$ as above in both
inventories. For the other eight blues $i$, the states of
$A\cup\{i\}$ are five copies of $(1,4)$ and three of $(2,3)$.

Let $F=2^h$, $G=2^{|S|-h}$ and use superscript $c$ for composition
with complementation. Each of $F,F^c,G-G^c$ has degree at most five
since the degree-six terms of $G$ cancel under subtraction. For any
of these functions put $f_k$ equal to its sum on $A\cup Y$ with
$Y\subseteq B$ and $|Y|=k$. The mean $f_k/\binom9k$ is a polynomial
of degree at most five, by averaging each monomial. Interpolating
at $0,1,6,7,8,9$ gives
$$
 f_2=-10f_0+4f_1+f_6-4f_7+10f_8-20f_9.
$$
All terms on the right use the low inventory or its complement.
The respective values of $f_2$ are $291,762,-99$ in both cases.

On the 36 four-sets with both reds let $a_i,b_j$ count the first
exponent $i$ and the second exponent $j$. Enumerate the nonnegative
integer vectors satisfying
$$
 \sum a_i=\sum b_j=36,\quad \sum 2^ia_i=291,\quad \sum 2^jb_j=762,
 \qquad \sum 2^{4-i}a_i-\sum 2^{7-j}b_j=-99
$$
with $0\le i\le4$, $0\le j\le7$. Require the odd $i$ count to equal
the even $j$ count because $x+y$ is odd. Exactly seven pairs of
vectors remain.

## The eight four-sets through the marked triple

Write $R=(F+F^c)/3$. This is symmetric under complementation and
has degree at most four. Its second difference in the two reds is
$$
 D(Y)=R(A\cup Y)-\sum_{r\in A}R(\{r\}\cup Y)+R(Y).
$$
It has degree at most two on $B$ and is symmetric under complement
there. Write $D_i,D_{ij}$ for its values at a singleton and pair.
Then
$$
 \sum_{j\ne i} D_{ij}=5D_i+\sum_jD_j-6D(\varnothing).
$$
Indeed if the linear and quadratic coefficients are $c_i,c_{ij}$,
symmetry gives $\sum_{j\ne i}c_{ij}=-2c_i$. Substitution proves the
formula. Here $D(\varnothing)=3$, $D_u=23$ and $\sum_jD_j=57$, so
the sum at $u$ is 154.

Enumerate the [star at a blue vertex](surplus2.md#three-further-exclusions)
at $u$ with its known two-red triple. Use indicators $d,e$ for
whether $u$ lies in a low or high pair, respectively. Its pair sum
of $R$ is now $100-9d+33e$. If $P,L$ are the global sums on pairs
and singletons, its triple sum is $P+5(100-9d+33e)-6L+66$. Keep the
same inequalities on the numbers $w,v$ of changed-parity triples
through $u$ with zero and one red. Thus $w\equiv1$, $v\equiv2$
modulo three and $0\le2w-v\le3W-V$ in the earlier notation.

Let $r$ be the $R$ sum on the 16 one-red triples through $u$.
For $Q_i=A\cup\{u,i\}$ with $i\in B\setminus\{u\}$ we need
$$
 \sum_i R(Q_i)=154+r-(88-9d+33e).
$$
This follows by expanding $D_{ui}$. Enumerate multisets of eight
states with this sum and with both exponent counts bounded by one
of the seven pairs of vectors. The number of odd first exponents
must be one modulo three by adjacency at $A\cup\{u\}$, which has
two odd predecessors.

For a state $(x,y)$ at $Q_i$, reflection gives the residue $p_i$
of the number of odd predecessors. It is $(x+5-y)/2$ modulo three
for even $x$ and $4-(x+5-y)/2$ for odd $x$. Choose the five indices
$C$ for which $A\cup\{i\}$ is odd. Among the two one-red predecessors
of $Q_i$, the number having even first exponent is exactly the least
nonnegative residue of $3+\mathbf1_{i\in C}-p_i$ modulo three.
Require some choice of $C$ for which these eight numbers sum to
$v$. This leaves 671 records for 34 and 1,414 for 38.

## Splitting the reds and testing the high pair

Use the [two-red division test](blueeven.md) for the global counts
of one-red triples. Take the lexicographically smaller vector as
the first red's vector. Divide the star's one-red counts between
the reds with eight for each, bounded coordinatewise by those
global counts. The number of even first exponents assigned to the
first red must be one modulo three by adjacency at its pair with
$u$. Indeed this pair is odd with one odd predecessor, and the
two-red extension is odd.

Use the [population equations and inequalities](../higher/flowproof.md)
with the [height bound seven](peakfinal.md) and blocks
$\{u\}, E\setminus\{u\},B\setminus(E\cup\{u\})$ followed by the
two separate reds. Prescribe the high pair, allow just the stated
ordinary and low pairs and impose two low pairs. Fix all triple
totals, the star, both fourth-rank count vectors, the multiset on
the $Q_i$ and the one-red divisions. For any four-set containing
both reds retain only states of opposite parity occurring in the
sense that both entries have positive counts in some common pair
of vectors.

| Inventory | $e$ | Inputs | Integer inequalities | Remaining |
|---|---:|---:|---:|---:|
| 34 | 0 | 7 | 1 | 0 |
| 34 | 1 | 1,605 | 28 | 207 |
| 38 | 0 | 18 | 2 | 1 |
| 38 | 1 | 3,293 | 14 | 0 |

All 207 records have $d=e=1$. In state order
$(0,1),(0,7),(2,3),(3,0),(3,6),(1,4)$ their first red has
one-red counts $(0,0,15,0,2,19)$, proving the additional restrictions.

For the single remaining record of 38, one or two low pairs meet
$E$ by the [high-pair graph test](surplus2.md#the-high-blue-pair).
Prescribe that count. Enumerate counts for the two triples joining
$E$ to a red, and the two triples joining $A$ to a vertex of $E$.
Bound them by the global totals, omitting $A\cup\{u\}$ from the
second group since $e=0$. Also prescribe the number of odd blue
triples containing $E$, from zero through seven. Together with the
odd extensions of $E$ by a red the total must be two modulo three
by adjacency. This yields 222 inputs. Eleven further inequalities
exclude them all.

## Verification

The [enumerator](fourth2.py) and [checker](orbit38.py) use Python
3.10 or later with the standard library. The [integer weights](orbit38.json)
were found with numerical optimization. For each system $Mz\le b$
with equality rows first, the checker verifies nonnegative weights
on inequalities and discards a case only when
$wb<1024\min_j(wM)_j$. This is impossible for nonnegative counts
of total mass 1,024.

After the [preceding checks](surplus2.md#verification), run the following
commands in this directory.

~~~sh
python -B fourth2.py
python -B orbit38.py
~~~
