# A triple parity criterion on eleven coordinates

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [fixed split problem](../general/README.md) on $|X|=11$ coordinates. The multilinear degrees of $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ are at most five and six. The exponent $h(S)$ is an integer between zero and $|S|$. Let $A$ consist of the red coordinates, those with $h(\{v\})=1$. Write $p=|A|$, $i(S)=|S\cap A|$, $V^c(S)=V(X\setminus S)$.

**Theorem.** If $h(S)\equiv i(S)\pmod 2$ on at least 162 of the 165 triples, then $p=5$ and $h(S)=i(S)$ for every input. This imposes no separate condition on pairs.

## From 162 to 165

Work over $\mathbb F_3$. Set $t=(-1)^h$ and $e=t-\chi_A$ with $\chi_D(S)=(-1)^{|S\cap D|}$. Since $t=F=\chi_X G$ in this field, its Walsh support lies at level five. Indeed $F$ excludes levels above five and multiplying $G$ by $\chi_X$ excludes levels below five. Cube adjacency acts on level $d$ by $11-2d$. At the empty set the adjacency equation gives $11-2p\equiv 1$, hence $p\equiv5\bmod3$. Thus adjacency fixes $e$.

The empty and singleton errors vanish. Consequently
$$
 e(P)=\sum_{T\supset P,\ |T|=3}e(T),\qquad
 0=\sum_{P\ni v,\ |P|=2}e(P)=2\sum_{T\ni v,\ |T|=3}e(T).
$$
Every vertex used by the exceptional triples must occur at least twice. One or two distinct triples cannot do this. Three would use at most four vertices, hence exactly four, with degrees $3,2,2,2$. At each degree-two vertex the two signs cancel. This would force three nonzero signs to be pairwise opposite, impossible. Thus every triple and pair retains parity.

The [height and singleton reductions](../eleven/README.md) give $p\in\{2,5,8\}$, $h\le8$, $h(X)=5$ and $h^c(\{v\})=5-h(\{v\})$. The sum of $\chi_A$ on triples is the coefficient of $z^3$ in $(1-z)^p(1+z)^{11-p}$, respectively $21,-5,5$. The sum of $t$ there equals $-5$ modulo three since all its Walsh characters have level five and their coefficients sum to $t(\varnothing)=1$. Only $p=5$ remains.

## From parity to the integer exponents

Let $(x,y)=(h(S),h^c(S))$. Apply the [population constraints](../eleven/parity.md) with blocks of sizes five and six, adding two restrictions.

* At size three keep only $x\equiv i(S)\bmod2$.
* At size four the number of odd predecessors is $i(S)$ for even $i(S)$ and $4-i(S)$ otherwise. Enforce this modulo three using [reflection](../general/README.md), $y\equiv x+5-2r\bmod 6$, where $r$ counts deletions changing parity.

The columns count complementary pairs of subsets using the smaller set, grouped by color counts and $(x,y)$. No permutation invariance of $h$ is required. Write $q$ for the counts of blue pairs in states $(2,1),(2,7)$ followed by red pairs in states $(0,1),(0,7)$. These are all the incorrect pairs.

For the [degree and neighbor constraints](../higher/flowproof.md) written as $Mz\le b$, with some equality rows, the integer weights $w$ are nonnegative on the inequalities. For cost $c$ and $L=10^{15}$, nonnegative populations with sum $1024$ satisfy
$$
 Lcz\le wb-1024\min_j((wM)_j-Lc_j).
$$
The first vector in [triparity.json](triparity.json) gives $L\sum q_i\le7943108943355679<8L$. Enumerate the 330 nonnegative vectors with sum at most seven. Prepend the four count equations and apply the same test with zero cost and 22 more weight vectors. Exactly 50 choices survive these tests.

Follow [the rank-sum calculation](../eleven/ranks.md#theorem-2). It uses the six ranks $0,1,2,9,10,11$ with weights $56,-21,6,1,-6,21$ for $F,F^c,(G-G^c)/3$. It also determines the sum of $G$ at rank three modulo seven by divisibility of its generating polynomial by $(1+z)^5(1+2z)$. In the notation there, parity fixes four totals in the ordered lists $L_0,L_2$ of triple states.
$$
 b+v=10,\quad z+d=20,\quad X+B=60,\quad Y+V=75.
$$
In fact the odd monochromatic triples are all red, and the odd mixed ones have one red. Thus for the mixed $F$ sum we have $F'=2n-60+3B+6V$, $n=135$. Loop over $v,d,V$ and determine $B$. Use the same residual sums $u,r$ as in the linked calculation. Loop over $i,k,j$ in its notation, then determine $h,l$ there and check the counts. This gives 544 inventories.

## Counting red incidences

Set $R=(F+F^c)/3$. It has degree at most four by cancellation of the fifth degree and is integral by reflection. Let $R_k$ be the sum at size $k$, and $R_{k,v}$ the partial sum over sets containing $v$. Write $s_v=R_{2,v}$. Then
$$
 R_{3,v}=5s_v+R_2-345-15R(\{v\}).
$$
Indeed fix $v$ present and interpolate the degree-four average on the other ten bits using ranks $0,1,8,9,10$. The weights for the rank-two sum are $-21,6,1,-6,21$. The five input sums are $R(\{v\}),s_v,R_2-s_v,R_1-R(\{v\}),R_0$ since $R=R^c$. Use $R_1=96$, $R_0=11$.

Summing over red vertices therefore requires
$$
 \sum_{|S|=3}i(S)R(S)=5(260-6q_3+78q_4)+5(R_2-435),
$$
$$
 R_2=385-9q_1+33q_2-3q_3+39q_4.
$$
Here the split has ten red pairs of weight four, thirty mixed pairs of weight six and fifteen blue pairs of weight eleven. Each changed red pair is counted twice in the red incidence sum. The left side is known because monochromatic and mixed triple states determine $i(S)$ once parity is known.

Seven inventories remain. Prepend all 17 count equations for the four pair states and thirteen triple states. Four further integer weight vectors leave just the split counts, in particular $q=0$. The [exact pair theorem](../mixed/pairs11.md) now finishes the proof.

Run `python -B triparity.py` with Python 3.10 or later from this directory. The [checker](triparity.py) uses only integer arithmetic, the standard library and the linked local modules. It verifies these eliminations conditional on the previous results. The unrestricted eleven-coordinate classification remains open in these notes.
