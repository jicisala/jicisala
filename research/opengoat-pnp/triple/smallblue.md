# Any 61 of the 70 all-blue quartet checks suffice at $b=8$

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Take the [quintet setting](quintets.md) with five red and eight blue coordinates, integer degree bounds five and eight, and correct exponent parity on every five-set. Call a set active if its exponent and its red count have different parity.

**Theorem.** If any 61 of the 70 all-blue four-sets are known to be inactive, the table splits exactly. Equivalently a nonsplit table under the quintet hypotheses must have at least ten active all-blue four-sets.

The [eight-blue proof](eightblue.md) handles zero active all-blue four-sets. We exclude counts one through nine. Two computations are needed, one on the blue face and a second using red coordinates. Reproduction requires Python 3.10 or later and a C++20 compiler. The [Python checker](smallblue.py) uses the standard library and [blue4.py](blue4.py). Its [compiled helper](smallblue.cpp) enumerates sign constraints.

~~~sh
g++ -O3 -std=c++20 smallblue.cpp -o smallblue
python -B smallblue.py ./smallblue
~~~

## Constraints that persist on eight blues

Let $H$ be the family of active blue four-sets, called edges below. For $Y$ a set of $s$ blues write $q(Y)$ for the number of these edges it contains. Recall from [the all-blue calculation](blue4.md) that its activity indicator is $(5-s)q(Y)$ modulo three, and $d$, the number of sign-changing deletions, is zero modulo three at multiples of three and congruent to $q(Y)$ otherwise.

Use $D=F^c-4F$ modulo seven with the complement in the full thirteen-coordinate cube. Write $D_j(Y)$ for the sum of the values of $D$ at $j$-sets inside $Y$. Its degree is at most five. It vanishes below size four and on six-sets. The four-set values are $1,4$ on edges and zero otherwise. By interpolation, for $s\ge5$,
$$
 D(Y)=D_5(Y)-(s-5)D_4(Y).
$$
On each six-set this gives $D_5(Y)=D_4(Y)$. For $s=7,8$, summing over its six-sets gives
$$
 (s-5)D_5(Y)=\binom{s-4}2D_4(Y).
$$
Since $s-5$ is invertible, we recover $D(Y)=(6-s)D_4(Y)/2$ **at sizes seven and eight**. We do not use that formula at size five. The inclusion argument that would imply it at size five required eleven blue vertices.

At sizes five, seven and eight, the residue of $q(Y)$ determines the allowed class of $D(Y)$, respectively $\{0\},\{1,2,4\},\{3,5,6\}$ for residues $0,1,2$. This follows from $D=(2^{5-2d}-4)F$. At size six the activity constraint forbids $q(Y)\equiv1\bmod3$, and at seven it forbids $q(Y)\equiv2\bmod3$.

## Enumerating small supports

Every edge lies in six six-sets, each of which needs another edge. An additional edge meets at most three of those six-sets. To meet three it must share three points with the original edge. Even two such edges leave at least one six-set uncovered, since their two extra points can both be avoided when choosing two out of the four points outside the first edge. Thus a nonempty $H$ has at least four edges.

In particular two edges must intersect in two or three points, since both occur in some six-set. Up to a permutation begin with masks $15,51$ or $15,23$ in the usual bit encoding of subsets of $\{0,\ldots,7\}$. At each step list the six-sets whose current number of edges is one modulo three. Each needs at least one more edge, and each new edge covers only six six-sets. If the required count exceeds six times the remaining budget, prune. Otherwise choose a violated six-set with the fewest still available edges. Branch on the first of these edges included in the completion, excluding earlier options in that list. If no violation is present, use all remaining edges as the list. The same support may be visited from both initial pairs. This does not affect exhaustion.

At the target size, enforce all six- and seven-set activity constraints. Next assign labels $1,4$ to the edges and impose the class tests on sizes seven and eight. Finally give each five-set its allowed domain from its $q(Y)$. Use the 28 equations $D_5(Y)=D_4(Y)$ on six-sets, eliminate modulo seven, and enumerate the permitted values of the free variables, testing every pivot domain.

| Edges | Initial supports visited at target | Passing labelings | Passing labelings after five-set test |
|---:|---:|---:|---:|
| 4 | 3 | 0 | 0 |
| 5 | 1 | 0 | 0 |
| 6 | 46 | 0 | 0 |
| 7 | 16 | 0 | 0 |
| 8 | 348 | 432 | 96 |
| 9 | 904 | 132 | 0 |

The 96 labelings have four underlying supports. The checker tests all $8!$ permutations to verify they are images of
$$
 H_0=\{15,51,85,105,150,170,204,240\}
$$
in bit masks. These select one point from each of the pairs $\{0,7\},\{1,6\},\{2,5\},\{3,4\}$ with an even number of choices of the larger member. There are 192 permutations preserving $H_0$. In what follows we discard the labels and impose only necessary parity conditions.

## Reintroducing the reds

Fix $H=H_0$. For red $i$ write $H_i$ for the blue triples active with $i$, and for distinct reds $i,j$ let $K_{ij}$ be the blue pairs active with both of them. Write $p_i,p_j,g$ for their respective counts within $Y$. By [lower-rank recovery](layers.md) the error on a set of size $k$ is $5-k$ times the sum of the four-set errors in it. Each active four-set contributes the sign of its red count. Thus the activity indicators with one and two reds are
$$
 (4-s)(p_i-q),\qquad (3-s)(g-p_i-p_j+q)\pmod3.
$$
Either value equal to two is forbidden.

### One red

Test every family of triples by extending partial masks. Use the order of triples by increasing eight-bit subset mask. The first 20 choices are triples on vertices zero through five. The next 15 contain vertex six and two earlier vertices, the next 15 contain seven and two of the first six, and the last six contain both six and seven. For each block use all assignments to its bits and test every newly available $Y$. Only $s=5,6,8$ need tests since $s\le3$ passes automatically and $4-s$ vanishes at four and seven. Exclude $p_i\equiv q+2(4-s)$ for the tested sizes. The compiled helper uses bit masks of assignments to each new block, excluding the forbidden residue after subtracting the contribution of the prefix.

There are 6,248 families. The Python checker groups them into 76 orbits under the 192 permutations preserving $H_0$, checking that every orbit it removes is present in full.

### Two reds and consistency across five reds

Order these orbits by size, breaking ties by least mask. Among the five reds choose $i$ whose family lies in a highest orbit, and permute the blues so it has the least mask in that orbit. Allow every labeling of any orbit at or below it for $j$. The pair graph $K_{ij}$ is enumerated as in [the eight-blue argument](eightblue.md), now excluding $g\equiv s+p_i+p_j-q\bmod3$ when $3\nmid s$. At $s=1,2$ the formula always gives an allowed indicator. All larger applicable sizes are tested. There are 29 records $(H_i,H_j,K_{ij})$.

Choose four records with the same $H_i$, allowing repetitions and disregarding their order. The [triple extension equations](sign.md) at every blue triple $T$ and every triple consisting of $i$ and a blue pair $E$ require
$$
 [T\in H_i]+\sum_{j\ne i}[T\in H_j]\equiv\#\{Q\in H_0:T\subset Q\},
$$
$$
 \sum_{j\ne i}[E\in K_{ij}]\equiv\#\{T\in H_i:E\subset T\}\pmod3 .
$$
In each equation blue and red extensions have opposite signs. There are 64 choices satisfying the first set of congruences. None satisfies the second as well. Thus the surviving blue support cannot extend, completing the proof. No conclusion is drawn here about ten or more active blue four-sets.
