# Two counts of exchanges at degrees 21 and 23

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

**Theorem.** Let $a=21$ or $23$ and $b\ge0$. On subsets of $X$ with
$|X|=a+b$, let $0\le h(S)\le|S|$ be integral. Assume $F=2^h$ and
$G=2^{|S|-h}$ have multilinear degrees at most $a,b$. Let $A$ be
the red coordinates, those with singleton exponent one. Write
$p=|A|$ and $r(S)=|S\cap A|$. If $h(S)=r(S)$ whenever $|S|<a$,
then $p=a$ and the equality holds on every input.

## Reduction to a family on the reds

Apply [the small-input interpolation](../higher/powers.md#1-interpolation).
It gives $p\le a$, $p\equiv a\pmod3$, and
$$
 D=F-2^r=\sum_{|K|=a} d_K x_K,\qquad
 F(S)+F(S^c)\equiv 2^{r(S)}+2^{a-r(S)}\pmod{63}.
$$
Since sums of two powers of two with exponents from zero to five
determine their unordered pair modulo 63, $D(S)$ is either zero or
$c_{r(S)}=2^{a-r(S)}-2^{r(S)}$ modulo 63. The second case is called a
flip. The residues differ because $a$ is odd. If $p<a$, there has to be a
blue flip at size $a$, by the Walsh gap in the same interpolation
argument. Evaluating the displayed congruence twice on complementary
inputs, starting at the empty input, gives
$2^p+2^{a-p}\equiv1+2^a\pmod{63}$.

**No reds.** This is possible in the initial tests only at $a=21$.
Call a nonzero coefficient an edge. It is positive and odd.
If $K$ is an edge then $F$ is even on every superset of $K$.
Thus all coefficients on restricting $K$ to one are even. The
coefficient of a disjoint edge would be unchanged by degree, so
edges intersect pairwise. For every input containing at least one
edge the complement therefore has value one. This forces the input
to have value eight modulo 63, including each edge itself.

If an input contains $q>0$ edges, its value is $1+7q$ modulo 63,
so $q\equiv1\pmod9$. Also the value on every edge, and on the
input, is divisible by eight, giving $q\equiv1\pmod8$. Consequently
each $(a+1)$-set contains at most one edge, since $a+1<73$.
But in $F$ modulo three each edge has coefficient one. The
[Walsh support](../general/README.md#1-proof-of-the-reflection-lemma)
is pure of level $a$, so every $(a-1)$-set belongs to a multiple of
three edges, by expanding $x_v=(1-\chi_v)/2$. Taking an edge and
dropping one coordinate gives at least two extensions, impossible.

**Positive red count.** Use the [deletion test](../higher/powers.md#3-odd-first-cap).
Initially allow type $p$ and proceed downwards. Given a flipped
$a$-set with $i<p$ reds, add one more red. Let $u,v$ count the
flipped red and blue deletions, and let $w$ be the flip indicator
of the larger set. We require
$$
 1\le u\le i+1,\quad 0\le v\le a-i,\quad
 u c_i+(v-w)c_{i+1}\equiv0\pmod{63}.
$$
Use $v=0$ if type $i+1$ has already been excluded. The following
are the least passing types, with $p$ listed in the same order.

| $a$ | $p>0$ | Least passing type |
|---:|---|---|
| 21 | 3, 6, 9, 12, 15, 18, 21 | 3, 6, 6, 6, 6, 6, 6 |
| 23 | 5, 11, 17, 23 | 4, 4, 4, 4 |

Thus $p=a$. Suppose a flipped coefficient remains and take the
least red count $i$ of one. Since $D(S^c)\equiv-D(S)$, the
complement must contain a flipped coefficient, giving $2i<a$.
Fix the blue part $J$ of the chosen coefficient and form
$\mathcal H$ from all red $i$-sets $I$ with $I\cup J$ flipped.
Call the members blocks and put $N=|\mathcal H|>0$.

For a red $(i-1)$-set $W$, the number of blocks containing it is
a multiple of $M=63/\gcd(63,c_i)$. Indeed for every $L\subseteq W$
the row at $L$ vanishes modulo 63, so the row at $A\setminus L$
does too. Its coefficient on the blue monomial $x_J$ is $c_i$
times the number of blocks avoiding $L$, modulo 63. Use
inclusion-exclusion over $L\subseteq W$.

Call these counts lower degrees and the numbers of blocks inside
each red $(i+1)$-set upper degrees. A positive upper degree is
a possible $u$ from the deletion test. At each block the number
of other blocks reached by one exchange is at least
$(a-i)(\min u-1)$, by counting insertions first, and at most
$i(M\lfloor(a-i+1)/M\rfloor-1)$ by counting deletions first.
The [integer checker](odd23.py) verifies that the sole remaining
$i$ is 9 for $a=21$ and 10 for $a=23$. In both cases every positive
lower degree is nine, and every positive upper degree seven or nine.

## The surrounding sets of a nonblock

For any red $i$-set outside $\mathcal H$ let $q$ count the positive
lower neighbors obtained by a deletion. Let $s,t$ count the upper
neighbors of degrees seven and nine obtained by an insertion.
Counting exchanges into blocks gives
$$
 9q=7s+9t.                                              \tag{1}
$$
Equivalently, the array of exchanges into blocks has $q$ nonempty
rows of sum nine and $s+t$ nonempty columns of sum seven or nine.

## Twenty-one reds

At any block the exchange count is $9\cdot8=72$. The twelve
insertions each account for at least six, so all account for
exactly six. Thus there are no upper neighbors of degree nine.
At a nonblock with a block neighbor, (1) gives $s=9,q=7$.
Its exchange array is a full seven-by-nine rectangle on its
nonempty rows and columns.

Fix any seven reds $W$ contained in a block. Draw the graph on the
other fourteen reds joining $x,y$ when $W\cup\{x,y\}$ is a block.
All nonisolated vertices have degree nine. Two such vertices that
are nonadjacent have identical neighborhoods. Indeed, in the
exchange array for the corresponding nonblock, the rows deleting
$x,y$ are both nonempty and therefore identical.

On the nonisolated vertices nonadjacency, including equality, is
therefore an equivalence relation. All classes have the same size
$d$, the number of nonisolated vertices minus nine. So $d$ divides
nine and $1\le d\le5$, giving $d=1$ or $3$. Adjacent vertices
therefore have $9-d\ge6$ common neighbors.

Now fix a block and take each pair of its points as $x,y$, the
others as $W$. Each of the twelve outside points gives exactly
six exchanges into other blocks. It is therefore counted as a
common neighbor for $\binom62$ pairs. The average number of common
neighbors is $12\binom62/\binom92=5$, a contradiction.

## Twenty-three reds

At each block $10\cdot8=80$ exchanges arise from thirteen insertions.
Each accounts for six or eight, so exactly one insertion gives
an upper neighbor of degree nine.

Fix a lower set $W$ of positive degree. Each of its nine block
extensions lies in its unique upper set of degree nine. Each such
upper set containing $W$ can accommodate at most two of the nine
extensions. Since nine is odd, at least one of these upper sets
accommodates exactly one. Its other $i$-set extending $W$ must be
a nonblock with $t>0$.

At any such nonblock $s$ is zero or nine by (1). If zero, $q=t$
and a column of sum nine forces $q\ge9$. If nine, $q=7+t$
and again $q\ge9$, so $t\ge2$. In both cases $q\le9t/2$.
There are $N/9$ upper sets of degree nine, each containing two
nonblocks. Summing $t$ therefore gives $2N/9$. All the nonblocks
with $t>0$ together touch at most $(9/2)(2N/9)=N$ positive lower
sets, but there are $10N/9$ of these. This is impossible.

Thus all $d_K$ vanish modulo 63. The [base-64 recovery lemma](../higher/lift.md)
gives the claimed integer equality. Run the short arithmetic
check with Python 3.10 or later and no extra packages.
