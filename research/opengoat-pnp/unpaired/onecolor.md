# One color suffices for the triple checks at residual caps five and five

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof, programs and text. The argument is computer-assisted. It has not undergone peer review or Lean verification.

Let $X$ have ten points, and let $h(S)$ be integral with $0\le h(S)\le |S|$. Suppose the multilinear degrees of $F=2^h$ and $G=2^{|S|-h}$ in the membership bits are at most five **modulo 63**. Write $A$ for the red points, those with singleton exponent one, and $B$ for the blue points. Put $s(S)=|S\cap A|$.

**Theorem.** Suppose $|A|=|B|=5$. Make these 35 checks after reading the singletons.

* On the ten pairs and ten triples inside $B$, require $h=0$.
* For each blue point choose any three red points. On these fifteen mixed pairs require $h=1$.

Then $h\equiv s\pmod6$ everywhere. In particular all red pairs, all red triples and all mixed triples are determined without testing them. The colors may be exchanged together with the factors. For a residual table in the [matching reduction](../uniform/matching.md), the [cap-five lifting theorem](../deviations/pair5.md) restores the original integer split.

The positions are part of the criterion. The [73-input criterion](test73.md) needs only parity and permits other singleton counts. The present theorem does not settle all modular tables.

## 1. Two general identities and a shorter special case

