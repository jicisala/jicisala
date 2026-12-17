# Residual degree four against any second degree modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument, programs and checks. This is a computer-assisted research note. It has not undergone peer review or Lean verification.

**Theorem.** Let $b\ge0$, $|X|=4+b$, and $0\le h(S)\le |S|$ be integral on subsets of $X$. Put
$$
              F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)}.
$$
Assume that the multilinear membership coefficients above degree four for $F$ and above degree $b$ for $G$ vanish **modulo 63**. Then there is a four-set $A$ such that
$$
                    h(S)\equiv |A\cap S|\pmod6
                    \quad(S\subseteq X).
$$
No condition is imposed on the pairs, triples or higher inputs. The second degree and the number of coordinates essential modulo seven are unrestricted.

**Consequence over the integers.** Apply the [matching reduction](../uniform/matching.md) to the **full common support** of the top coefficients. After deleting constant columns and matching disjoint complementary column pairs, suppose that each remaining row has at most four ones, or at most four zeros. Then the original integer factorization is a fixed split. Indeed the case through three is proved there. With four, interchange factors as needed. The restriction with the matched pairs absent has the modular caps of the theorem by the reduction. Apply the theorem, then [restore every pair](lift4.md) and the constant columns. Thus this includes residual caps $(4,7),(4,8)$ and all larger second caps, without a bound on the total negative mass. If using the smaller family $\mathcal D$ of the matching argument, the lifting conclusion here is modular.

For a standalone modular table only residues are determined. For example one may change the exponent on a set of six blues from zero to six in a standard table. Higher residual degrees on both sides remain open.

## 1. Equations on an arbitrary base

Call a singleton red if its exponent is one, blue otherwise. We may add as many dummy blues as desired. One such bit leaves $F$ unchanged and multiplies $G$ by its standard linear factor $1+x_v$, increasing $b$ by one. We assume at least seven blues, so every base of at most six blues below has an exterior blue. By the [seven-red exclusion](red.md) there are one or four reds.

