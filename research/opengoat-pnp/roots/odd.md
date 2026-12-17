# Locating the first change at odd caps 25 through 47

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked this argument. It has not undergone peer review or Lean verification.

Use the [small-input setting](zeros.md), with $25\le a\le47$ odd and arbitrary $b\ge0$. Put $p=|A|$, the number of red singletons, and $r(S)=|S\cap A|$.

**Theorem.** We have $p=a$. If there is any discrepancy from $h(S)=r(S)$, let $i$ be the smallest number of reds in such an input. Then
$$
                         a-2i\in\{3,9\}.
$$
At this red rank $2^{h(S)-i}$ is a power of eight, allowing negative exponents. The [three-zero argument](zeros.md) rules out both possibilities when $b<a+(a-9)/2$.

At $a=25$ the [incidence obstruction](eleven25.md) additionally rules out $i=11$, and the [cubic argument](cap25.md) rules out $i=8$ as well, for arbitrary $b$.

## The number of reds

By [small-input interpolation](../higher/powers.md#1-interpolation), $p\le a$, $p\equiv a\pmod3$ and
$$
 D=F-2^r=\sum_{|K|=a}d_K x_K,\qquad
 F(S)+F(S^c)\equiv 2^{r(S)}+2^{a-r(S)}\pmod{63}.
$$
Sums of two elements of $\{1,2,4,8,16,32\}$ determine their unordered pair modulo 63. Indeed they lie between 2 and 64 and have unique two-summand binary representations including repetitions. Thus at red rank $k$ the discrepancy modulo 63 is zero or $c_k=2^{a-k}-2^k$. Call the second case a flip. As $a$ is odd these residues differ.

Suppose $p<a$. Restrict to the blue cube, put $f=F$ there, $P=f-1$, $V=1/f-1$. We have $|B|=a+b-p$. The [expansion at two](zeros.md#polynomial-identities-on-one-row) gives order at least $a-p\ge3$ for $1/f$ at $\mathbf 2$ because $G$ has degree at most $b$. In particular the first derivatives of $V$ vanish there, although $V(\mathbf 2)=-1$. Since $f$ is either $1$ or $2^a$ modulo 63, $V\equiv-2^{-a}P$ there. Thus each first derivative of $P$ vanishes modulo 63 at $\mathbf 2$ and hence at $\mathbf 1$ by homogeneity. This gives $f(B)\equiv f(B\setminus\{v\})$ modulo 63 for each blue $v$.

Every coefficient of $P$ is nonnegative by its formula at size $a$. If it is nonzero, each variable in its support drops $f(B)$ by at least $(63/64)f(B)$ on deletion, since their ratio is a power of 64. The sum of the drops is $a(f(B)-1)$, so fewer than $64a/63<a+1$ coordinates occur. Only one monomial is possible. But for $P=d x_J$ with $d>0$, $1/f=1-\frac{d}{1+d}x_J$ has nonzero first derivatives at $\mathbf 2$ in the directions of $J$. If $P=0$ then $G$ restricted to the blue cube has degree $|B|>b$, also impossible. This proves $p=a$.

## The first two residue tests

We now have $D(S^c)\equiv-D(S)$ modulo 63. If there are no flipped coefficients, the [base-64 recovery lemma](../higher/lift.md) gives equality over the integers, including on the zero-red row. Otherwise let $i$ be the least red count of a flipped coefficient. The following argument about residues does not use integer recovery.

At either modulus 63 or 7, if there is a nonzero coefficient, its least red rank $k$ satisfies $2k<a$. Indeed a set with such a coefficient has nonzero discrepancy and its complement must contain a coefficient nonzero at that modulus. Fix a blue $(a-k)$-set $J$ from such a coefficient. Write $z(I)=d_{I\cup J}$ on red $k$-sets. Let $U_t$ sum entries contained in each $(k+t)$-set and $L_t$ sum entries containing each $(k-t)$-set. We use the [incidence identities](../ranks/ranks.md#counting-operators-on-red-subsets)
$$
 L_s U_s z=\sum_{q=0}^s\binom{a-2k}{s-q}U_q L_q z,\qquad
 U_tU_s z=\binom{s+t}s U_{s+t}z.
$$
For any rank $k$ (even without minimality), $U_t z$ is the coefficient of $x_J$ on a red $(k+t)$-row by homogeneity. At a minimal rank $k$, $L_qz=0$ for $q>0$ modulo the chosen modulus. Indeed for $|P|<k$ the sum of entries disjoint from $P$ is the coefficient in the complementary red row $A\setminus P$ and vanishes by complementation. Inclusion-exclusion over subsets of a fixed $(k-q)$-set gives the assertion.

If any coefficient survives modulo seven, the least such rank $k$ has gap $g=a-2k$ a **power of seven**, including one. First $3\nmid g$ by the formula for $c_k$. Whenever $1\le s\le g$ and $3\mid g-2s$, the row at $k+s$ vanishes modulo seven, so $U_s z=0$. Thus $\binom gs$ must vanish modulo seven. But $g$ is congruent to its base-seven digit sum modulo three. If the sum is two modulo three take $s$ to be one available power of seven. If it is one modulo three and greater than one take two available powers, allowing a repetition within the digit counts. Then $3\mid g-2s$ and $\binom gs$ is a unit by expanding $(1+x)^g$ modulo seven using $(1+x)^7=1+x^7$. This proves the claim. In particular all rows of gap greater than seven vanish modulo seven for $a\le47$.

At the first flip $i$ put $g=a-2i$. If $3\nmid g$, $c_i$ is a unit modulo 63. For each fixed red $i$-set the number of flipped blue $(a-i)$-sets inside any given blue set must be zero or one modulo 63 by homogeneity. There is at most one such block. Otherwise in a minimal union of two, the complements of the blocks in the union are disjoint nonempty sets, so their number is between two and $a-i+1\le48$. If $i>0$ a unique block gives a nonzero multiple of its monomial for $V$ modulo 63 on the row. Here $V(\mathbf2)=0$ modulo 63 since all lower rows agree modulo 63, so all coefficients of $G-2^{|S\cap B|}$ with fewer than $i$ reds vanish in that ring. This is a contradiction. For $i=0$ we have $g=a>7$, contrary to the modulo-seven result since $c_0$ would be a unit.

Thus $3\mid g$. The possible nonzero residue on that row is $7\cdot2^i$ modulo 63. Equivalently the exponent relative to $i$ is zero or three modulo six.

## Excluding gaps greater than nine

Suppose $g>9$. At gap $g-2>7$ there is no flip since $c_{i+1}$ is a unit modulo seven. For a blue $(a-i)$-set witnessing a flip, let $z$ now denote the **indicator** of flipped red $i$-sets with this blue part. Since the corresponding coefficients are $7\cdot2^i z$ modulo 63,
$$
 U_1z=0,\qquad L_qz=0\quad(q>0)\pmod9 .
$$
Consequently $9\mid g$ by $L_1U_1$. A positive upper count is at least nine, so $i\ge8$ and $g\le47-16=31$. This leaves $g=27$ with $i=8,9,10$. Every positive upper count is exactly nine.

We also need $U_3 z=0$ modulo nine. Here are details because division by three in this step would lose information. Both ranks $i+1,i+2$ vanish modulo 63 since their gaps are 25 and 23. For $k=i+3$ (gap 21) take any blue $(a-k)$-set and write $z'$ for the corresponding array of **coefficients**, now working modulo nine. Rank $k+1$ has gap 19 and vanishes modulo 63, so $U_1z'=0$ modulo nine. For red $\ell$-sets $P$ let $w_\ell(P)$ sum the entries of $z'$ disjoint from $P$. For $\ell<k$ only $\ell=i$ can contribute by complementation. At $\ell=i$, $w_i$ consists of entries of $U_{24}z'$ and $24U_{24}z'=U_{23}U_1z'=0$. Thus $3w_i=0$. Inclusion-exclusion gives
$$
 U_1L_1 z'=\sum_{\ell<k}(-1)^\ell(k-\ell)U_{k-\ell}w_\ell=0\pmod9 .
$$
Now $21z'=L_1U_1z'-U_1L_1z'=0$ modulo nine. All coefficients with $k$ reds therefore vanish modulo three. Those with $i$ reds contribute zero modulo three at rank $k$ since $3U_3z=U_2U_1z=0$ modulo nine for each blue part. All other lower contributions already vanish modulo 63. The whole row at rank $k$ thus vanishes modulo three, and hence modulo 63 since $c_k$ is a unit modulo three. Taking its coefficient at the original blue part proves $U_3z=0$ modulo nine.

## The local classification on at most thirteen points

Call the $i$-sets with $z=1$ blocks. On any $(i+3)$-set containing a block, form the triples **omitted** by its blocks. The number of triples is positive and divisible by nine. Each pair lies in zero or nine triples, by the $U_1$ count. Join points whose pair occurs. Delete isolated points and write $n$ for the number left. Each vertex has degree at least ten. Its neighbors carry a 9-regular graph whose edges are pairs making a triple with that vertex. Thus its degree is even, hence ten or twelve. Also $11\le n\le13$.

* For $n=11$ there are $11\cdot10\cdot9/6=165$ triples, not divisible by nine.
* For $n=12$ the missing edges form a perfect matching. A joined pair would have just eight common neighbors, too few for nine triples.
* For $n=13$, if $q$ points have degree ten, there are $234-3q$ triples, so $3\mid q$. The missing edges form cycles among the degree-ten points. Any two such points that are joined must have the same two missing neighbors, since among the other eleven points at least nine must be common neighbors. Different cycles would contradict this rule, as would points at distance two in a cycle of length at least five. A single four-cycle violates $3\mid q$. Hence there are no missing pairs or the missing pairs are one triangle.

We must have $i=10$. In every thirteen-set with a block, **each** twelve-subset contains a block since the corresponding omitted vertex belongs to a triple. The twelve-sets are connected by exchanges, and the union of adjacent twelve-sets has size thirteen. Thus every twelve-set contains a block, and the classification holds on every thirteen-set.

Say that an eleven-set is empty if it contains no block. If $S$ is empty and $x,y$ are distinct points outside it, the missing pairs in $S\cup\{x,y\}$ include $xy$. They must be a triangle on $x,y,u$ with $u\in S$. Inside $S\cup\{x\}$ the only empty eleven-sets are then $S$ and $S-\{u\}+\{x\}$. The removed point $u$ is determined by $S,x$ alone and is the same for $S,y$. Varying $x,y$ shows that every eleven-set through $S\setminus\{u\}$ is empty. Two different such ten-element centers cannot occur inside one eleven-set, since adding an outside point would give two distinct replacements there.

Let $c$ indicate all ten-sets whose eleven-element extensions are all empty. We have $U_1z=9(1-U_1c)$ over the integers. But $U_1$ is injective over the reals at this rank. In fact $L_1$ is its transpose between the corresponding ranks and
$$
 \|U_1v\|^2=(a-20)\|v\|^2+\|L_1v\|^2 .
$$
It follows that $z+9c$ is the constant $9/11$, contradicting integrality.

This excludes gap 27. The first flip has gap three or nine and thus $i\ge8$. The [initial step and integer recovery](../higher/lift.md) now make all earlier rows exact since their blue degrees are at most 47 and the first two red ranks agree modulo 63. A flipped coefficient witnesses an actual discrepancy, so this is the first exceptional rank over the integers as claimed.