We use the [reflection argument](../frontier/balanced.md#reflection). The sign $t=(-1)^h$ has pure Walsh level five modulo three, so its neighbor sum is zero modulo three and complementation negates it. The number of sign-changing flips is five modulo three. If $o$ immediate predecessors have odd exponents and $m=|S|$, the residue $x=h(S)\bmod6$ determines the complementary residue
$$
 y=(x+5-2r)\bmod6,\qquad
 r=\begin{cases}o&x\text{ even},\\ m-o&x\text{ odd}.\end{cases}
$$
Use representatives from zero through five. Both $x\le m$ and $y\le10-m$ are necessary.

At a blue singleton the only possible sign changes are mixed pairs with exponent one. At least three of the five do change sign, so all five do. Thus **all mixed pairs have exponent one**.

Write $P=F+F^c$, $Q=G+G^c$, where the superscript means complementing inputs. Both are symmetric and of degree at most four modulo 63 since the fifth coefficients cancel. Write $\delta$ for discrepancy from the standard tables $F_0=2^s$, $G_0=2^{|S|-s}$ and their induced symmetric sums. For a symmetric quartic with coefficients $c_J$ we have
$$
 2c_T+\sum_{K\supset T,\ |K|=4}c_K=0
 \qquad (|T|=3)                                                   \tag{1}
$$
by comparing the cubic coefficient under complement.

There is a short proof when one additionally knows all red pairs and red triples are correct. For $D=\delta P-\delta Q$, all discrepancies through pairs vanish. The [singleton incidence identity](parity23.md#1-incidences-at-singletons) gives zero sum of $D$ over triples through each point. By reflection, $D$ is zero on mixed triples with correct parity, $-12$ on a parity error with one red and $12$ on a parity error with two reds, all modulo 63. Through a fixed red the two counts are bounded by 10 and 20, through a blue by 20 and 10. Their difference is a multiple of 21 and hence zero. If $W,V$ count the two types, summing over the reds gives $W=2V$, and summing over the blues gives $2W=V$. Thus both vanish. Apply the [pair and triple parity theorem](parity23.md).

The rest of this proof dispenses with those additional red checks.

## 2. Classifying one red and five blues

Restrict to $B$ and one red $i$. Complements still refer to $X$. The symmetric sums are divisible by three since complement reverses the sign and the total size is even. For each input the four entries used by [the first program](wing55.cpp) are
$$
 f=2^x,\qquad g=2^{m-x},\qquad
 p=(2^x+2^y)/3,\qquad q=(2^{m-x}+2^{10-m-y})/3 .
$$
Use $f,g$ modulo 63 and $p,q$ modulo 21. Powers in the numerators may use residues of exponents modulo six. The caps are five for the first two tables and four for the last two. On five inputs the predicted value of a quartic is the alternating sum of lower rank sums, starting positively at rank four. On six inputs the formulas using rank sums $v_j$ are
$$
 \begin{aligned}
 v_6&=v_5-v_4+v_3-v_2+v_1-v_0 &&\text{for degree at most five},\\
 v_6&=v_4-2v_3+3v_2-4v_1+5v_0 &&\text{for degree at most four}.
 \end{aligned}
$$
They follow by inversion on subsets.

Let $u_j$ be the exponent at the four blues omitting $j$, and $b$ the one at all five blues. Try every labeled $u\in\{0,\ldots,4\}^5$ and $0\le b\le5$. The two tests on $p,q$ at all five blues leave 652 assignments. The rank-zero through rank-three contributions in the alternating sum are $-44,-19$ respectively, using the known pure blue inputs.

Represent the ten triples with $i$ by coloring the edges on five blue vertices with their exponents from zero to three. Enumerate all $4^{10}$ colorings modulo permutations of the five vertices. There are 10,688 representatives. Try every labeled assignment of $u,b$ for each representative.

The ten four-sets containing $i$ are indexed by their **omitted** blue pairs. Give these edges colors from zero to four. For each blue vertex $j$ the five-set omitting it has four such predecessors incident to $j$ and one pure blue predecessor with exponent $u_j$. Enumerate the four ordered incident colors and the exponent of this five-set, requiring both quartic tests there. For efficiency, the list is indexed by the two required residues after removing the known lower contributions, the parity of $u_j$ and the four odd-predecessor counts modulo three for the unknown four-sets. These determine the tests by reflection. Match the five lists by requiring equal colors on every shared edge.

Finally use the degree-five equation for $f$ to recover $x$ on the whole six-set, rejecting residues outside the six powers. Use reflection, reject $y>4$, and check the other three degree equations. This leaves 46,157 records before relabeling.

For the next stage sort $u$ in nondecreasing order. **Restore every permutation of the five blues giving that sorted order** in each record, and remove only exact duplicates. The [driver](onecolor.py) does this explicitly. There are 171,880 labeled records in twenty groups indexed by the sorted $u$ and $b$. Each record lists five digits $u$, one $b$, the full six-set residue and its complementary residue, the ten mixed triples, the ten mixed four-sets and the five mixed five-sets. Pairs are ordered lexicographically.

## 3. Matching five red extensions

For each of the twenty groups we must choose five records with repetition, one for each red point. We impose three conditions.

**Parity at blue pairs.** Mark the mixed triples of even exponent in each record as an error graph on the blues. At a blue pair the two predecessors and the three pure blue successors are even. The number of odd red extensions must be five modulo three. Consequently every edge occurs in zero or three of the five error graphs.

**Fourth-level Walsh sums.** For each $J\subset B$ of size four and $H=F,G$, let
$$
 L_H(I)=\sum_{Y\subseteq B}(-1)^{|J\cap Y|}H(I\cup Y)
 \qquad(I\subseteq A).
$$
This is affine in the red bits modulo 63 because it eliminates blue monomials missing any point of $J$. Thus
$$
 \sum_{i\in A}L_H(\{i\})=4L_H(\varnothing)+L_H(A).
$$
Since $|J|$ is even, $L_H(A)=L_{H^c}(\varnothing)$. The right side is known from the common blue inputs and reflection. For $F$ it is three times the signed sum of $p+f$ on those inputs. For $G$ use $q+g$. These are ten equations modulo 63.

**Cubic incidences.** Apply (1) to $\delta P/3$ and $\delta Q/3$ modulo 21 at each blue triple $T$. Their coefficients through pairs vanish on the six points under consideration. The cubic coefficient at $T$ is zero. Thus the two known pure blue four-set discrepancies and the five mixed fourth coefficients through $T$ must sum to zero. For each mixed four-set its coefficient is the raw discrepancy there minus those on the three mixed triples inside it. This gives twenty equations modulo 21.

[The second program](join55.cpp) groups records by error graph. Sort the five graphs by decreasing edge count with ties broken by increasing mask. Choose the first three. Their union is the full union since any occurring edge has multiplicity three. On each edge appearing once, twice or three times the last two graphs therefore need multiplicity two, one or zero respectively. This determines all possible pairs of remaining masks by assigning every multiplicity-one edge to either graph. Prune if the number of edges needed exceeds twice the size of the third graph or if either last graph must be larger than the third.

Among triples of masks keep only a lexicographically minimal image under simultaneous permutations preserving the sorted blue base, re-sorting the three masks after permuting. This is safe even for ties with the last two graphs. The last two are bounded only by size and tried in either order up to exchange. No condition on their numerical masks relative to the third is used. The earlier expansion ensured that all required labeled records are available.

For each pair of remaining masks, store sums of the first sixteen equation entries modulo seven. The implementation packs the residues in four-bit digits. When adding two residues the digit sum is at most twelve. Adding one tests for a sum at least seven via the fourth bit without spilling to a neighbor. Subtract seven in each such digit. To negate a digit use seven minus that digit, with the next addition reducing seven to zero. Every key match is checked against **all thirty equations at full modulus**. Hash collisions retain all candidates.

Across the twenty groups the computation takes 68,238,092 triples of masks after the initial pruning and examines 47,378,958,309 triples of records in the lookup step. Two key matches reach the full check. Only one passes. It has all pure blue inputs correct and all five extensions equal to the standard record, with first exponent one throughout each red singleton row and complementary exponent four on the opposite four reds. Hence the proposed split holds modulo six for $s\le1$. By reflection it holds for $s\ge4$ as well.

## 4. Recovering a red pair row

We give a separate argument which requires only the split modulo six for $s\le1$. Fix a red pair $I$ and let the blue input $Y$ vary. The restrictions of $\delta F,\delta G$ to this row have blue degree at most three modulo 63. Indeed their values equal the mixed second difference in the two red bits since the discrepancies vanish on smaller rows. For the same reason $\delta P,\delta Q$ have blue degree at most two here. The standard values subtracted are
$$
 4,\quad 2^{|Y|},\quad 12,\quad 2^{|Y|}+2^{5-|Y|},
$$
respectively. Constants can be ignored in the high-degree coefficient tests.

Modulo three, $t-(-1)^s$ has pure level five. Its blue Walsh coefficient indexed by $J\subseteq B$ has pure red level $5-|J|$ and vanishes at the empty and singleton red inputs. A function at red level zero or one with this vanishing is zero by affine interpolation. For levels five or four multiply by the full red character to obtain the same conclusion. Thus only blue levels two and three can occur. At the chosen red pair $t-1$ is the indicator of odd $h$ modulo three.

[The third program](row55.cpp) constructs two lists independently.

1. Split the five blue bits into four plus one. Each half of the oddness indicator has zero Walsh coefficients at levels zero and four on four bits, since both the sum and the difference of the two halves must vanish there. Level-one coefficients of the halves must be opposites and level-three coefficients equal. Enumerating the binary halves and matching them modulo three gives 6,561 tables.
2. Over the field of seven elements choose $v=h\bmod3$, so $F=2^v$ and $\delta G=2^{2+|Y|-v}-2^{|Y|}$. In each four-bit half, enumerate $3^{15}$ assignments off the top input. Zero fourth coefficient determines both entries at that input. Require their consistency with the displayed values at one common $v$. There are 882,019 possibilities for each half. Matching the four cubic coefficients of each table between halves enforces degree at most three on five bits, giving 261,350 tables.

Each pair of list entries determines $x=h\bmod6$ everywhere on this row. First require $x\le 2+|Y|$, leaving 20,897,886 combinations. For the complementary residue, the two red deletions both change parity when $x$ is even and neither does when it is odd. The blue deletions are read directly from the sign table. Use reflection and require $y\le8-|Y|$, leaving 6,088,221 combinations. Now check the two degree-two bounds for $\delta P,\delta Q$ modulo 63 by subset inversion. Exactly one row remains, with $x=2$ throughout. It passes both degree-three bounds as well.

This holds for every red pair. Reflection now gives the standard residues for all complementary red triples and completes the proof.

## Reproduction

Use a C++17 compiler and Python 3.10 or later, with only their standard libraries. For example, in this directory run

~~~sh
c++ -std=c++17 -O3 wing55.cpp -o wing55
c++ -std=c++17 -O3 join55.cpp -o join55
c++ -std=c++17 -O3 row55.cpp -o row55
python -B onecolor.py --workers 4
~~~

The optional worker count partitions the same enumeration. The [reference output](onecolor.txt) was obtained with nine workers using Microsoft C++ with optimization. The driver checks the intermediate totals and the final results. The third program can also be run on its own.
