# Residual caps four and six modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the mathematical argument, programs and text. This is a computer-assisted proof. It has not undergone peer review or Lean verification.

On the subsets of a ten-set $X$, let $0\le h(S)\le |S|$ be integral and put $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$. Assume that above degrees four and six respectively the membership coefficients of these two functions are divisible by 63.

**Theorem.** There is a four-set $A$ such that $h(S)\equiv |S\cap A|\pmod6$ for every $S\subseteq X$.

**Consequence for integer tables.** In the [common-support reduction](../uniform/matching.md), if removal of constant columns and complementary column pairs leaves caps four and six, the residual table satisfies these hypotheses. The [quartic lifting theorem](lift4.md) restores the integer split on the original cube. The number of removed pairs and the negative mass are unrestricted. In particular, this excludes every cross-group deviation in this case. For the standalone modular table the conclusion only specifies residues. The [exact degree problem](../quartic/) has stronger hypotheses.

## 1. A restriction to seven coordinates

Call the doubled singletons red and the other singletons blue. The [red-coordinate bound](red.md) shows that the red count is one or four. Choose one red and any six blues. We prove by a finite classification that these seven bits include five blue bits on which every pair and every triple has exponent zero. The [five-blue criterion](fiveblue.md) will then finish the proof, including ruling out the one-red case. No assumption about pairs or triples is made when selecting the seven bits.

