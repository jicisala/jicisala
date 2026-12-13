# The full integer classification for two degree-five caps

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X=\{0,\dots,9\}$. Let $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ for integers $0\le h(S)\le |S|$. Assume both multilinear degrees are at most five over the integers. Put $A=\{i:h(\{i\})=1\}$. Join $i$ and $j$ in a graph $H$ when $h(\{i,j\})=1$.

**Theorem.** We have $|A|=5$ and $h(S)=|S\cap A|$ everywhere. In particular the two-point rule is automatic. For every switch one of the two increments is zero, so their product sums to zero. This result uses integer degree constraints on the original ten-bit cube.

The first stage shows that if this fails, then after relabeling and possibly exchanging $F$ and $G$, we have $A=\{0,1,2,3,4\}$ and $H$ has adjacency masks

$$
 (930,961,384,640,992,17,18,31,535,283).
$$

Bit $j$ of mask $i$ records the edge $ij$, starting at bit zero. The exceptional graph is a necessary condition for a counterexample. The second stage rules it out by counting states above pairs of vertices.

The starting point is the earlier [population reduction](../frontier/balanced.md) and its bound on reversed pairs. In particular, $|A|=5$, both exponents are at most seven, at most nine vertices of the cube attain seven in either factor combined, and at most one same-color pair has the wrong even exponent. The complete bipartite graph across the colors gives the claimed split. The graph enumeration and population method for nine coordinates was described by 0xshuzo and the Team D coordinator in the [public discussion](https://opengoat.com/c/pnp/t/a2b5f67bb875.json). Here we use scalar values at individual triples and constraints linking several subset sizes.

## Scalar data

Write $\bar S=X\setminus S$ and use

$$
 P=F+G,\qquad Q(S)=P(\bar S),\qquad R=(P+Q)/3.
$$

The first two degrees are at most five. The top odd degree cancels under complementation, so $R$ has degree at most four. The reflection law from the population reduction gives opposite parities for $h(S)$ and $h(\bar S)$, so $R$ is integral. In the same notation, if $r$ counts the deletions changing exponent parity, then

$$
 h(\bar S)\equiv h(S)+5-2r\pmod6.
$$

If $s=|S|$ and $o$ counts odd exponents among the deletions, use $r=o$ for even $h(S)$ and $r=s-o$ for odd $h(S)$.

At the origin $(P,Q,R)=(2,64,22)$ and on singletons $(P,Q,R)=(3,48,17)$. On each pair, $P$ is five minus its edge indicator. On mixed-color edges $R=12$, on same-color edges $R=24$, and on nonedges $R=15$, except that a reversed same-color pair has $R=45$. These values follow by the reflection formula and the exponent bound of seven. Both allowed orientations of a reversed pair give the same $P,Q,R$.

For a triple $T$ write $o_T$ for its edge count modulo three, represented by $0,1,2$. The possible pairs $(P,R)$ are obtained by trying $h(T)=0,1,2,3$ with that deletion residue.

| $o_T$ | Baseline | Ordinary change | High change |
|---:|---:|---:|---:|
| 0 | $(9,15)$ | $(6,24)$ | $(6,45)$ |
| 1 | $(9,11)$ | $(6,14)$ | impossible |
| 2 | $(6,10)$ | $(9,25)$ | $(9,46)$ |

Denote the baseline $R$ by $R^0(T)$, and write $R(T)=R^0(T)+3z_T$. Thus $z_T$ is zero, $\delta_{o_T}$, or $\delta_{o_T}+7$ with $\delta=(3,1,5)$. The high change is available only in types zero and two. It uses an occurrence of exponent seven on $\bar T$. A reversed pair also uses such an occurrence.

On four-sets the possibilities $(R,P)$ are

$$
 (8,8),(10,10),(11,17),(14,8),(17,17),(25,10).
$$

On five-sets the possibilities for $R$ are $8,10,12,15,17,22$. These lists follow already from the opposite antipodal parities.

## Incidence identities

Write $I_j(f,U)=\sum_{|S|=j,\,S\supseteq U}f(S)$ and $D_j(f,U)=\sum_{|S|=j,\,S\cap U=\varnothing}f(S)$. Denote the total at rank $j$ by $f_j$. For fixed $U$, size $m$, the means

$$
 I_{m+k}(f,U)/\binom{10-m}k
$$

agree with a polynomial in $k$ of degree at most $\deg f$. Indeed a monomial on $d$ free coordinates has mean $\binom kd/\binom{10-m}d$. To recover a sum at free rank $k$ from sums at free ranks $J$, the multiplier at $j\in J$ is

$$
 \frac{\binom{10-m}k}{\binom{10-m}j}
 \prod_{l\in J\setminus\{j\}}\frac{k-l}{j-l}.
$$

The following identities use this formula. The fixed endpoint values are those in the scalar data above. Upper ranks are rewritten as disjoint sums on complements. Here $i$ denotes a singleton, $e$ a pair, $T$ a triple and $U$ a four-set.

$$
\begin{aligned}
 P_3&=780+5(P_2-200)+(Q_2-1600),\\
 I_3(R,i)&=4I_2(R,i)+R_2-690,\\
 I_4(P,e)&=-6P(e)+3I_3(P,e)+D_3(Q,e)-3D_2(Q,e)+1664,\\
 I_4(R,T)&=3R(T)+D_3(R,T)-3D_2(R,T)+494,\\
 I_5(R,T)&=3R(T)+3D_3(R,T)-8D_2(R,T)+1257,\\
 I_5(R,U)&=2R(U)+D_3(R,U)-2D_2(R,U)+218.
\end{aligned}
$$

The free interpolation ranks used as input nodes are respectively $(0,1,2,8,9,10)$, $(0,1,7,8,9)$, $(0,1,5,6,7,8)$, $(0,4,5,6,7)$ for both triple identities, and $(0,3,4,5,6)$.

Fix the reversed pair or specify that it is absent. The integer $L=(P_3-720)/3$ now counts triples with $P=9$. The second identity fixes the vertex sums

$$
 B_i=\sum_{T\ni i}z_T
     =\big(4I_2(R,i)+R_2-690-I_3(R^0,i)\big)/3.
$$

Set $W=\sum_i B_i/3$. If $n_2$ is the number of type-two triples, $b_j$ counts all changes in type $j$ and $w$ counts high changes, then

$$
 b_0+b_1-b_2=120-n_2-L,\qquad
 3b_0+b_1+5b_2+7w=W.
$$

These two equations determine $b_0,b_1$ after choosing $b_2,w$. Require $0\le w\le9$ and reduce the upper bound by one if there is a reversal.

## Exact search

The driver reconstructs the earlier 391 profiles and retains the underlying labeled graphs. Refinement by each vertex's current color and multiset of neighbor colors, followed by trying all permutations inside tied blocks, gives 639 oriented representatives. Taking the smaller representative under exchange of the color classes leaves 381. All reductions use actual permutations. The driver checks the identity of graph 375, which is reserved as the exceptional case in the theorem. The C++ search handles the other 380, including the standard graph as a control.

Two triples are adjacent in the following calculation when their intersection has size two. Put $J_T=\sum_{T'\text{ adjacent to }T}z_{T'}$. Inclusion–exclusion gives

$$
 D_3(z,T)=W-\sum_{i\in T}B_i+J_T+2z_T.
$$

Consequently, if $d_T=D_3(R^0,T)+3(W-\sum_{i\in T}B_i)$, the two incident sums have the form

$$
\begin{aligned}
 I_4(R,T)&=a_T+3(J_T+5z_T),&
 a_T&=3R^0(T)+d_T-3D_2(R,T)+494,\\
 I_5(R,T)&=c_T+9(J_T+3z_T),&
 c_T&=3R^0(T)+3d_T-8D_2(R,T)+1257.
\end{aligned}
$$

For each triple, the number of odd quartets above it is congruent to $5-o_T$ modulo three. Indeed the number of parity-changing flips is five modulo three by the earlier reflection argument. Either parity of the triple therefore gives five odd neighbors modulo three, and $o_T$ of them are below the triple modulo three. Odd quartets are precisely those with $P=10$. Trying all multisets of seven allowed quartet states gives

| Type | Minimum $I_4(R,T)$ | Maximum $I_4(R,T)$ | Maximum $I_4(P,T)$ |
|---:|---:|---:|---:|
| 0 | 60 | 159 | 105 |
| 1 | 58 | 175 | 112 |
| 2 | 56 | 167 | 119 |

Also $168\le I_5(R,T)\le462$ from its 21 terms. All variable contributions above are nonnegative, so exceeding an upper bound during construction rules out the branch.

The search places the $w$ high changes in increasing order, then lists the possible numbers of ordinary changes of each type at each vertex. Their weighted sum, with weights $3,1,5$, must equal the remaining $B_i$. The incidence counts over all vertices total three times the desired number of changes of each type. Available incident and nonincident triples give lower and upper bounds on these counts. The recursion chooses a vertex and type, tries every eligible subset of the prescribed size, and closes that vertex for that type. Each choice consumes the three corresponding vertex counts. A capped binomial estimate only orders the search.

There is a further pair bound. Write $V_e=I_4(P,e)$. We have

$$
 2V_e=\sum_{T\supset e}I_4(P,T)\le\sum_{T\supset e}(105+7o_T).
$$

After fixing the high changes, the planned numbers of ordinary changes fix the total future increment of $Q$ and its incident increments at every vertex. In $D_3(Q,e)$ take the total increment minus both endpoint increments, then add back the increment at triples containing $e$. Together with the term $3I_3(P,e)$ this last addition gives $3\Delta P+\Delta Q=2\Delta P+9\delta_j$, respectively $21,3,51$ for the three types. All are positive, so the remaining allowance in the displayed bound can be checked incrementally.

## Filtering complete triple lists

For each triple, the checker retains possible $I_4(P,T)$ from the seven-term multiset calculation at the required $I_4(R,T)$. It narrows their intervals by the exact pair sums $2V_e$. It next maintains domains for $R$ on quartets and five-sets and removes values only by necessary conditions.

* For each triple and each candidate multiset above it, every state's multiplicity lies between the number of forced positions and the number of positions allowing it. Equality with the latter count forces all those positions. Equality with the former forbids that state at further positions.
* For each sum constraint, a term can take a value only if adding that value to the interval for the other terms can attain a permitted target. This tests the 28-term sums $V_e$, the six-term sums $I_5(R,U)$, and the five-set identities below.
* Complementary five-sets have the same $R$. Since $\deg R\le4$, a five-set $S$ also satisfies
  $R(S)=\sum_{T\subsetneq S}(-1)^{|T|}R(T)$.

The search stops filtering a list when no domain shrinks further. The checked run visited 1,909,182 incidence plans, 23,696,294 search nodes and 2,760,982 complete lists. Nine survived, one for the standard graph and eight for graph 144. They all have no reversal. The eight give one scalar table through rank three under graph automorphisms allowing a color exchange.

## Last integer inequality

For this table the values of $P$ at ranks zero to three and seven to ten are fixed. The supplied 386 integer weights define a linear combination $c$ of all Walsh characters of levels greater than five. Thus $\sum_S c(S)P(S)=0$. Bound the left hand side from below by taking the exact known terms, the minimum of $c(U)P(U)+c(\bar U)Q(U)$ over the six allowed states for each quartet $U$, and the smaller of $12c(S)$ and $33c(S)$ at each five-set. The resulting integer is $611522856>0$, a contradiction. This eliminates graph 144.

## Constraints on the exceptional graph

In graph 375 the three type counts are $(32,42,46)$. A reversal would give $W=110$ and $L=100$, hence $b_2\ge26$ and $W\ge130$. With no reversal we obtain $W=50$, $L=70$, and

$$
 (B_0,\dots,B_9)=(21,21,11,11,11,11,11,11,21,21).
$$

Computing $a_T$ from the displayed masks gives minima $36,22,14$ in types zero, one and two. A high change in type zero would give $I_4(R,T)\ge36+150>159$. In type two it would give at least $14+180>167$. Thus $w=0$ and the only possible count triples $(b_0,b_1,b_2)$ are $(8,1,5),(5,5,6),(2,9,7)$. Both exponents are at most six everywhere.

## Symmetries of graph 375

The [second checker](exc_int.cpp) starts with exactly the three count triples above. It checks eight permutations preserving the graph and either preserving the colors or interchanging them. In the latter case interchange the tables as well. Each of $P,Q,R$ is unchanged by the interchange, and all the scalar tests are invariant under these permutations.

A plan lists the counts of the three ordinary changes incident to each vertex, in vertex order and then type order. Keep the lexicographically smallest plan under the eight permutations. Among the full lists of changes $z_T$ for such a plan, keep the smallest under the permutations fixing that plan, in increasing triple mask order. For any genuine solution one can perform the two minimizations successively. The two steps do not assume that a solution itself is symmetric.

The checker counts 81,653 plans after the first minimization. The assignment search visits 159,285,394 nodes and reaches 13,706,000 leaves before the second minimization. Applying the second minimization and the earlier quartet and five-set tests leaves 14,094 lists. As an additional check, running the original triple search on this graph without symmetry reduction gave 611,064 plans, 80,509,800 complete lists and 112,748 survivors before the new counting tests.

## Closing the exceptional graph by quartet counts

The following test uses the six allowed $(R,P)$ states on quartets, numbered $0$ through $5$ in the given order. For a subset $K$ of these six states let $N_K(B)$ count the quartets containing $B$ whose state belongs to $K$. We track all 31 nonempty subsets of $\{0,1,2,3,4\}$. The other counts follow by complementation. Write $u_T=I_4(R,T)$ for the sum above a triple after all changes, and $V_e=I_4(P,e)$ as before.

For each pair $e$ the eight triples above it satisfy

$$
\sum_{T\supset e} u_T=2I_4(R,e),
\qquad
\sum_{T\supset e}N_K(T)=2N_K(e).
$$

Indeed every quartet containing $e$ contains exactly two such triples. The checker uses these identities as follows.

1. For every triple $T$ the seven quartet domains give lower and upper bounds on $N_K(T)$. Count domains contained in $K$ for the lower bound and domains meeting $K$ for the upper bound. Enumerate the seven-term state multisets with $R$ sum $u_T$ and $P$ sum in the current interval. Keep only multisets meeting all 31 bounds, and replace each interval by the extreme counts among those retained.
2. For a pair $e$ enumerate the 28-term state multisets with $R$ sum $\tfrac12\sum_{T\supset e}u_T$ and $P$ sum $V_e$. These multisets are tabulated once by their sums. For every $K$, twice the candidate count must lie between the sums of the eight triple lower and upper bounds. Use the extreme doubled counts among the remaining multisets as bounds on the eight-term sum. Subtracting the bounds for the other seven terms gives new bounds on each single term.
3. Repeat the two steps until the intervals stabilize. Any empty list or inconsistent interval rejects the branch. If the number of domains meeting $K$ equals a required lower bound, every one of those domains must take a state in $K$. If the number contained in $K$ equals a required upper bound, every other domain must avoid $K$. Apply these deletions and alternate with the previous domain tests until no further domain shrinks.

All restrictions are necessary. The actual multisets and counts of any solution survive each test. All intervals and domains are finite, and a repeated pass is needed only after a strict narrowing.

For each surviving list, choose the first quartet in increasing mask order among those with the smallest domain of size greater than one. Try each of its states, rerunning the tests after every choice. A branch with all quartet domains singletons and no contradiction would count as a survivor, even if the five-set domains were still ambiguous. The search has depth at most 210 and uses no cutoff.

The initial tests leave 14,094 triple lists. The additional count propagation leaves 531 before branching. The entire quartet search, including the 14,094 initial nodes, visits 43,595 nodes and has **zero survivors**. This excludes graph 375.


Together the two searches exclude every nonstandard graph. The complete bipartite case was proved in [the previous integer certificate](../frontier/balanced.md), proving the theorem.

## Reproduction

Use Python 3.10 or later and a C++17 compiler. The Python driver uses the standard library and the adjacent frontier directory. It regenerates the graph input, invokes the first executable and checks the final Walsh inequality and the quota reduction. In a shell with GCC one can run

~~~text
python -B ../frontier/balanced.py
python -B ../frontier/height_check.py
g++ -O3 -std=c++17 scalar5.cpp -o scalar5
python -B deviations.py ./scalar5
g++ -O3 -std=c++17 -pthread exc_int.cpp -o exc_int
./exc_int 8
~~~

With MSVC use the following commands in a developer shell after the two frontier checks.

~~~text
cl /O2 /EHsc /std:c++17 scalar5.cpp
python -B deviations.py scalar5.exe
cl /O2 /EHsc /std:c++17 exc_int.cpp
.\exc_int.exe 8
~~~

The last argument is an optional positive thread count. Each worker traverses the same ordered list of canonical plans. A shared atomic counter assigns a distinct next plan number to each worker as it becomes available. All workers must agree on the count of eligible plans and the combined number processed must match it. The number of intermediate nodes in the first checker can depend on tie breaking. The candidate sets and final conclusion are independent of the branching order. The [first checker](scalar5.cpp), [driver](deviations.py) and [Walsh weights](rays144.json) complete the reproduction package.
