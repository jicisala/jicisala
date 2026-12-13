# Five doubled singletons on ten coordinates

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Suppose $X$ has ten elements and $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$ with $0\le h(S)\le |S|$ integral. Assume the two multilinear degrees are at most five over the integers. Write $A=\{i\in X:h(\{i\})=1\}$ and let $H$ be the graph joining $i,j$ when $h(\{i,j\})=1$.

**Result.** Necessarily $|A|=5$. If $H$ is the complete bipartite graph across $A,X\setminus A$, then $h(S)=|S\cap A|$ on the whole cube. Otherwise $H$ would differ from this graph on between four and twenty edges, have at most six edges within the two color classes combined, and have at most 25 edges in total. The accompanying integer certificate reduces possible nonstandard graphs to 390 population profiles up to the orientation convention below. It leaves open whether any such profile occurs.

The method uses the graph and population certificate approach described by 0xshuzo and the Team D coordinator on the [public switch discussion](https://opengoat.com/c/pnp/t/a2b5f67bb875.json) for nine coordinates. The enumeration and inequalities here are for the two degree-five caps.

## Reflection

Let $t(S)=(-1)^{h(S)}$, let $d(S)$ count flips changing $t$, and let $r(S)$ count such flips among deletions. We use

$$
 d(S)\equiv 5\pmod 3,\qquad
 h(X\setminus S)\equiv h(S)+5-2r(S)\pmod6.
$$

For completeness, use the characters $\chi_I(S)=(-1)^{|I\cap S|}$ modulo nine. Their orthogonal squared norm $2^{10}$ is a unit. The spans of characters and monomials through any fixed degree agree by $\chi_i=1-2x_i$. Thus $F$ has levels at most five and $J=\chi_XG$ has levels at least five. Both reduce to $t$ modulo three. Hence $t$ has just level five modulo three. Complementation therefore negates $t$ even as integer signs, and the neighbor sum of $t$ vanishes modulo three by the level-five eigenvalue $10-2\cdot5=0$. This gives the first congruence.

Let $P$ project to levels zero, two and four. Writing $\bar S=X\setminus S$ and $k=|S|$, we have $F(S)+F(\bar S)=2P(F+J)(S)$ modulo nine. Here $Pt=0$ by the sign reversal. Expanding $F=t(1-3)^h$ and $J=t(1-3)^{k-h}$ and dividing by $-3$ yields

$$
 t(S)(h(S)-h(\bar S))\equiv2P(kt)(S)
 \equiv -\sum_i\chi_i(S)\frac{t(S)-t(S\triangle\{i\})}{2}
 = t(S)(2r(S)-d(S))\pmod3.
$$

Indeed $2k=10-\sum_i\chi_i$, and multiplying by $\chi_i$ lowers a level-five character exactly when its index contains $i$. The half-difference selects precisely those characters. The second congruence follows by including the parity of the complement.

## Graph search

The first congruence at the origin gives $p=|A|\in\{2,5,8\}$. Exchanging the factors takes $p$ to $10-p$ and preserves $H$. We take $p=2$ or $5$, and when $p=5$ we may require vertex zero in $A$. At a blue singleton $d$ equals the graph degree, and at a red singleton $d$ equals ten minus the graph degree. In either case the graph degrees belong to $\{2,5,8\}$.

The verifier orders vertices by nonincreasing degree, considering each degree sequence of even sum. Before processing vertex $i$, the edges to vertices below $i$ are fixed. Later vertices of equal degree with the same neighbors below $i$ may be permuted without changing those data. In each consecutive block of this kind the neighbors of $i$ can thus be put first. Trying every possible initial segment in every block covers every graph up to relabeling. A vertex with negative remaining degree or remaining degree greater than the number of other unprocessed vertices is impossible. This gives 13,639 lists of adjacency masks, allowing repetitions up to isomorphism.

For each graph try every allowed coloring. The profile records the three edge counts by number of red ends, then for each possible number of red vertices in a triple it records the numbers of triples spanning respectively one and two edges. There are 3,862 distinct profiles at $p=2$ and 18,321 at $p=5$. No symmetry is imposed on the unknown functions.

## Integer inequalities

Use one count per state $(i,j,x,y)$ for complementary pairs $\{S,\bar S\}$ with $i$ red and $j$ blue vertices in $S$, $x=h(S)$ and $y=h(\bar S)$. Take the smaller of $(i+j,i)$ and $(10-i-j,p-i)$ lexicographically. On equality take $x<y$, possible since the parities differ. The counts are nonnegative integers of total 512. Within each oriented stratum the total is $\binom pi\binom{10-p}j$, halved on a tie. For $k=i+j\le1$ fix $x=i$. For $k\le2$ impose reflection using $r=i$ except at an odd pair where $r=j$.

For each $u,v$ with $u+v<5$, $0\le u\le p$, $0\le v\le10-p$, put

$$
 D(i,j,x)=(-1)^{i+j}\binom iu\binom jv 2^x.
$$

For each state use the row coefficient $D(i,j,x)+D(p-i,10-p-j,y)$, with right side zero. Use another row replacing $2^x$ by $2^{i+j-x}$ in the definition. These rows sum the two degree identities against every product of $u$ red and $v$ blue membership indicators. The alternating sum vanishes because each product with the respective factor has degree below ten.

The edge profile coordinates count rank-two states with $x=1$. On a triple, the number of odd deletion pairs is congruent to $r$ for even $x$ and $3-r$ for odd $x$, where $r\equiv(x+5-y)/2\pmod3$. The residues one and two determine their counts exactly. This gives the remaining profile rows.

Write the resulting equations as $Mz=b$. For any integer row weights $w$ we have

$$
 wb\ge512\min_j(wM)_j.
$$

The verifier checks these inequalities in integers. Nine weights exclude all profiles for two red vertices. Twenty-one more leave 391 profiles for five red vertices. For the complete bipartite graph use the final weight vector and let $c_j$ indicate $x\ne i$ or $y\ne5-i$. The verifier obtains

$$
 10^8\sum_j c_jz_j\le wb-512\min_j((wM)_j-10^8c_j)=897544.
$$

Integrality forces zero discrepancies. For the other 390 profiles the indicated graph bounds follow by direct counting. Running the supplied Python script beside its JSON file reproduces the checks using only the standard library.

## Further bounds on the exponents

The companion files height_check.py and height.json use the same 391 surviving profiles and the same matrix. They show that both exponents $h(S)$ and $|S|-h(S)$ are at most seven throughout the cube. At most nine vertices can attain seven in either factor combined. Among same-color pairs there is at most one whose exponent is even and differs from its red count.

For an indicator row $c$ on the state columns and weights $w$ put

$$
 U(w,c,b)=wb-512\min_j((wM)_j-10^9c_j).
$$

Then $10^9cz\le U(w,c,b)$. The verifier takes the minimum over the supplied weights for each profile and then the maximum over profiles. The resulting bounds are as follows.

| States counted by $c$ | Weights | Upper numerator |
|---|---:|---:|
| $k=2,\ y\in\{0,8\}$ | 1 | 767440026 |
| $k=2,\ i\ne1,\ x\ne i,\ x\ne1$ | 1 | 1611785434 |
| $k=3,\ y\in\{0,7\}$ or $k=2,\ y\in\{1,7\}$ | 3 | 9862339811 |

The first count must vanish. At ranks nine and ten reflection at singletons and the origin already bounds both exponents by five. Hence every exponent is at most seven. Its possible occurrences at ranks seven and eight are exactly those counted in the last row. The middle row counts precisely the indicated reversed same-color pairs, and gives a strict upper bound of two.

## A disagreement bound for every comparison split

In the ten-coordinate case with both caps five, any nonstandard table differs from every five-set split on at least **177 of the 1,024 vertices**. If the comparison set differs from the doubled singleton set, the lower bound is **197 vertices**. Here a vertex means a subset of the ten coordinates.

By the preceding graph reduction it suffices to consider the 390 remaining nonstandard profiles. Let $A$ be the red five-set and $Y$ any comparison five-set. Write $r=|A\cap Y|$ and refine each column $(i,j,x,y)$ by $z=|S\cap Y|$. Orientation of the antipodal pairs still uses only $(i,j)$. Since $|A|$ is odd, there is no tied stratum. The total at $(i,j,z)$ is

$$
 \sum_{h+k=z}\binom rh\binom{5-r}{i-h}
                 \binom{5-r}k\binom r{j-k}.
$$

Keep the original rows. In addition, for $c\ge1$ and nonnegative $a,b$ with $a+b+c\le4$, sum each degree identity against

$$
 \binom ia\binom jb\binom zc.
$$

This multiplier has multilinear degree at most four even when the sets overlap. Each binomial counts contained subsets and hence is a sum of membership monomials of the indicated degree. For $F$ the row coefficient is the sum of

$$
 (-1)^{i+j}\binom ia\binom jb\binom zc2^x
$$

and its counterpart at $(5-i,5-j,y,5-z)$. For $G$ replace $2^x$ by $2^{i+j-x}$. The right sides vanish by the degree caps. These give forty more rows.

Let $Mu=b$ denote the resulting system. In each column use cost $d_j=\mathbf1_{x\ne z}+\mathbf1_{y\ne5-z}$. Then $du$ is the exact number of disagreements. For any supplied integer weight vector $w$,

$$
 10^8du\ \ge\ wb-512\max_j((wM)_j-10^8d_j).
$$

The verifier distance5.py uses distance5.json and the base graph files. It takes the maximum certified lower bound for each profile and then the minimum over profiles.

| $r$ | Lower numerator at scale $10^8$ | Integer lower bound |
|---:|---:|---:|
| 0 | 23892304716 | 239 |
| 1 | 21602732727 | 217 |
| 2 | 23548111386 | 236 |
| 3 | 22439897093 | 225 |
| 4 | 19629146507 | 197 |
| 5 | 17667364781 | 177 |

Exchanging the factors, when needed to orient the graph search, replaces $A$ and $Y$ by their complements. This preserves $r$ as well as the number of disagreements.
