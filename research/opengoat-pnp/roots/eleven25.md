# An incidence obstruction at eleven reds for degree 25

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof, program and manuscript. This is an informal result with a finite check. It has not undergone peer review or Lean verification.

Let $|X|=25+b$, $0\le h(S)\le |S|$ be integers, $F=2^h$, $G=2^{|S|-h}$, with multilinear degrees at most $25,b$ in the membership variables. Color each coordinate red if its singleton exponent is one and blue otherwise. Let $A,B$ be the color classes and $r(S)=|S\cap A|$.

**Theorem.** Assume $|A|=25$ and $h(S)=r(S)$ when $|S|<25$. Suppose some 25-set satisfies $h(S)\not\equiv r(S)\pmod 6$. Then the least red count among such 25-sets cannot be eleven.

The restriction on small sets is essential to the argument. The theorem leaves other possible first red counts to separate analysis.

## 1. Complementation and the two families

We record the required congruence. Write $\bar S=X\setminus S$, $\chi_I(S)=(-1)^{|I\cap S|}$, $t=(-1)^h$, $k=|S|$, and $H=\chi_XG$. In the Walsh basis of characters $\chi_I$, the degree bound on $F$ allows only levels $|I|\le25$ and that on $G$ allows only levels $|I|\ge25$ for $H$. These statements hold modulo nine as well, since all basis-change denominators are powers of two. Both $F=t(-2)^h$ and $H=t(-2)^{k-h}$ reduce to $t$ modulo three. Therefore $t$ modulo three has only level 25, so $t(\bar S)=-t(S)$ even as integer signs.

Here is a short derivation of the complement formula. Let $d$ count all single-coordinate flips changing $t$ at $S$, and $e$ those deleting a member of $S$. The neighbor sum acts on level 25 by the scalar $|X|-50$, so $d\equiv25\pmod3$. Let $\Pi$ project onto the even Walsh levels less than 25. We have $\Pi t=0$ by the exact complement relation and
$$
 F(S)+F(\bar S)=2\Pi(F+H)(S).
$$
Use $(-2)^j\equiv1-3j\pmod9$ and divide by $-3$ to get
$$
 t(S)(h(S)-h(\bar S))\equiv 2\Pi(kt)(S)
 \equiv -\sum_{x\in X}\chi_{\{x\}}(S)
       \frac{t(S)-t(S\triangle\{x\})}{2}
 =t(S)(2e-d)\pmod3.
$$
Indeed $2k=|X|-\sum_x\chi_{\{x\}}$ and multiplication by a singleton character lowers the level precisely on indices containing its coordinate, selected by the half-difference. Including parity gives $h(\bar S)\equiv h(S)+25-2e\pmod6$.

Set $D=F-2^r$. It is homogeneous of degree 25 in the membership variables since it vanishes below rank 25. On sets smaller than 25 we have $e=r$, so $D(S)+D(\bar S)\equiv0\pmod{63}$ there. The polynomial on the left has degree at most 24 by top-degree cancellation. Thus the congruence holds everywhere by interpolation. In particular
$$
 F(S)+F(\bar S)\equiv 2^{r(S)}+2^{25-r(S)}\pmod{63}.
$$
The unordered sums of two members of $\{1,2,4,8,16,32\}$ are distinct modulo 63 by binary expansion and the range $[2,64]$. Hence $D(S)\equiv0$ or $c_{r(S)}$ modulo 63, with $c_j=2^{25-j}-2^j$. The second residue is nonzero by parity of the two exponents and is called a flip.

Suppose the first red count of a flipped 25-set is eleven. Fix a blue 14-set $J$ for which some red 11-set $I$ gives a flip at $I\cup J$. Let $\mathcal H$ be all such $I$, called blocks, with $N=|\mathcal H|>0$.

We use two divisibility statements.

* Each red 10-set belongs to a multiple of nine blocks.
* For every blue 13-set $K$, each red 11-set belongs to a multiple of seven red 12-sets $R$ with $R\cup K$ flipped.

For the first, every row with at most ten reds vanishes for $D$ modulo 63 by homogeneity and minimality. For each subset $W$ of the given 10-set, the row with reds $A\setminus W$ vanishes too by complementation. Its coefficient on the blue monomial indexed by $J$ is $c_{11}$ times the number of blocks disjoint from $W$ modulo 63. Since $c_{11}=7\cdot 2^{11}$ these counts are multiples of nine. Inclusion-exclusion gives the first statement. For the second, rows with at most eleven reds vanish modulo seven since $7\mid c_{11}$. Repeat with $K$ in place of $J$ and $c_{12}=2^{12}$, which is a unit modulo seven.

A red 10-set has only fifteen extensions, so its block count is zero or nine.

## 2. Excluding five blocks on a red 12-set

For a red 12-set $R$ let $u$ count its blocks, $v$ count blue deletions from $R\cup J$ giving a flip, and $w$ indicate a flip of $R\cup J$. Homogeneity gives $u c_{11}+v c_{12}\equiv w c_{12}\pmod{63}$ or
$$
 7u+2(v-w)\equiv0\pmod{63}.
$$
When $u>0$ the left side lies strictly between zero and 126. Hence $(u,v-w)$ is $(5,14),(7,7)$ or $(9,0)$.

At any block $I$, deleting and replacing a red point reaches $11\cdot8=88$ other blocks. Counting insertions first, among its fourteen extensions let $s$ have degree five and $t$ degree seven. Then $4s+6t+8(14-s-t)=88$, so $2s+t=12$.

