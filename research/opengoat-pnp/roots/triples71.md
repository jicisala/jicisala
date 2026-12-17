# A third coefficient from local exchange components

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and checker. This research note has not undergone peer review or Lean verification.

**Theorem.** Under the [same small-input hypothesis](sparse71.md) at $a=83,85,87$, there is a fixed split when $b<a+19$.

It remains to treat $b=a+18$. In the notation of [the sparse-extension argument](sparse71.md), a first exceptional red rank must be $k=16,17,18$, with $m=a-k\ge66$. The case $k=17$ has $e=b-m-2k=1$ and is already covered by that argument. For $k=18$ the same binary calculation gives $Z_{18}=12$, so the three-value reduction still applies. Here $e=0$ and $N_1/N_0=k/2=9$. Since each sparse extension contributes to $N_1$, some component union has codimension $c\le9$. The polynomial test (4) there excludes these parameters, as checked below.

Take $k=16$, $e=2$, $m=67,69,71$ and $d=m-64$. Use the high and low labels and the active-set counts of Sections 1–3 of [the preceding note](sparse71.md). We have $b=m+34$. The active-set polynomial $A_B(x)$ has degree at most 18 and is divisible by $(1+x/2)^{16}$. Thus
$$
                       [x^3]\,A_B(x)(1+x/2)^{-16}=0.        \tag{1}
$$
The previous polynomial test (4) excludes any high subset of codimension at most 12. We prove that at least one such subset exists.

## Local weights

On $Y$ of size $m$ through $m+3$, take the blocks inside $Y$ and join those differing by one exchange. We assign an integer weight to each local component so that their sum equals the activity indicator $E(Y)$. A component's weight will depend only on its blocks and the blocks inside their union. Thus when a larger set gives exactly the same local component its weight stays unchanged. Each weight is congruent to the number of blocks in that component modulo 65.

A singleton component has weight one. A component spanning $m+1$ points consists of 65 or 66 blocks by the block-count rule on its union. Its weight is zero or one respectively. These rules suffice up to size $m+1$.

