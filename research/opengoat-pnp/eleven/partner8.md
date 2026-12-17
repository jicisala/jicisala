# The selected red has exactly one changed partner, outside the high pair

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and the integer checks. This research note has not undergone peer review or Lean verification.

Take the [eight-red case at caps five and six](trace8.md) with exactly three incorrect pairs. A state is the pair of exponents on an input and its complement. Write $E$ for the red pair of state $(0,7)$, and $u,b_0$ for the red and blue vertices extending it to triples of complementary exponent seven. Write $b_1,b_2$ for the other blues.

**Theorem.** Of the two changed red pairs of state $(0,1)$, exactly one contains $u$. Its other endpoint $v$ lies outside $E$. At least three even all-red triples contain $u,v$, where even refers to the first exponent. Of the five red extensions of $E$ other than $u$, four have state $(1,6)$ and one has state $(0,5)$. The unique all-red triple of state $(1,0)$ avoids $u$.

Let $k$ count even all-red triples at $u$ and $x$ count mixed triples of state $(0,1)$ at $u$. The remaining possibilities are

| $k$ | $x$ | State on $Q=E\cup\{u,b_0\}$ |
|---:|---:|---|
| 7 | 8 | $(4,7)$ |
| 9 | 6 | $(2,7)$ |
| 10 | 6 | $(4,7)$ |

In particular the seven points outside $Q$ give first exponent seven when all switched on together. Existence in the remaining cases is unresolved.

## 1. Integer tests

Use the 39 records of [the previous calculation](trace8.md). Put $d$ equal to the number of changed pairs at $u$, already known to be one or two. Each record gives $L_j'$, the odd count on triples made from $u,b_j$ and another red. It also gives the state counts $C_j$ on triples of two reds and $b_j$, and $V_j$ on $E\cup\{b_j\}$.

