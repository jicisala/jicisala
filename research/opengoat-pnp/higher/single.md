# Testing the quintic split on sets with at most one blue vertex

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ have $5+b$ elements. For integers $0\le h(U)\le |U|$, suppose
$$
 F(U)=2^{h(U)},\qquad G(U)=2^{|U|-h(U)},\qquad
 \deg F\le5,\quad \deg G\le b.
$$
Degree refers to the multilinear polynomial in membership indicators.
Color a vertex red if its singleton has exponent one and blue otherwise.
Write $A,B$ for the two color classes.

**Theorem.** Suppose $|A|=5$. If
$$
 h(S\cup C)=|S|\qquad
 (S\subseteq A,\ C\subseteq B,\ |C|\le1,\ |S|+|C|\le4),
$$
then this equality holds for every $S,C$. Thus for any $b$ we need
only 25 red sets and 25 sets per blue vertex beyond the empty set and
singletons. The proof uses a finite check on sets with at most five
blue vertices.

## The two starting possibilities

Use the [reflection lemma](../general/README.md). If $r(U)$ counts
the one-element deletions that change the parity of $h$, then
$$
 h(U^c)\equiv h(U)+5-2r(U)\pmod6.
$$
The number of **all** parity-changing neighbors at $U$ is $5$ modulo
three. Put $R(U)=F(U)+F(U^c)$, of degree at most four since the top
terms cancel. A row for a blue set $C$ records the 32 entries
$$
 (h(S\cup C), R(S\cup C)\bmod126),\qquad S\subseteq A.
$$

For $|C|\le1$ the assumed entries through total size four give
$r(S\cup C)=i=|S|$. Thus $h((S\cup C)^c)\equiv5-i\pmod6$, with
$5-i\ge1$. Since $2^{j+6}\equiv 2^j\pmod{126}$ for $j\ge1$, we get
$$
 R(S\cup C)\equiv 2^i+2^{5-i}\pmod{126}.
$$
The right side has degree at most four, by the same complement
cancellation on $A$. Interpolating on the red cube with at most one
additional fixed blue coordinate allowed to vary extends this
congruence to all entries of these rows.

Reducing modulo 63 shows that the two exponents modulo six are $i$
and $5-i$ in some order. Indeed sums of two powers of two with
exponents in $[0,5]$ lie in $[2,64]$, and binary expansion determines
the unordered pair from the sum. The exponent on $S\cup C$ is at most
six. A value of six would require $i=0$ or $5$ and the complementary
exponent congruent to five. Then $R$ would be even, contradicting
$R\equiv33\pmod{126}$. Hence the entry has exponent $i$ or $5-i$.

On $A$ we may therefore have $F(A)=32$ or $1$. For a blue vertex $v$,
let $d$ be the number of four-red subsets of $A$ which together with
$v$ have exponent one. Each contributes a change $2-16=-14$.
Since $F-2^{|S|}$ has degree at most five on this six-dimensional
cube and vanishes through rank four,
$$
 F(A\cup\{v\})=F(A)-14d\in\{1,32\}.
$$
This forces $d=0$. All rows with at most one blue vertex coincide
with the same base row. Its exponents are $i$ except for the possible
flip at $S=A$ from five to zero, and its second entries are
$2^i+2^{5-i}$ in either case.

## Finite extension test

[The C++17 checker](single.cpp) treats both choices of base row.
For addition and subtraction of rows use the first entry in the form
$F=2^h$ over the integers, and the second entry modulo 126. For $C$
of size $t$, denote by $W(C)$ its row in this arithmetic, write $W_0$
for the base and set $w_e=W(e)-W_0$ for blue pairs $e$.

We test rows for $t=2,3,4,5$ successively. At each stage the earlier
rows for all proper subsets $D$ of $C$ satisfy
$$
 W(D)=W_0+\sum_{e\subseteq D,\ |e|=2}w_e .
$$
Consequently the difference between $W(C)$ and the predicted row
is the $t$-fold difference in blue coordinates. At $t=2$ predict
only the base, and at $t\ge3$ use the displayed pair formula with
$D=C$. The two difference functions on red masks must have degrees
at most $5-t$ and $4-t$ respectively. A negative degree requires
the zero function.

The routine `Extension::visit` scans red masks in increasing numeric
order. At $U=S\cup C$, let $k=|U|$ and $p$ count the odd exponents
among its immediate predecessors. The $t$ blue deletions come from
known rows, and all red deletions have been visited. Try each
$x=0,\ldots,k$ for the exponent. Then $r(U)$ is $p$ for even $x$
and $k-p$ for odd $x$. Try every $y=0,\ldots,6$ with
$y\equiv x+5-2r(U)\pmod6$, giving the second entry
$2^x+2^y\bmod126$. This covers every complementary exponent,
including zero and positive multiples of six separately.
Only $p\bmod3$ matters. At each mask the coefficient of the
difference equals the trial entry minus the prediction and minus
the coefficients previously found on proper submasks. Reject a
nonzero coefficient above its degree bound. When the first
coefficient is forced to be zero the solver can first check whether
the resulting $F$ is a power of two in $[1,2^k]$.