If $s>0$, one extension has all fourteen blue deletions flipped. For each of these blue 13-sets $K$, the second divisibility statement then gives at least seven red extensions of $I$ that are flipped with $K$. Consequently the sum of $v$ over the fourteen red extensions of $I$ is at least 98. But it is at most
$$
 14s+7t+(14-s)=98-s.
$$
Indeed $w=0$ when $u=5$. This contradiction proves $s=0$. Thus **each block has twelve extensions of degree seven and two of degree nine**.

## 3. Counting the same pairs twice

Call a red 12-set of degree seven low and one of degree nine high. Sets of degree zero are inactive. Use $L,H$ for counts of low and high vertices in a graph, unrelated to the auxiliary Walsh function in Section 1.

For each red 13-set $T$, make a graph on $T$ with an edge $xy$ when $T\setminus\{x,y\}$ is a block. Vertex $x$ has degree equal to the block count of $T\setminus\{x\}$, so it is inactive, low or high. For each **nonedge** $xy$ with both ends active put
$$
 d=\min(\deg x,\deg y)-|N(x)\cap N(y)|
$$
where $N(x)$ means the set of graph neighbors. Assign a weight $c$ according to the endpoint types.

| Types | Low, low | Low, high | High, high |
| --- | ---: | ---: | ---: |
| $c$ | $-3+3d$ | $-14+d$ | $-23+8d$ |

We will use the finite graph inequality proved in Section 4,
$$
 2L+30H+\sum c\ \ge\ 0.                                           \tag{1}
$$

Now fix a red 11-set $Q$ which is not a block. Its active extensions $Q\cup\{x\}$ give $t$ low and $w$ high columns of a zero-one array. Put a one in row $y\in Q$ and column $x$ if $Q\setminus\{y\}\cup\{x\}$ is a block. Retain the $q$ nonempty rows. Each has sum nine by Section 1 since $Q$ itself is absent. Column sums are seven or nine by construction.

Pairs of distinct columns correspond bijectively, over all such $Q$, to the weighted nonedges in the graphs. Indeed $T=Q\cup\{x,x'\}$ and $Q=T\setminus\{x,x'\}$. The two column supports are precisely the graph neighborhoods of $x',x$, respectively, with their order reversed. In particular the weight uses the same intersection size. For each array we claim
$$
 -12t-43w-\sum c\ \ge\ 0.                                         \tag{2}
$$
If it is empty this is immediate. Otherwise $7t+9w=9q$, $t+w\le14$, $q\le11$, with $q\ge7$ if $t>0$ and $q\ge9$ if $w>0$. These give the seven rows of the following table. In row $y$ let $h_y$ count ones in high columns. Summing intersections by rows gives
$$
 \sum c =
 18\binom{t}{2}-7tw+49\binom{w}{2}
 -\sum_y \left[3\binom{9-h_y}{2}+(9-h_y)h_y+8\binom{h_y}{2}\right].
$$
The bracket is a convex quadratic in $h_y$. For the fixed sum $\sum h_y=9w$, its total is minimized over integers by distributing that sum as evenly as possible. Substitution gives the bounds.

| $q$ | $t$ | $w$ | Upper bound on $\sum c$ | Lower bound in (2) |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 9 | 0 | $-108$ | 0 |
| 9 | 0 | 9 | $-828$ | 441 |
| 9 | 9 | 2 | $-194$ | 0 |
| 10 | 0 | 10 | $-675$ | 245 |
| 10 | 9 | 3 | $-258$ | 21 |
| 11 | 0 | 11 | $-473$ | 0 |
| 11 | 9 | 4 | $-300$ | 20 |

There are $12N/7$ low sets and $2N/9$ high sets by Section 2. Each occurs in thirteen graphs and has five or three nonblock 11-subsets, respectively. Adding (1) and (2) over all graphs and all arrays cancels the weights exactly and gives
$$
 0\le\left(2\cdot\frac{156}{7}+30\cdot\frac{26}{9}
           -12\cdot\frac{60}{7}-43\cdot\frac{2}{3}\right)N
 =-\frac{2N}{7}.
$$
Since $N>0$, this proves the theorem subject to the graph check.

## 4. Finite graph inequality

Isolated vertices affect neither the neighborhoods nor any term of (1), so discard them. A nonempty graph has at least eight remaining vertices. All degrees are odd, so their number $n$ is 8, 10 or 12. For each $n$ and every permitted low count $L$, label the low vertices first and enumerate the graph of missing edges. Required degrees in this complement are $n-8$ and $n-10$ on the low and high vertices.

The [C++17 checker](eleven25.cpp) processes vertices in increasing order. At vertex $x$ it chooses exactly its residual number of missing neighbors among later vertices with positive residual degree. Among a consecutive run of later vertices having the same type, residual degree and already chosen neighbors, it suffices to consider prefixes of each possible length. Indeed edges between later vertices are still undecided, so any selected subset in a run can be moved to its prefix by a permutation preserving all decisions and types. This argument applies again after every fixed choice. It preserves all possible scores even if some graphs are visited more than once. Each leaf reconstructs the original neighborhoods, verifies the degrees and checks (1) directly using integer arithmetic. If no active vertex remains the score is zero without enumeration.

Compile with a C++17 compiler, for example

~~~sh
g++ -std=c++17 -O2 eleven25.cpp -o eleven25
./eleven25
~~~

The recorded output is

~~~text
active 8 leaves 1 minimum 16
active 10 leaves 28 minimum 2
active 12 leaves 2713219 minimum 0
~~~