All complements below are taken in the original ten-set. At $S$ put $m=|S|$ and take $x,y\in[0,5]$ to be the residues of $h(S)$ and $h(S^c)$ modulo six. If $o$ of the immediate predecessors have odd exponent, the [reflection formula](nine.md#1-one-face-determines-all-residues) for first cap four gives

$$
 y=(x+4-2d)\bmod6,\qquad
 d=\begin{cases}o&x\text{ even},\\ m-o&x\text{ odd}.\end{cases}
$$

We require $x\le m$ and $y\le10-m$. With the representatives for the powers on both faces, the four necessary tests are

| Table | Value at $S$ | Modulus | Degree cap |
| --- | --- | ---: | ---: |
| $F$ | $2^x$ | 63 | 4 |
| $G$ | $2^{m-x}$ | 63 | 6 |
| $Q$ | $(2^x-2^y)/3$ | 21 | 3 |
| $T$ | $2^{m-x}-2^{10-m-y}$ | 63 | 5 |

The last two caps follow from cancellation of even top degrees under complementation. The numerator for $Q$ is divisible by three since the exponents have the same parity. A coefficient at a mask is its table value minus the sum of coefficients on strict submasks. The code uses $3Q$ modulo 63 in direct coefficient tests.

### Selecting the first triple

Give the red bit weight 4. For each pair of blues let $x$ be its exponent, $y\le z$ the two red-blue pair exponents in sorted order, and $t$ the exponent on the whole triple. Only in this ranking rule use the code
$$
             4(9y+3z+x)+t .
$$
Select a triple of minimum code. Its two blues receive weights 1 and 2, respectively, in order of their red-blue exponents. There are $3\cdot6\cdot4=72$ cases. For each of the other four blues the eight entries obtained by adding it to every subset of the selected triple form a vertex label. Permute these four bits into nondecreasing order of their label indices. Equal labels are allowed.

The [C++17 program](mixed7.cpp) constructs these labels by trying all residues in the permitted range in mask order, rejecting failures of the four tests and smaller codes of red-containing triples. It then tries all unordered pairs of labels with repetition. With the pair placed at bits 8 and 16, only masks 24 to 31 remain. Each surviving assignment on these masks is a distinct edge label, carrying both vertex indices. An edge label has the same meaning after exchanging its endpoints, since these eight masks contain both.

## 2. Extending three edge labels

Take three outside blues $a,b,c$ with ordered vertex indices. Try all choices of edges $ab,ac,bc$. Write $D_U(I)$ for a table $D$ on the outside subset $U$ and anchor subset $I\subseteq\{1,2,4\}$, with all other bits off. Define the mixed difference
$$
 Z_D=D_{abc}-D_{ab}-D_{ac}-D_{bc}+D_a+D_b+D_c-D_\varnothing
$$
as a function on the anchor cube. This operation lowers each cap by three, since only monomials containing all three outside bits contribute. Thus $Z_Q$ is constant, $Z_F$ is affine and $Z_T$ is quadratic. The cap on $Z_G$ is automatic on three bits.

For an anchor table $P$ introduce the linear expressions
$$
 M_I(P)=P(I)-P(\varnothing),\qquad
 L_I(P)=M_I(P)-\sum_{j\in I} M_{\{j\}}(P),\qquad
 N(P)=\sum_I(-1)^{3-|I|}P(I).
$$
We have $M_I(Z_Q)=L_I(Z_F)=N(Z_T)=0$ in the respective rings. For each corresponding transform $H$ the equation becomes
$$
 H(D_{abc})=H(D_\varnothing)+
 \sum_{\{u,v\}\subseteq\{a,b,c\}}
 \left(H(D_{uv})-\frac{H(D_u)+H(D_v)}2\right).
$$
The three parenthesized terms can be computed before choosing the triangle. Each vertex contributes twice. The inverses of two are 11 modulo 21 and 32 modulo 63.

Here is the order used by the routine **combine**.

1. Try every exponent on $abc$ from zero through three. Reflection and the three outside pair values give $Q_{abc}(\varnothing)$.
2. For each singleton anchor $I$, the equation for $M_I$ predicts $Q_{abc}(I)$. The predecessor parities come from the three edge labels there and the selected exponent on $abc$. The lookup table **zeta** records all exponents from zero to four passing this prediction. Intersect the allowable choices on $abc$ and keep all ways to realize the three singleton extensions.
3. At each two-bit $I$ the value $F_{abc}(I)$ is now specified by the equation for $L_I$. If it is not among the six residues of powers of two, reject. Otherwise the exponent is unique. Check $M_I$ using reflection. The first such check can be done as soon as the first two singleton values are known.
4. For the full three-bit $I$ perform the same tests, require $y\le4$, and impose the equation for $N(Z_T)$. The earlier mate bounds are automatic since $m\le5$.

The result is a list of six-bit faces indexed by their three edge labels. Each record also contains eight exponents, packed in three bits each. These tests retain the restriction of every solution.

## 3. Joining four faces

For the four outside vertices $a,b,c,d$, a complete assignment requires records
$$
 (ab,ac,bc),\quad(ab,ad,bd),\quad(ac,ad,cd),\quad(bc,bd,cd).
$$
Here each symbol denotes a full edge index, so agreement includes both endpoints and the eight entries on that edge. Within each group of records sharing first edge $ab$, take all ordered pairs with repetition. Search the sorted records for every third record beginning with $ac,ad$. For each of its last edges $cd$, take every fourth record with the indicated three indices. This includes all ties in vertex labels, equal edges and repeated records.

With weights $8,16,32,64$ for $a,b,c,d$, these four records and their edges and vertices supply masks 0 through 119. The program checks these again by direct coefficient subtraction. The remaining masks 120 through 127 all contain the four outside bits. It tries every allowed residue at each, performing the original degree and reflection tests, and prints the surviving 128-entry rows.

## 4. Counts and conclusion

The counts below include all 72 anchor codes. They are search counts, not numbers of nonisomorphic solutions.

| Stage | Count |
| --- | ---: |
| Vertex labels | 32,887 |
| Edge labels | 15,700,004 |
| Choices of three compatible edge labels | 29,305,316,408 |
| Six-bit records | 3,307,862 |
| Ordered pairs sharing their first edge | 1,123,634,402 |
| Compatible groups of four records | 166,202,488 |
| Seven-bit rows | 133 |

Only two ranks give any seven-bit rows. In a row, try deleting one of its six blues, then count how many of the six choices leave exponent zero on the entire five-blue face.

| Anchor rank | Two choices | Three choices | Six choices | All rows |
| ---: | ---: | ---: | ---: | ---: |
| 12 | 48 | 0 | 7 | 55 |
| 49 | 0 | 17 | 61 | 78 |
| Total | 48 | 17 | 68 | 133 |

For example, the two choices in the first column refer to two different possible deletions from the same six blues. Every row has **at least two** eligible choices. Only one is needed.

A true ten-bit assignment restricts to at least one listed row after relabeling. For every row the [Python checker](mixed7.py) recomputes the four degree conditions by subset inversion, checks the anchor and exponent constraints, and verifies the existence of five standard blue bits. The pair and triple exponents on those bits are less than six, so having zero residue means they vanish exactly. This supplies the entire hypothesis of the [five-blue theorem](fiveblue.md) and proves the assertion.

The classification proves necessity for ten-bit solutions. A printed seven-bit row need not extend to ten bits. It gives no result on residual caps five and five or on the higher-dimensional general case.

## Reproduction

~~~sh
g++ -O3 -std=c++17 -pthread mixed7.cpp -o mixed7
./mixed7 8 > run.txt
python -B mixed7.py run.txt
~~~

The [reference output](mixed7.txt) is sorted by case with the completion line last. A two-stage run storing intermediate triangle records on disk and a rerun using the published in-memory program gave identical counts and rows, including multiplicities. Both runs used the same mathematical search, so their agreement checks reproducibility. The direct subset inversion in Python separately checks the surviving rows. The optional worker count affects print order. Each **done** line contains rank, vertex count, edge count, tested choices of three edge labels, six-bit records, ordered pairs of records sharing the first edge, compatible groups of four records, and seven-bit rows. Counts include multiplicity under the chosen ordering. The Python program verifies the rows and coverage of all rank codes. Reproducing exhaustiveness requires running the C++ program as well. The [red bound](red.md) and [five-blue criterion](fiveblue.md) have separate checkers.

All coefficient tests use integers. The largest intermediate sum in direct subtraction is bounded by $1024\cdot3^7$, by bounding a size-$m$ coefficient by $1024\cdot2^m$. The transforms use values of magnitude at most 1024 and at most eight terms for $N$. For $L_I(F)$ the bound $6\cdot32$ suffices. The offsets added before reduction by 21 or 63 are multiples of the respective modulus. In the singleton lookup the index is $21+M_I(Q_\varnothing)$ plus three representatives in $[0,20]$, hence lies in $[0,100]$ since $Q_\varnothing(\varnothing)=-5$ and $|Q|\le10$. Block indices fit in a signed 32-bit integer, with bounds checked on construction. Trial counts use unsigned 64-bit integers.
