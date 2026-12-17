# Three incorrect pairs force at least 21 triple parity changes

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument and integer certificates.
This research note has not undergone peer review or formal verification.

Work in the [eleven-coordinate problem](ranks.md) with degree caps five
and six. Assume five red singletons and exactly three pairs at which the
exponent differs from the number of reds. On a triple call a difference
in parity between these two integers a parity change.

**Theorem.** At least 21 triples change parity.

Use $A,B$ for red and blue. By the [three-pair theorem](thirdface.md)
pair parities are ordinary and the three errors have complementary
exponents $1,1,7$. The [height test](apex.md) gives $h\le7$.

## A graph test on the four counts

Let $n,s,w,d$ count parity changes of types $AAA,BBB,AAB,ABB$
respectively. For a pair $e$ of the same color, let $m_e$ count the
changed monochromatic triples containing it. The number of changes on
its mixed extensions is $m_e$ modulo three. Indeed, the
[odd extension congruences](parity.md#red-incidences) agree with the
standard table at every pair. Changing a monochromatic triple and
changing a mixed triple give opposite signs for the same-color pair.
In particular $w,d$ are multiples of three by summation.

For a palette of $k$ vertices and $j$ changed monochromatic triples,
let $C(k,j)$ contain every possible vector of the residues of $m_e$
in $\{0,1,2\}$, over all choices of the $j$ triples. Let $c(k,j)$ be
the minimum coordinate sum over these vectors. Necessarily

$$
w\ge c(5,n),\qquad d\ge c(6,s).
$$

Both minima can be tabulated by adding triples in increasing order.
When incrementing a count the residue increases by one, except that
it decreases by two on reaching a multiple of three.

## Reduction to ten patterns

Suppose $n+s+w+d\le20$. Run the [rank enumeration](ranks.md#theorem-2)
with the specified errors and no triple of complementary exponent eight.
If $p,q$ count odd monochromatic and odd mixed triples, respectively,
then $q$ is divisible by three and

$$
s=p-10+n,\qquad d=75-q+w.
$$

The ten red triples contain $10-n$ odd ones, and the 75 triples of
type $ABB$ contain $75-d$ odd ones, proving these formulas.
Consequently $|p-10|+|75-q|\le20$. Select $n,w$ subject to the
formulas, the bounds above and the total limit. Enumerate the
corresponding divisions by color using the same weighted incidence sum
as [the red-incidence test](parity.md#red-incidences).

Use the [population inequalities](parity.md) with the division imposed.
Then mark the unique pair of complementary exponent seven as its own
block and impose that exponent. For every certificate with weights
$u$ nonnegative on upper bounds, unrestricted on equalities, the
system $Mz\le b$ requires $ub\ge1024\min_j(uM)_j$ by the total mass
of the nonnegative counts.

| Stage | Input rows | Surviving rows |
|---|---:|---:|
| No marked pair | 999 | 156 |
| Marked pair blue | 12 | 9 |
| Marked pair red | 144 | 38 |

The 47 survivors have the following distinct count patterns.

~~~text
 n  s  w  d
 0  6  0 12
 0  6  6  6
 0  9  0  6
 0  9  0  9
 1  1  6  3
 1  1  9  6
 1 10  6  0
 2  2  9  6
 3  0  6  6
 3  0  6  9
~~~

## Mixed extensions

For blue vertices $v,u$ let $B_{vu}$ consist of the reds $i$ where
$ivu$ changes parity. For each $v$ let $P_v$ be the graph on the
reds with edge $ij$ when $ijv$ changes parity. At the mixed pair $iv$
changes of the two types give opposite signs, so

$$
\deg_{P_v}(i)\equiv\sum_{u\ne v}[i\in B_{vu}]\pmod3.
$$

When $w=0$, for each red $i$ the blue edges $vu$ with $i\in B_{vu}$
form a graph whose degrees are all zero or three. Every nonempty
such graph has four or six nonisolated vertices by the degree sum,
hence six or nine edges. For $d=6,9$ test one such graph. For $d=12$
test two six-edge graphs, permitting repetition. The sum of their
edge indicators has entries at most two, so it must belong to $C(6,s)$.
None passes.

For $w>0$, the vector of $|B_{vu}|$ comes from an element of $C(6,s)$
by adding three on a subset of the pairs, giving total $d$ and entries
at most five. Try every such vector up to blue relabeling. Enumerate
the sets $B_{vu}$ of those sizes, using red labels in order of first
appearance when reading the lists in pair order. This is possible by
assigning consecutive unused labels to new elements of each list.
No red choice has been fixed at this stage.

For each $v$, list all graphs on the five reds having the required
degree residues. Choose a graph from each list, requiring $w$ edges
in total and the sum of their edge indicators modulo three to belong
to $C(5,n)$. The checker may sort the lists because only these sums
remain to be tested. It prunes a branch if even the smallest remaining
edge counts exceed the budget. None of the patterns passes, proving
the theorem.

Run **python -B distance.py** with Python 3.10 or later. The
[checker](distance.py) and [weights](distance.json) use the preceding
theorems as inputs. Numerical optimization found the weights. Verification
uses only Python integer arithmetic and the local verification modules.