At size $m+2$ represent blocks by their omitted edges as in [Section 4](sparse71.md#4-a-block-with-few-sparse-extensions). Components are edge components under sharing a vertex. In a low set there is at most one vertex of degree at least 65, called a high vertex. Its star and any isolated edge have the weights just prescribed. The graph count in that section proves the required sum rule. In a high set there are at least 66 high vertices, each of degree 65 or 66. Their induced graph is connected since each misses at most $d\le7$ neighbors. All edges incident to these vertices are therefore one component, spanning $Y$ in the original blocks, with at least $\binom{66}2$ blocks. Call it the main component. The remaining edges are isolated, say $r_Y$ of them, with $r_Y\le\lfloor d/2\rfloor$. Assign the main component weight $E(Y)-r_Y$.

We need one feature of a negative main weight. Let $p$ count high vertices of degree 66 and $l$ count low vertices of degree one. Summing degrees gives $p+l\equiv2E(Y)$ modulo 65. If $r_Y>E(Y)$, then $l\ge2r_Y>2E(Y)$, so $p\ge65-d$. Each of these $p$ vertices gives a weight-one component on $m+1$ points belonging to the same global exchange component.

## Omitted triples

For $|T|=s=m+3$, draw a triple for each omitted triple of a block. Components now use adjacency by sharing a pair. Call a pair large if it lies in 65 or 66 triples. All other pairs lie in at most one triple, by applying the block-count rule after deleting that pair. Form the graph of large pairs. A vertex $x$ is high when $T\setminus\{x\}$ is high. Its degree in this graph is then at least $s-1-d$, and a low vertex has degree at most one. The link at $x$, whose edges are the pairs making triples with $x$, is the omitted-edge graph on $T\setminus\{x\}$.

All triples through a large pair form a star connected by exchanges. Two large pairs sharing a vertex have their stars in the same component whenever that vertex is high, by connectivity in its link. A large pair between two low vertices gives a separate star since neither endpoint has another large pair. A triple with no large pair is isolated.

First suppose $T$ is low, with at most one high vertex. There is at most one large pair joining two low vertices. Otherwise take two such pairs, necessarily disjoint, and choose a common third point forming a triple with each, possible since each has at least 65 choices on at most 74 points. This third point can be chosen low. In its link both edges would be isolated since their four endpoints have no other large neighbor. A low link cannot have two isolated edges by the size-$m+2$ count.

If there is a high vertex $x$, all stars at it comprise the main component in its link, with union $T\setminus\{x\}$ in the original blocks. Their component keeps its previously assigned weight. The remaining components are the possible single low-pair star and isolated triples. The sum of the assigned weights lies between $-1$ and $2+\lfloor s/3\rfloor$. Indeed the isolated edges of the link at $x$ either correspond to isolated triples through $x$, canceling their subtraction from its main weight, or to the one possible low-pair star, with at most one such edge. Isolated triples avoiding $x$ are disjoint since sharing a low vertex would give two isolated edges in that link. With no high vertex the same bounds hold directly. The sum agrees with $E(T)$ modulo 65 and is therefore exactly $E(T)$.

If $T$ is high, at least 67 vertices are high and they form a connected graph of large pairs. The stars incident to them give one main component. Its blocks span $T$ since the main components in two distinct high links already have unions $T\setminus\{x\}$ and $T\setminus\{y\}$. It contains at least $67\binom{66}2/3=\binom{67}3$ blocks, by counting the blocks of high links with multiplicity at most three. Assign it weight $E(T)-R_T$ where $R_T$ is the sum of the zero-one weights of the remaining components, low-pair stars and isolated triples.

Let $u=\lfloor d/2\rfloor$. Counting isolated link edges gives
$$
    3R_T\le\sum_{x\in T}r_{T\setminus\{x\}}\le su.
$$
Here $r$ counts isolated edges also in low links, where it is at most one. Each isolated triple gives three such edges. Each low-pair star gives an isolated edge in the link of each of its at least 65 third points. Also
$$
    3R_T\le s+\sum_{x\ {\rm high}}
       \max(0,r_{T\setminus\{x\}}-E(T\setminus\{x\})).
$$
This uses $r\le1+\max(0,r-E)$ in high links. Taking four fifths of the first bound and one fifth of the second bounds $R_T$ by $(4u+1)s/15$ plus one fifteenth of the displayed sum.

## Combining the weights

For a global exchange component $C$ let its high union be $H$, with $c=b-|H|$ and $v=|H|-m=34-c$. Let $a_j$ be the sum over all $(m+j)$-subsets of $H$ of the local weights belonging to $C$, for $0\le j\le3$. In particular $a_0$ is the number of blocks in $C$ and $a_1\ge0$. On any set $Y$ the local components belonging to $C$ and their weights are unchanged by replacing $Y$ by $Y\cap H$. Indeed all blocks of $C$ lie in $H$, there are no edges to other global components, and the above weights depend only on the component and the blocks inside its union. Therefore
$$
          A_B(x)\equiv\sum_C(1+x)^c\sum_{j=0}^3 a_j x^j\pmod{x^4}.       \tag{2}
$$

Let $L_2,L_3$ be the sums of absolute values of the negative local weights in $a_2,a_3$. The preceding counts show
$$
 L_2\le\frac{u(v-1)_+}{65-d}a_1,\qquad
 L_3\le\frac{(4u+1)(m+3)\binom v3}{15\binom{67}3}a_0+
                \frac{(v-2)_+}{15}L_2,
$$
where $z_+=\max(z,0)$. Each negative main weight at size $m+2$ has magnitude at most $u$ and uses at least $65-d$ weight-one stars, each available in at most $v-1$ enlargements. At size $m+3$ there are at most $\binom v3 a_0/\binom{67}3$ main components belonging to $C$, by block incidences. Each negative link weight used in their bound belongs to $C$ and occurs at most $v-2$ times.

Suppose $13\le c\le34$ for every global component. Write $B_j=[x^j] (1+x)^c(1+x/2)^{-16}$. Then
$$
 B_1=c-8,\quad B_2=\binom c2-8c+34,\quad
 B_3=\binom c3-8\binom c2+34c-102.
$$
The [integer checker](triples71.py) verifies throughout these ranges
$$
 B_3>\frac{(4u+1)(m+3)\binom v3}{15\binom{67}3},\qquad
 B_2>\left(B_1+\frac{(v-2)_+}{15}\right)\frac{u(v-1)_+}{65-d}.
$$
Each component thus contributes at least $B_3a_0+B_2a_1-B_1L_2-L_3>0$ to (1) by (2). This contradiction proves the theorem.

Run **python -B triples71.py** beside [sparse71.py](sparse71.py) and [odd87.py](odd87.py) to verify the finite arithmetic.
