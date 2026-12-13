# A modular certificate for caps four and five

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ have nine elements. On all subsets $S$ let $h(S)$ be an integer
in $[0,|S|]$ and put $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$.

**Theorem.** Assume the multilinear membership polynomials of $F,G$
have degrees at most four and five, respectively, **modulo 63**. Then
there is a four-set $A$ such that

$$
 h(S)\equiv |A\cap S|\pmod6\qquad(S\subseteq X).
$$

The degree assumption here only requires divisibility by 63 of the
coefficients above the caps. It allows the theorem to be used after
[removing any number of paired coordinates](../uniform/matching.md).
The original integer result in nine dimensions had already been
reported by 0xshuzo and the Team D coordinator in the
[public OpenGoat discussion](https://opengoat.com/c/pnp/t/a2b5f67bb875.json),
event beginning `806eeb6f9903`. We use a separate residue calculation.
The proof below consists of a reduction, a complete finite search
and a check of its surviving assignment.

## 1. One face determines all residues

Let $S^c=X\setminus S$, $m=|S|$, $t=(-1)^h$ and let $r(S)$ count
deletions changing $t$. We use

$$
 h(S^c)\equiv h(S)+4-2r(S)\pmod6.                         \tag{1}
$$

For clarity, use the normalized Walsh transform with characters
$\chi_I(S)=(-1)^{|I\cap S|}$. Powers of two are units modulo nine.
The Walsh levels of $F$ are at most four modulo nine and those of
$H=\chi_X G$ at least four. Both reduce to $t$ modulo three.
Thus $t$ modulo three is pure level four. In particular $t(S^c)=t(S)$
exactly, since the two signs are distinguished modulo three. Summing
over neighbors acts on that level by $9-8$, so the number $d(S)$ of
sign-changing flips is four modulo three.

Let $P$ project to levels one and three. We have $Pt=0$ and
$F(S)-F(S^c)\equiv2P(F+H)(S)\pmod9$. Use $F\equiv t(1-3h)$ and
$F+H\equiv t(2-3m)$ modulo nine, then divide by $-3$. Modulo three
this gives

$$
 t(S)(h(S)-h(S^c))
 \equiv2P(mt)(S)
 \equiv-\sum_i\chi_{\{i\}}(S)
 \frac{t(S)-t(S\triangle\{i\})}{2}
 =t(S)(2r(S)-d(S)).
$$

Indeed $2m=9-\sum_i\chi_{\{i\}}$, and the half-difference selects
exactly the terms lowered from level four by multiplying by the
singleton character. This proves (1) modulo three. The sign equality
gives its parity.

Set $R=F-F^c$, $T=G+G^c$, with superscript $c$ denoting composition
with the complement map. Complementation acts on level $j$ by
$(-1)^j$. Thus $R$ has degree at most three and $T$ at most four
modulo 63. We only have to search the face omitting one coordinate.

For each mask on this face, let $o$ be the number of odd exponents
on its immediate predecessors. Take $x$ in $0,\ldots,\min(m,5)$.
Set $r=o$ for even $x$ and $r=m-o$ otherwise. Let $y$ be the least
nonnegative residue of $x+4-2r$ modulo six. Require $y\le9-m$.
These choices cover the true exponents reduced modulo six. They give
the following representatives modulo 63 by the exact period of two.

$$
 F=2^x,\quad G=2^{m-x},\quad R=2^x-2^y,\quad
 T=2^{m-x}+2^{9-m-y}.
$$

For each of these four tables the coefficient at a mask equals its
value minus the sum of the coefficients at strict submasks. Test
the caps $4,5,3,4$, respectively, modulo 63. At $m\ge5$ the value of
$F$ is forced, which fixes $x$ if it is possible at all. Only
necessity of the tests is needed.

## 2. Symmetries and the 120 cases

The count of doubled singletons is $d(\varnothing)$ and hence one,
four or seven. Call the more numerous singleton exponent the majority
type. Order the coordinates with all majority members first.
The omitted ninth bit is always a minority member.

| Doubled | Majority count | Majority exponent | Omitted exponent |
| ---: | ---: | ---: | ---: |
| 1 | 8 | 0 | 1 |
| 4 | 5 | 0 | 1 |
| 7 | 7 | 1 | 0 |

For each triple of majority bits sort its three pair exponents as
$x\le y\le z$, and write $u$ for its triple exponent. Its rank is
$4(9x+3y+z)+u$, with the all-standard local pattern moved to rank
108. That pattern is $(0,0,0,0)$ for majority exponent zero and
$(2,2,2,3)$ for majority exponent one. This last-order convention
only affects speed.

Choose a majority triple of minimum rank as the first three bits,
called the anchor. Every permutation of the three edges is induced
by a permutation of those bits. Thus one can prescribe the pair
exponents in sorted order at masks 3, 5 and 6. Reject a smaller
majority triple rank anywhere else. There are ten choices of the
three sorted entries from $\{0,1,2\}$ and four choices of $u$,
giving 40 cases for each of the three singleton counts.

## 3. Enumerating compatible restrictions

The [C++17 checker](nine.cpp) stores each table entry and its four
coefficients in a cell, together with the raw value of $R$.
Use one block of eight cells per fixed mask on the non-anchor bits,
varying the three anchor bits. A block's data depend only on its
own assignments and those on its submasks.

* A vertex type is an extension by one outside bit, with the required
  singleton exponent. Enumerate all such blocks.
* For each unordered pair of types, including identical types, store
  all extensions to two outside bits. Each extension decorates an
  edge between the types. Swapping the bits leaves the block using
  both unchanged.
* Add one outside bit at a time. Sort the vertex types within each
  singleton class, allowing repeats. Such sorting is just a relabeling
  that keeps the anchor fixed. The new vertex must have an edge to
  every previous outside vertex. Try every possible decoration.
* For each new largest bit $k$, process the second-largest outside bit
  $j$ in increasing order. After loading their edge block, fill the
  remaining masks with these two largest bits in increasing mask order.
  Each strict submask has already been assigned. The tests of Section 1
  apply at every step. On eight bits also check that the full face
  has the correct omitted singleton exponent as its mate.

The optional early test in the function `prefilter` can be described
without the block representation. When the next new triple of
outside bits is $a,b,d$, write
$\Delta_i R(U)=R(U\cup\{i\})-R(U)$ for an anchor bit $i$.
Vanishing of the fourth coefficient requires

$$
 R(\{a,b,d,i\}) =
 R(\{a,b,d\})+\Delta_i R(\varnothing)
 -\sum_{|U|=1}\Delta_i R(U)+\sum_{|U|=2}\Delta_i R(U)\pmod{63},
$$

where the sums use subsets of $\{a,b,d\}$. For each triple choice
check that this is possible for all three anchor bits using (1).
Only choices that fail at least one necessary test are dropped.
The ordinary coefficient checks still run on all surviving masks.

These symmetries and block joins preserve at least one labeling of
every true assignment. Each full leaf is checked on all 256 masks
and their complements. The checker requires four doubled singletons
and the standard exponent on every mask and mate for that four-set.
The largest raw table magnitude is at most 514. A coefficient has
magnitude at most $2^8\cdot514$ and the sums in the inversion are
bounded by $3^8\cdot514$. These fit signed 32-bit integers. The program
guards the vertex and edge array indices. Visit counts are 64-bit.

## 4. Output and reproduction

The counts below are partial branches after the indicated number
of bits on the face, aggregated across the 40 anchor cases for that
row. They count the search with its specified ordering.

| Majority count | Five bits | Six bits | Seven bits | Eight bits |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 924,217 | 590 | 1 | 1 |
| 7 | 540,160 | 0 | 0 | 0 |
| 8 | 924,217 | 0 | 0 | 0 |

The sole leaf is standard on the whole cube. Conversely a fixed split
does satisfy all the hypotheses. This proves the modular theorem.

Use a C++17 compiler. The optional integer argument gives the worker
count. Output line order depends on the workers. The
[reference output](nine.txt) is sorted numerically by the first two
columns. Verify completion of all 120 cases and an exit code of zero.

~~~sh
g++ -std=c++17 -O3 -pthread nine.cpp -o nine
./nine 8
~~~

The first four fields give the majority size, anchor rank, number
of majority vertex types, and total vertex types in the search.
The next field is the number of decorated edges. The four fields
starting with v give the counts tabulated above. The two trial
fields count calls to the early filter with second-largest bit index
four or five, respectively, using zero-based indexing. In particular
they include calls occurring while extending a larger face.

For caps four and four, adjoin a new bit multiplying $G$ by its
$1+x_i$ and leave $F$ unchanged. The theorem applies and the new
bit cannot belong to the four-set of doubled singletons. Restricting
it back to zero proves the eight-bit modular assertion.