The following cases describe all checks and the accompanying
deductions. A test of a blue pattern need only consider its multiset
of pair rows and its multiset of deletion rows, since these enter
only in the prediction and the counts $p$.

## Blue pairs and triangles

For $t=2$ we may sort the five exponents at singleton red masks by
permuting red coordinates. The checker restores every permutation.
There are 76 distinct pair rows for the unflipped base and 16 for
the flipped base. Both lists include the base and 15 rows of the
following form.

Choose a four-set $L\subset A$ and a perfect matching on $L$.
Change only entries with $|S\cap L|=2$. If $S\cap L$ is matched,
increase the exponent by one and the second entry by 12. Otherwise
decrease the exponent by one and the second entry by six.
For fixed $L$ the three matching rows have differences from the base
summing to zero. At an affected mask the changes in $F$ are
$(4,-2,-2)$ times $2^{|S\setminus L|}$ in some order.

The remaining 60 rows in the unflipped case have exponent one at
the empty red mask. These form one orbit under red permutations.
With one such pair fixed, the checker tries the other two pair rows
in a blue triangle, allowing repetition and requiring at least one
of the two to differ from the base. All 2925 tests have no extension.
Hence any pair of this extra kind is isolated among all nonbase pairs.
At one endpoint, viewed as a blue singleton, the five red neighbors
change parity, the deletion does not, and exactly one blue addition
would change parity. Six changes contradict the neighbor congruence.
This eliminates all extra rows.

There remain 816 unordered triples with repetition from the 16 rows.
If at most one pair differs from base, the unique extension equals
that row, or the base if there is none. Otherwise only five triples
extend. These use all three distinct matchings on one $L$, and
their unique extension is the base. This verifies the pair formula
through $t=3$.

## Blue components and higher rows

Draw an edge on $B$ for each matching row. Every two incident edges
complete a triangle with three distinct matchings on the same $L$.
Thus each nontrivial component is complete, uses a common $L$ and has
at most four vertices. At a vertex $v$ of such a component, take
$U=\{v\}\cup P$ for a red pair $P\subset L$. All five red neighbors
change parity by the base row, and deleting $v$ preserves it. Blue
additions change parity exactly along incident edges. Thus the degree
of $v$ in this graph is divisible by three. Every nontrivial
component is a four-clique, with each matching occurring twice
on opposite edges.

Two such components would allow four vertices spanning just two
disjoint edges. For edge rows $x,y$, the deletion rows would be
$x,x,y,y$. All 120 unordered choices with repetition fail the
$t=4$ extension test. Hence there is at most one four-clique.

For $t=4,5$ let $s$ be the number of selected vertices from this
clique, with $s=0$ if it is absent. The checker tests the following
possibilities using the previously determined deletion rows.

| $s$ | Nonbase pair rows | Nonbase deletion rows | Unique extension |
|---|---|---|---|
| 0 or 1 | none | none | base |
| 2 | one $x$ | $t-2$ copies of $x$ | $x$ |
| 3 | three distinct matchings on $L$ | one of each | base |
| 4 | two of each on $L$ | none | base |

Thus through $t=5$ every extension agrees with the pair formula.
For each fixed red mask, interpolation in the blue variables gives
the formula for every $C$, by the original degree bounds. In
particular the only possible difference from the base arises
when exactly two clique vertices are selected.

## The remaining degree constraint

Suppose a clique exists. Fix a red pair $P\subset L$. On the four
clique coordinates the function $G(P\cup C)-2^{|C|}$ is zero except
at pairs. Its value is $-2$ on the two edges whose matching contains
$P$, and $4$ on the other four edges. Its coefficient on the full
four-set is therefore $12$. Each additional blue coordinate
multiplies this function by $1+x_v$, so its full blue coefficient
is also $12$. With no red vertices selected the difference is zero
everywhere. The coefficient of the full blue monomial must be
independent of the red variables since $|B|=b$ and $\deg G\le b$.
This contradiction eliminates the clique.

All rows are the base. The flipped choice gives $h(X)=0$, impossible
by reflection at the empty set. This proves the theorem.

## Reproduction

Compile with a C++17 compiler and 32-bit or wider integers. The
checker uses explicit failure tests even when assertions are disabled.

~~~sh
g++ -std=c++17 -O2 single.cpp -o single
./single
~~~

~~~text
flipped 0 sorted 28 pair rows 76 exotic 60 representatives 1 exotic tests 2925 triples 816 rainbow 5 disjoint 120 nodes 23205662
flipped 1 sorted 16 pair rows 16 exotic 0 representatives 0 exotic tests 0 triples 816 rainbow 5 disjoint 120 nodes 17171421
~~~