For every record apply the [quartet test](trace8.md#two-remaining-exclusions). Choose the two predecessor states on $u,b_0$ and an end of $E$ as a sublist $P$ of $C_0-V_0$. Both remaining predecessors of $Q$ are even. Require the number $o(P)$ of odd entries to match the predecessor residue for $Q$. Distribute $x$ into counts $x_j$ by the blue vertex. Require
$$
0\le x_j\le\min(C_j(0,1),7-L_j'),\qquad
o(P)\le L_0',\qquad
0\le x_0-P(0,1)\le5-L_0'+o(P).
$$

Use the [integer population inequalities](red8.md#integer-inequalities) throughout. The combined model retains the previous combined record with blocks $(2,1,5,1,2)$ together with $P$, the state of $Q$ and $x_0$. The full model keeps all three blue labels separate and includes all three $x_j$. For $d=2$ the resulting records have $k=x=10$, with the unique $(1,0)$ all-red triple containing $u$ and one red extension of $E$ of state $(0,5)$.

## 2. Marking a changed partner

Mark any red $v$ with $uv$ of state $(0,1)$. Treat the cases $v\in E$ and $v\notin E$ separately. For the former split $E$ into two singleton blocks. For the latter split the five unmarked reds into blocks of sizes one and four. Record the following data for triples extending $uv$.

* On the six red extensions let $p$ be the even count and $a$ the count in state $(1,0)$.
* On the three blue extensions let $c$ be the odd count and $z$ the count in state $(0,1)$.

The pair neighbor law gives $c\equiv p\bmod 3$. The surviving records have $\sum_j L'_j\le2$, so $c$ is the least nonnegative residue. The even triple $E\cup\{u\}$ occurs on $uv$ exactly when $v\in E$. Thus
$$
 [v\in E]\le p\le\min(6,k-1+[v\in E]),\qquad
 a\le\min(6-p,\text{number of all-red triples of state }(1,0)\text{ at }u).
$$
Use the model **Y** with the blues pooled, retaining the first 47 entries, $d$, the count of state $(1,4)$ through $u$ with two blues, the all-red counts at $u$ excluding $E\cup\{u\}$, $x$, $\sum_jL'_j$, the changed pair and $(p,a,c,z)$. All $d=2$ cases require
$$
 p\ge3,\qquad a=[p<6]. \tag{1}
$$

In **mark** retain the combined data of Section 1 and the changed pair, distinguishing $b_0$ from the other blues. In the inside case at $d=1$, append $(p,a,c,z)$ and two indicators recording whether the extension by $b_0$ is odd or in state $(0,1)$. These are disjoint. They cannot exceed $c,z$ respectively and the two residual counts must sum to at most two. The specified state at $b_0$ must occur in $P$, whose possible states are $(1,4),(0,1),(2,3)$. This last test, **star**, excludes the inside case at $d=1$. For $d=1$ outside, inspection after **mark** and **Y** gives the theorem.

| Test | Integer inequalities | Input | Kept |
|---|---:|---:|---:|
| Combined | 73 | 2,240 | 64 |
| Full after restoring the labels | 46 | 225 | 145 |
| Y inside | 9 | 92 | 24 |
| Mark inside | 9 | 28 | 9 |
| Star inside at $d=1$ | 3 | 12 | 0 |
| Y outside | 18 | 212 | 64 |
| Mark outside | 17 | 48 | 26 |

It remains to exclude $d=2$.

## 3. The graph at $u$

Here $k=x=10$. By the [triple inventory](fork8.md) the eleven even all-red triples have states $(2,7)$ once, $(0,5)$ once, and $(2,1)$ nine times. Label the reds $0,\ldots,7$ so that $E=\{0,1\}$, $u=2$, and $E\cup\{3\}$ is the triple of state $(0,5)$. Choose label zero on the endpoint making a triple of state $(3,6)$ with $b_1,b_2$. Put $W=\{0,1,3,4,5,6,7\}$.

Form a graph $L$ on $W$ whose ten edges extend $u$ to even all-red triples. It contains $E$. The sole even all-red triple away from $u$ is $E\cup\{3\}$. Let $p_i$ be the graph degrees. At pair $ui$ the odd blue extension count is $p_i\bmod3$, by the neighbor law and $\sum_jL'_j\le2$. The sum of these counts is two, as checked on the records.

Write $A$ for the unique $(1,0)$ triple with $u$ removed and $B$ for the two changed partners at $u$. Both are pairs in $W$ other than $E$, since at most one of the two changed pairs of state $(0,1)$ meets $E$. The pair $A$ is outside $L$. Equation (1) applies at both vertices of $B$. Write $M$ for the unique all-red triple of state $(1,6)$ avoiding at least one end of $E$. Such a triple is unique since four of the five all-red triples of this state extend $E$. It avoids $u$ by the preceding calculation.

For a pair in $W$, its even red extension count is the edge indicator of $L$ plus one if the pair lies in $E\cup\{3\}$. This gives thirteen incidences. The odd blue extension counts on pairs in $W$ sum to sixteen since there are eighteen odd triples with two reds and two contain $u$. Each count is congruent to the corresponding red count modulo three. Thus exactly one pair $J$ of zero red count gets an extra three.

For $i\in W$ let $D_i,C_i,H_i$ count respectively incident even all-red triples, odd triples with two reds, and odd triples with one red. Put $s_i=[i<4]$. Then
$$
 D_i=p_i+s_i,\qquad
 C_i=p_i+2s_i+3[i\in J]+(p_i\bmod3).
$$
Summing the neighbor law over the three mixed pairs at $i$ gives $C_i+2H_i\ge6$ and $C_i\equiv H_i\bmod3$, since each pair has at least two odd extensions and exactly two modulo three. These relations apply to $u$ too, where $C_u=2$ forces $H_u=2$. Hence $\sum_{i\in W}H_i=12-2=10$, with $H_0\ge1$.

## 4. Vertex sums

Let $x_i$ count mixed triples of state $(0,1)$ incident at $i$. Ten of the eleven such triples contain $u$, whence $x_i\le1+3-(p_i\bmod3)$ for $i\in W$. The [vertex formula](red8.md#splitting-the-counts-by-color) gives
$$
 3x_i=2(C_i+H_i-D_i)+\gamma_i+9s_i
      +18[i\in M]-3[i\in A]+15[i\in B],
$$
where $\gamma_0=-15$, $\gamma_1=-33$, $\gamma_3=-27$, and $\gamma_i=-9$ for $4\le i\le7$.

Indeed the required sum of $R=(F+F^c)/3$ is $207+195[i\in E]-15[i\in B]$. Start each of the 45 incident triples at four. For all-red triples subtract two per even one, then add 42 for $(2,7)$ and nine for $(0,5)$. Add eighteen for $(1,6)$ and subtract three for $(1,0)$. On mixed triples add two per odd one, a further eighteen for $(3,6)$, and 39 for $(0,7)$, subtracting three for $(0,1)$. The two triples of state $(3,6)$ with two reds extend $E$ by the [previous theorem](trace8.md). These contributions give the stated constants.

Loop over graphs up to permutations of labels four through seven, then $A,B,J,(H_i),M$ under the stated conditions. There are 480 graphs, 571 choices of graph with $J,(H_i)$, and 111,030 choices after including $A,B,M$. None gives every $x_i$ in its required interval. This excludes $d=2$ and completes the proof.

## Reproduction

Run `python -B partner8.py` from this directory. The [checker](partner8.py) uses [integer weights](partner8.json) found by numerical optimization. It repeats the earlier tests, verifies all inequalities using integers, and enumerates the graphs. The final counts are 67 full records, nine earlier records, and three blue allocations. These are candidates surviving necessary conditions.

