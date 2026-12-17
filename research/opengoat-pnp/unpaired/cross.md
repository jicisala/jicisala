# Mixed triple parity with at most one incorrect mixed pair

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this computer-assisted proof and its programs. This note has not undergone peer review or Lean verification.

Let $|X|=10$, $0\le h(S)\le |S|$ integral. Assume the multilinear coefficients of $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ above degree five vanish modulo 63. Points with singleton exponent one are red, all others blue. Let $s(S)$ count the selected reds.

**Theorem.** Suppose that there are five reds. If at most five mixed triples violate $h\equiv s\pmod2$ and at most one red-blue pair has $h\ne1$, then
$$
                       h(S)\equiv s(S)\pmod6
$$
on the whole cube. This requires no checks on pairs or triples of a single color, nor on sets of size four and above. If every triple is known to have correct parity, the [sum over triples](star55.md#counting-pure-triples) already gives the required five reds.

[Section 6](#6-the-first-possible-mixed-errors) shows that the five-error assumption already forces every mixed triple to have correct parity. Sections 1 to 5 use this implication. [Section 7](#7-the-other-singleton-counts) treats the other singleton counts when at most nine monochromatic triples have incorrect parity. Thus a counterexample with five reds and correct mixed triple parity needs at least two incorrect mixed pairs. If all triple parities are correct, it also needs the [previously established 24 quartet parity errors](quartet23.md). These are necessary conditions. For an application to the full common support of an integer table, use the [matching reduction](../uniform/matching.md) and [lifting theorem at cap five](../deviations/pair5.md).

## 1. Two graphs

Let $A,B$ be red and blue respectively. At a pure pair the two singleton neighbors and five mixed extensions have standard signs. The zero neighbor sum modulo three therefore forces the three pure extensions to be all correct in parity or all incorrect. Connecting pure triples by one-point exchanges, each color has one status. By the sum over triples modulo three the two statuses agree, since changing the ten triples of just one color changes this sum by a nonzero residue. Write $d=0$ when all are correct and $d=1$ when both colors are reversed. Within each color join pairs with exponent one. At any point its degree in its own color is congruent modulo three to its number of incorrect mixed pairs, by [the singleton equation](exact3.md#pair-graphs-and-discrepancies).

* With no incorrect mixed pair, the degrees are zero or three. A nonempty graph has at least four nonisolated points and their number is even. Thus it is a four-clique with one isolated point. If both graphs are empty, every pair has correct parity. For $d=0$ apply the [pair and triple parity theorem](parity23.md). For $d=1$ use the [proof omitting the pure triples](mixedparity.md), which explicitly treats reversed pure triples. Both proofs use the five-red count assumed here. Otherwise exchange factors and colors if necessary to have the clique on blue points $0,1,2,3$, leaving point 4 isolated.
* If a mixed pair is incorrect, on each color one vertex has degree one or four and the others have degree zero or three. If degree one occurs, the number of degree-three vertices is odd. One such vertex gives too few nonisolated points. Three such vertices on four nonisolated points would all meet the vertex of degree one. Thus the exceptional vertex has degree four. Its neighbors all have degree three. On the blue side take vertex 4 as that vertex. The graph is the complete graph with edges $01,23$ removed after relabeling.

Let $c=0,1$ denote the number of incorrect mixed pairs. The four cases in the program are indexed by $2d+c$. Four reds have all their mixed pairs correct. Call any such red regular. For $c=0$ the fifth red is also regular. For $c=1$ its pair with vertex 4 has exponent zero or two. The [driver](cross.py) checks both graph classifications independently.

## 2. Extending the five blue points

All equations until Section 4 use residues modulo 63. Put $P=F+F^c$, $Q=G+G^c$, with complementation in all ten points. Both are symmetric quartics since complementing cancels the degree-five terms. For a set of size $l$, knowing $x=h(S)\bmod6$ and the number $o$ of odd immediate predecessors, the [reflection formula](../frontier/balanced.md#reflection) gives
$$
 y=h(S^c)\equiv x+5-2r\pmod6,\qquad
 r=\begin{cases}o&x\text{ even},\\l-o&x\text{ odd}.\end{cases}
$$
Use residues $0,\ldots,5$. Therefore the four raw values are
$$
 (F,G,P,Q)=\big(2^x,2^{l-x},2^x+2^y,2^{l-x}+2^{10-l-y}\big)
$$
where powers can use exponents reduced modulo six. The last two entries are divisible by three.

For a function $Z$ and set $C$ denote the sum of its values on $i$-subsets of $C$ by $Z_i$. Use the following tests on all five-sets and the six-set inside $B$ plus a single red $v$.
$$
\begin{aligned}
 Z_5 &= Z_4-Z_3+Z_2-Z_1+Z_0 && (Z=P,Q,\ |C|=5),\\
 Z_6 &= Z_4-2Z_3+3Z_2-4Z_1+5Z_0 && (Z=P,Q,\ |C|=6),\\
 Z_6 &= Z_5-Z_4+Z_3-Z_2+Z_1-Z_0 && (Z=F,G,\ |C|=6).
\end{aligned} \tag{1}
$$
These follow by subset inversion. For the middle identity sum the first identity over the six five-sets and use vanishing of the sixth coefficient.

The [C++ checker](cross.cpp) constructs the blue inputs first. Off the graph, try zero or two on every pair. Try $d$ or $d+2$ on each pure triple, arbitrary exponents $u_i$ from zero to four on the quartet omitting $i$, then $b$ from zero to five at $B$. Check (1) at $B$. Each pure quartet has $o=4d$. A pure triple has $o=3$ or one other value, one when $c=0$ and two when $c=1$.

To remove relabelings, minimize the vector $u$ lexicographically under graph automorphisms, then minimize the mask of exponent-two pairs under its stabilizer, then the mask of triples of exponent $d+2$ under the remaining stabilizer. Masks use edge order $01,02,12,03,13,23,04,14,24,34$ from the low bit. A triple is indexed by its omitted edge. No symmetry condition is put on the extensions.

Group the retained blue assignments by the number of exponent-two pairs, the two counts of triples of exponent $d+2$ by $o$, the multiset of $u$ and $b$ (recorded separately). These data determine all sums over pure blue sets used on the six-set.

For each red type use its prescribed mixed pairs. Mixed triples have exponent one or three. They have $o=3$ or $2$. For a regular red, the triples with $o=3$ correspond to the blue graph. For the exceptional red when $c=1$ these are exactly its edges inside $0,1,2,3$, since the mixed pair at 4 is even. Every one-red quartet has $o=3+d$ by triple parity.

For each group and type enumerate the following data.

* The two counts of exponent-three mixed triples by $o$.
* The multiset of ten mixed quartet exponents $w_{ij}$ on $v$ together with $B\setminus\{i,j\}$.
* The multiset of the five exponents $a_i$ at $v$ together with $B\setminus\{i\}$.
* The exponent $y$ on the complementary four reds, from zero through four. Its four predecessors have parity $1-d$, so reflection with $o=4(1-d)$ gives the residue $x$ on the six-set. Require reflection back to $y$ using the parities of $b,a_i$.

Test the four six-set equations in (1). For speed the program indexes the last two choices by $F_6-F_5,G_6-G_5,P_6,Q_6$ and retrieves all matches to the lower sizes.

## 3. Restoring the labels

Fix a retained blue assignment and one of the preceding records. At vertex $i$ test the five-set omitting $i$. Its quartet values are $u_i$ and the four labels $w_{ij}$ incident at $i$. Try each multiset of four incident labels and each $a_i$ from zero to five. Among the six mixed triples present the numbers with $o=3,2$ are known from the graph and type. Try all possible counts with exponent three in these two categories.

For $Z=P,Q$, rearrange the first line of (1) as
$$
 Z_5-Z_4^{\rm mixed}+Z_3^{\rm mixed}
   = Z_4^{\rm blue}-Z_3^{\rm blue}+Z_2-Z_1+Z_0.
$$
The left side is determined by the trial, the category sizes and the parity of $u_i$. The right side is known. The lookup uses the two residues divided by three, modulo 21.

Consume each exponent of $a$ once per occurrence and each quartet label twice per occurrence, never using a label more often at one vertex than its total edge count. In either triple category, subtracting the local exponent-three count from the total gives its degree at $i$ as a graph on the blues. These degrees must fit the category graph and sum to twice the total. The last vertex has all these data forced. Index the $2^{10}$ sets of exponent-three mixed triples by their two degree lists and retrieve all matches. Assign labels to the ten edges recursively, consuming one occurrence at each endpoint. This restores all legal labeled records. For $c=1$ a base with no regular extension need not be tested at the exceptional red.

## 4. Five extensions at the same time

For $Z=P,Q$ take $c_T$ to be the blue membership coefficient at a triple $T$ with no reds selected. For each extension let $d_T(v)$ be the blue coefficient on the row with just $v$ red. The coefficient of $T\cup\{v\}$ in $Z$ equals $d_T(v)-c_T$. Complement symmetry yields
$$
 2c_T+\sum_{i\in B\setminus T}c_{T\cup\{i\}}
      +\sum_{v\in A}(d_T(v)-c_T)=0.
$$
Indeed complementing in the cubic coefficient gives minus itself minus the sum of incident quartic coefficients. Thus the twenty entries of an extension, the ten $d_T(v)$ for each of $P,Q$, must contribute to the known target
$$
        \sum_{v\in A}d_T(v)=3c_T-\sum_{i\in B\setminus T}c_{T\cup\{i\}}. \tag{2}
$$
For this last rejection reducing modulo seven suffices. Each coefficient is computed by subset inversion. Retain distinct vectors and form all sums of two regular vectors **allowing repetition**. For each possible fifth vector subtract it and one such sum from the target. Look for the result among the same pair sums. The case $c=1$ uses the union of the two exceptional lists for the fifth vector. No consistency among different extensions beyond (2) is assumed.

Each ten-entry vector of residues is packed in four-bit digits. To add two, digit sums are at most twelve. Adding one to each digit and testing its eight bit detects sums at least seven, with no carry between digits. Subtract seven on exactly those digits. Negation uses digitwise subtraction from seven and reduction. The pair lookup compares both packed words exactly.

## 5. Counts and reproduction

| Quantity | Case 0 | Case 1 | Case 2 | Case 3 |
|---|---:|---:|---:|---:|
| Blue groups | 2,746 | 1,512 | 2,718 | 1,706 |
| Six-set multiset records across groups and red types | 637,824 | 967,938 | 632,185 | 1,098,829 |
| Blue assignments up to relabeling | 275,190 | 181,438 | 263,568 | 226,214 |
| Individual labeled extensions generated before deduplication | 2,435,426 | 3,001,950 | 1,488,773 | 4,516,313 |
| Blue assignments with the required types of extensions available | 164,460 | 76,148 | 128,660 | 118,522 |
| Assignments allowing five simultaneous contributions in (2) | 0 | 0 | 0 | 0 |

All four graph and parity combinations are excluded. This proves the theorem.

Use C++17 and Python 3.10 or newer in this directory. For example,

~~~sh
c++ -std=c++17 -O3 cross.cpp -o cross
python -B cross.py --workers 4
~~~

The [driver](cross.py) checks the two graph statements and compares all four searches to [the reference counts](cross.txt). Each executable invocation takes the case, worker index and worker count. Each worker enumerates all blue groups in the same order and extends the groups whose zero-based indices have the specified remainder. The published totals use 48 parts. Cases 0 and 1 were also tested with 12 parts before including the reversed pure triples. The integer keys for six-set residues are below $63^4$, and the two degree lists use five base-25 digits. Counts use unsigned 64-bit arithmetic.

The output columns, numbered from zero, are the number of groups, multiset records, blue assignments, then the number of records considered over individual assignments. Columns 4 through 8 count successive local choices from vertex 4 to 0 after pruning. Column 9 requires graph realizability, column 10 counts labeled extensions, column 11 counts bases reaching (2), column 12 gives the maximum distinct regular vector count among those bases, and column 13 counts bases passing (2). Columns 14 and 15 divide column 10 into regular plus exponent-two exceptional extensions, and exponent-zero exceptional extensions. The driver keeps one copy of columns 0 and 2, maximizes column 12 and sums the rest. A positive count in column 13 would leave the proof incomplete.

## 6. The first possible mixed errors

Here too take five points of each color. Call a triple marked if it has incorrect exponent parity, and let $H,V$ count the marks with one and two reds, respectively. We claim that if $H+V\le5$, then $H=V=0$.

For a fixed pair, the number of marked triples extending it by a red equals the number extending it by a blue modulo three. This follows by subtracting the neighbor sums of the standard and actual signs in the field of three elements. Each marked extension contributes its standard sign in that field. The singleton neighbors are fixed, so no pair information is needed.

Sum this relation over all pure blue pairs. Every marked pure blue triple occurs three times, giving $3\mid H$. Similarly $3\mid V$. If only $H$ is positive, form at each red the graph of marked blue pairs in its extensions. By the mixed pair equations each degree is divisible by three, so every nonempty such graph is a four-clique. Thus $H\ge6$. The other orientation is identical. This proves the claim.

If $H+V=6$, the necessary parity patterns on triples reduce to two types up to permutations and exchange. The following counts have fixed labeled colors.

* **Six in one direction.** Take one red and a four-clique of blues. Mark its six incident triples with that red and the six pure blue triples containing the fifth blue. There are $2\cdot5\cdot5=50$ choices.
* **Three in each direction.** Choose three reds and three blues, matched bijectively. Mark the eight triples selecting one member of each matched pair. There are $10\cdot10\cdot6=600$ choices.

To check this classification, use also the sum of sign differences on triples. It vanishes modulo three, so with $3\mid H,V$ the numbers of pure marks on the two colors agree modulo three. The [checker](sixmixed.py) records all $2^{10}$ choices of pure marks by their counts through each pair modulo three. For a four-clique the corresponding pure graph data have the unique solution stated above. On the opposite side the possible counts are zero or ten, and the sum condition forces zero.

For $H=V=3$ take all $\binom{50}3$ sets in each direction. Index each by the five-by-five array of numbers through mixed pairs modulo three. Join on equal arrays after putting the red index first, using every compatible set of pure marks and imposing the sum condition. The program compares the resulting set exactly with the 600 patterns constructed above. Run **python -B sixmixed.py**. This classifies the necessary patterns from these equations alone. Realizability under both full modular caps remains open.


## 7. The other singleton counts

For arbitrary singleton counts we obtain the following corollary. Suppose at most one mixed pair is incorrect, at most five mixed triples have incorrect parity, and at most nine monochromatic triples have incorrect parity. Then there are five reds and the split holds modulo six. More precisely, if the mixed bounds hold but the singleton counts differ from five, there are only six possible patterns up to relabeling and factor exchange for the monochromatic triple errors under the following two equations.

The first argument in Section 6 still gives $H=V=0$. The counts remain multiples of three, and a nonempty simple graph with all degrees divisible by three needs at least four nonisolated vertices and at least six edges, regardless of the number of vertices. The singleton count is $2,5$ or $8$ by the neighbor law at the empty set. If it is not five, orient by exchange to obtain two reds and eight blues.

In this orientation the one possible mixed pair error is already impossible. The two red vertices have equal degree inside their color. Each such degree must equal its number of incorrect mixed pairs modulo three. A lone error would give the counts one and zero. Thus all mixed pairs are correct, the red pair has even exponent and all blue vertices have internal odd-pair degree divisible by three.

Let $W$ be the set of odd blue triples. The equations we use are

* every blue pair is in zero, three or six members of $W$, by the pair equation,
* $8-2|W|\equiv0\pmod3$, by the rank-three sign sum. Indeed the standard singleton split with two reds gives cubic coefficient 8 in $(1-z)^2(1+z)^8$, and each mark decreases that sum by two.

The [eight-point checker](twored.py) enumerates these two conditions. Order a vertex of minimum triple degree first. The triples through it give a graph on the other seven points with degrees zero, three or six. It cannot have all degrees three by the degree sum. After taking the graph complement if necessary it has an isolate and no degree-six vertex. Its nonisolated part is cubic on zero, four or six points. For six, the complement within those six points is a union of cycles, either two triangles or a six-cycle. Thus four first graphs and their complements suffice. This use of complementation only enumerates possibilities for the first graph.

At each later vertex $i$, choose the graph of new triples through it on the suffix of larger vertices. Its degree at $j$ must cancel the number already chosen through $i,j$ modulo three. This finishes each pair condition when processing its smaller vertex. Retain the sum condition and the minimum-degree rule. Sort by final degree, trying every permutation within ties to obtain the least labeled edge list. Run **python -B twored.py** to print all six representatives. There is one with ten marks, four with 28 and one with 46. In particular the smallest is the full set of triples on five blue vertices. This proves the corollary. The six patterns are necessary candidates under these two equations, with no claim of realizability.