Write $x(S)$ for the representative of $h(S)$ in $[0,5]$. Complements always refer to the whole cube, also when discussing a face. By the [Walsh reflection and adjacency identities](nine.md#1-one-face-determines-all-residues), with the [same proof in arbitrary dimension](finite.md#2-coordinates-inessential-modulo-seven),
$$
 y(S)=x(X\setminus S)\equiv x(S)+4-2d(S)\pmod6,\qquad
 \#\{i:x(S)\not\equiv x(S\triangle\{i\})\pmod2\}\equiv4\pmod3 ,
$$
where $d(S)$ counts deletions changing parity. Define
$$
 R(S)=(2^{x(S)}-2^{y(S)})/3.
$$
The division is integral by equality of parities. Then $R^c=-R$ and $R$ has degree at most three modulo 21 since complementation cancels the quartic terms in $F-F^c$. We use $f_U,\rho_U$ for the membership coefficients of $2^x,R$, respectively.

Let $C$ be any set of coordinates containing every red. The base table on $C$ records $x(S)$ for $S\subseteq C$. A column for $v\notin C$ gives the entries at $S\cup\{v\}$ for all these $S$. The full complement rule computes $y$ from the entries without using exterior points. For each pair $e$ and triple $D$ in $C$, respectively, the required exterior sums are
$$
\begin{aligned}
 \sum_{v\notin C}\rho_{e\cup\{v\}}&\equiv-2\rho_e-\sum_{u\in C\setminus e}\rho_{e\cup\{u\}}\pmod{21},\\
 \sum_{v\notin C}f_{D\cup\{v\}}&\equiv3\rho_D-2f_D-\sum_{u\in C\setminus D}f_{D\cup\{u\}}\pmod{63}.
\end{aligned}                                                     \tag{1}
$$
These follow from $R^c=-R$ and $F-F^c\equiv3R$ since the coefficient at $U$ after complementation equals $(-1)^{|U|}$ times the sum over supersets of $U$. Additionally at each $S\subseteq C$ each exterior column contributes a mark of one if it changes the exponent parity and zero otherwise. The target sum modulo three is four minus the number of parity changes in directions inside $C$. These are the modular versions of the [base equations for exact integer caps](../quartic/proof.md#3-required-sums-over-an-arbitrary-number-of-columns).

## 2. Four base points and a graph of columns

The [C++17 search](arbitrary.cpp) has three cases.

* **even**. There is one red and some mixed pair has even exponent. At the red singleton the deletion already changes parity, so the number of such pairs is divisible by three. Choose the red and three blue endpoints of such pairs.
* **good**. There is one red and all mixed pairs have exponent one. Choose the red and three blues.
* **four**. Choose the four reds.

On the base and a one-column extension try $0\le x(S)\le\min(5,|S|)$ in mask order with the stated singleton and mixed-pair conditions. Compute $y$ by reflection. For each of $2^x,R$ subtract the coefficients on strict submasks from the raw entry. Test the two modular degree caps. Store the base word using $16x+y$ at each entry. Take its least image over all permutations preserving the singleton colors.

In the two one-red cases choose an eligible base minimizing the ordered pair (initial column count, canonical base word). In **good**, first assign the normal base, whose entries are just the red count, a priority number of 999999999 instead of its count. This exceeds even the total number of columns over all bases. Any nonstandard base is thus preferred. When a new blue can replace one of the base blues, discard its column if some such replacement produces a smaller key. In **even** this applies only when the new mixed pair is even. The replacement must have a key in the initial list since the displaced blue gives it a column.

Join two possible columns by an edge if some table on the base and both blue points passes the same two degree tests and reflection. Allow a loop for two distinct blues with equal columns. For clarity, the implementation uses the following exact procedure to accelerate this compatibility test.

* Project to each three-subset of the base. For a table $P$ on the six bits, write $D(P)=P_{vw}-P_v-P_w+P_\varnothing$ as a function on base bits, with subscripts specifying the outside bits present. This has degree at most one for $R$ and two for $F$ in the respective rings. At red or blue base mask $I$ of size $j\ge2$, the required value of $D(R)$ is $(1-j)D(R)(\varnothing)+\sum_{i\in I}D(R)(i)$. For $j\ge3$ the value of $D(F)$ is
$$
 \binom{j-1}{2}D(F)(\varnothing)-(j-2)\sum_{i\in I}D(F)(i)
                      +\sum_{\{i,l\}\subseteq I}D(F)(il).
$$
* In each projection store all possible choices of the entries on subsets of size at most two of the three base bits, with both outside blues present. At size two the list is filtered by the required residue of $R$. At size three the residue of $F$ is forced and determines $x$ uniquely if possible. For a given mask and lower entries, only the number of odd predecessors modulo three is needed to compute $y$. Thus the three-bit indices into these lists agree on overlapping projections. The program maps the packed indices back to the original coordinates, joins all consistent projections, and checks the full four-bit difference using the same formulas.
* Only pairs of projections which occur in a common job are needed. Permutations preserving the base act on the available columns. To test a pair, carry the member with the larger orbit minimum to its own minimum. Test every partner whose orbit minimum is no larger, then restore the images of each passing pair. This also covers equal minima.

For a putative column subtract its contribution from the 26 targets in Section 1. Only its still available neighbors can provide the remaining contributions. In each component sum all negative contributions of unlooped neighbors for a lower bound, and all positive ones for an upper bound. A loop permits unbounded repetitions in the corresponding direction. For the interval test alone a magnitude of 100000 for such a term makes the interval cover every residue. Delete the column if some interval contains no integer congruent to the residual target. Repeat to stability. The test relaxes multiplicities component by component, so cannot delete an actual column.

| Stage | good | even | four |
|---|---:|---:|---:|
| Bases |997|7,405|6,154|
| Initial columns |524,348|12,379,625|10,616,502|
| Columns after replacement test |128,451|6,159,010|10,616,502|
| Three-bit tables |52|76|40|
| Direct pair tests |9,644,600|2,469,845,598|10,357,792,421|
| Compatible pairs with loops after restoring images |133,529|6,783,655|18,185,286|
| Bases with a surviving column |1|0|12|
| Surviving columns |1|0|187|

The **even** case is impossible. The only **good** base left is normal. By the priority rule every choice of the three blues is therefore normal. This gives exact agreement through triples. The [quartic theorem through triples](triples.md) then forces four reds, a contradiction.

## 3. Adding blue points around the four reds

Now $A$ is the red four-set and $B=X\setminus A$. The [Python checker](arbitrary.py) takes just the surviving base and column words from the [C++ output](arbitrary.txt), discarding the edge data. It recomputes all possible pairs, including equal columns. Each block of 16 digits gives the exponents $x$ at every red mask in increasing order, for one fixed blue mask. A face on $k$ blues is a tuple of $2^k$ blocks. Sort the $k$ single-blue blocks lexicographically, allowing ties and imposing no further tie-breaking.

Given all the faces on $k-1$ blues, take one of them as the prefix and add one more blue. At each proper nonempty blue mask $J$ whose block is missing, use every block occurring after the same sequence of strict subblocks on that restriction. Include restrictions at **all** masks of the preceding faces. This is necessary because in a genuine solution the sorted order on a face restricts to an allowed sorted order with any point removed. For the full blue mask, compute the mixed difference in the blue bits and fill its red entries in mask order. Explicitly, at a red mask $I$ the coefficient on $I\cup J$ is the raw last entry plus the signed sum over the other blue blocks at $I$, minus the coefficients on $I'\cup J$ for $I'\subsetneq I$. Try all $x$ allowed by size, recompute $y$ and test $R,F$ whenever the total size exceeds the respective degree bound. The checker also recomputes all coefficients of each completed table directly by subset inversion.

Grow through $k=4$. For $k<4$ use all one-point extensions from the next list, moving any chosen blue point of a larger table to the last position and keeping the order of the others. Delete a larger table if one of its immediate restrictions is absent. At each smaller table the extension vectors from (1) and the marks must span the target modulo three. Modulo seven use only (1). These are necessary linear tests, since a true sum is a sum with nonnegative integer multiplicities and every exterior point appears among the possible extensions. Require at least one possible extension by padding. Iterate the deletions to stability.

Each group of four counts below gives the number of surviving tables at one, two, three and four blue points respectively. Counts retain multiplicities from possible orders of tied labels.

| Red block | Before the linear tests | After stabilization |
|---|---:|---:|
| 0110100310030334 | 1, 7, 19, 37 | 1, 1, 1, 1 |
| 0110100310032334 | 6, 8, 8, 8 | 6, 8, 8, 8 |
| 0110100310232334 | 15, 85, 105, 117 | 15, 56, 73, 82 |
| 0110100312232334 | 20, 95, 151, 189 | 20, 95, 151, 189 |
| 0110102310232334 | 50, 257, 337, 387 | 20, 95, 151, 189 |
| 0110102312030334 | 15, 132, 223, 326 | 15, 100, 174, 252 |
| 0110102312032334 | 20, 146, 256, 330 | 20, 146, 256, 330 |
| 0110102312232334 | 19, 93, 119, 137 | 15, 56, 73, 82 |
| 0110122212220222 | 15, 84, 131, 198 | 0, 0, 0, 0 |
| 0110122312230334 | 15, 144, 274, 431 | 15, 96, 163, 230 |
| 0110122312232334 | 10, 20, 20, 20 | 6, 8, 8, 8 |
| 0112122312232334 | 1, 4, 16, 49 | 1, 4, 16, 49 |

Put $r(S)=|S\cap A|$. The checker verifies the following for every surviving table, including the red-only block.

* For the standard red block 0112122312232334 there is agreement $h=r$ through input size three. Apply the [quartic theorem through triples](triples.md).
* Except for the standard block and 0110102312030334, we have $h\equiv r\pmod2$ through input size four. Thus $F$ and $2^r$ agree modulo three everywhere by their degree caps. This proves parity agreement on the whole cube. The [active-coordinate theorem](../frontier/active5.md) gives $h\equiv r\pmod6$ since the red part has only four coordinates.
* At 0110102312030334 parity agrees through size four except possibly on inputs with two reds and two blues. For each blue pair the six red pairs either all change parity or none do. Moreover $h=r$ for $r\le1$ through size four.

## 4. The last nonstandard block

In the last case join two blues when they cause the simultaneous six changes. Write $e(Y)$ for the number of edges on $Y\subseteq B$. With any two fixed reds $I$ we have
$$
                      F(I\cup Y)\equiv 1+e(Y)\pmod3.
$$
Indeed the only possible nonzero coefficients of $F-2^r$ modulo three are on the indicated quartets. On a changed quartet the difference is $-1-1\equiv1$. Thus no induced edge count is two modulo three, since $F$ is a unit. Two incident edges force the third edge of their triangle. Each connected component is therefore complete, and two nontrivial components would give exactly two edges on four vertices.

Every vertex degree is divisible by three. At the input consisting of $I$ and that one vertex, the four red flips all change parity, since the values at red counts one and three are standard in parity there. Deleting the blue does not change parity and the blue additions changing it correspond to neighbors in the graph. Apply the adjacency congruence. If there is no edge, the preceding parity argument finishes the proof. Otherwise there is a clique on at least four blues.

Choose any four points of that clique. To test for additional relevant coordinates we need only up to two more blues. The checker extends the surviving four-blue tables to five and six by the same procedure, without any further linear deletions. It tests the following facts by inspecting the resulting tables.

| Number of blues | All tables | With at least four vertices incident to edges |
|---|---:|---:|
|4|252|1|
|5|358|3|
|6|492|6|

In each table in the last column the graph is a four-clique plus isolated vertices. Flipping any of its isolated blue bits leaves every $x$ unchanged. Hence the full graph has exactly four nonisolated vertices. Each additional blue is inessential for $F$ modulo 63 even on the full cube. To see this, through input size four every input with at most one red is already standard. An input of size at most four with two or more reds uses at most two blues, so the clique together with these blues is covered by the table. Thus deleting an outside blue preserves $F$ on all inputs of size at most four containing it. The degree-four bound extends this to every input, by inversion of the coefficients involving that bit.

Restrict now to the four reds and four clique blues. On the full cube $G$ factors modulo 63 as this restricted $G$ times the product of $1+x_v$ over all other blues, by the product rule and invertibility of $F$. Taking the coefficient of all those other bits forces the restricted $G$ to have degree at most four modulo 63. Yet on the unique four-clique table its coefficient at mask 31 (four reds and the first blue) is **12**, by direct inversion of the values $2^{|S|-x(S)}$ on that five-set. This contradiction excludes the last case and completes the proof.

## Reproduction

Use a C++17 compiler, Python 3.10 or newer, and the files in this directory. Run the three commands for the search with any positive worker count suited to the machine. The last argument is optional and defaults to one. The published run used MSVC with optimization and the counts below as worker settings. With GCC the equivalent commands are

~~~sh
g++ -std=c++17 -O3 -pthread arbitrary.cpp -o arbitrary
./arbitrary good 9 > run.txt
./arbitrary even 10 >> run.txt
./arbitrary four 11 >> run.txt
python -B arbitrary.py run.txt
~~~

With no file argument the Python checker uses the [reference output](arbitrary.txt). It checks the listed columns and the subsequent classification. Reproduce the C++ search for exhaustiveness of the lists. Each line beginning with **v** records the base, the column and a loop flag. Lines beginning with **e** record edges between distinct surviving columns for inspection only. Counts of live columns and the column lists were also checked against a preliminary run. The dependencies [red](red.md), [active coordinates](../frontier/active5.md) and [lifting](lift4.md) have separate reproduction instructions. The last is needed only for the integer consequence.

The search uses small integer residues. The magnitudes of the raw values of $2^x,R$ are at most 32 and 10. On up to six bits signed subset sums are bounded by $64\cdot32$ and $64\cdot10$. The contribution bounds use signed 64-bit integers. Packed list indices for sizes zero, one and two inside a projection need at most three bits apiece. The search checks the sizes of projection tables and the offsets used to address their lists. The finishing program uses arbitrary-precision integers.
