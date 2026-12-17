# Cap 25 with no bound on the other cap

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the mathematical argument and programs. This is a research note including a finite graph check. It has not undergone peer review or Lean verification.

**Theorem.** Let $b$ be any nonnegative integer and $|X|=25+b$. On every subset $S$ let $h(S)$ be an integer in $[0,|S|]$. Suppose $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear degrees at most $25,b$ in the membership variables. Write $A$ for the coordinates with singleton exponent one, $B=X\setminus A$, $r(S)=|S\cap A|$.

Assume $h(S)=r(S)$ on all subsets of size **at most 24**. Then $|A|=25$ and $h(S)=r(S)$ on every subset.

The result extends the [three-zero criterion](zeros.md) at $a=25$ beyond $b\le32$. It does not address a first discrepancy at input size 24 or smaller.

## 1. Why only eight reds remain

Use [the odd-cap reduction](odd.md). It proves $|A|=25$ and
$$
 D=F-2^r=\sum_{|K|=25}d_Kx_K,\qquad D(S^c)\equiv-D(S)\pmod{63}.
$$
At red rank $k$ the possible residues are zero and $c_k=2^{25-k}-2^k$. Call the second a flip. A nonsplit table must have a flipped 25-set, and the smallest number of reds in one is eight or eleven. The [incidence inequality](eleven25.md), including the [finite graph check](eleven25.cpp), excludes eleven.

Assume the first flip has eight reds. All rows with at most eight reds vanish for $D$ modulo seven since $7\mid c_8$. We first show there must be a flipped 25-set with **nine** reds.

Otherwise every row with nine reds vanishes modulo 63. To see this, on each such row the possible nonzero value $c_9$ is a unit modulo seven. All coefficients with nine reds would vanish modulo 63 by assumption, and those with fewer reds already vanish modulo seven. Thus the entire row vanishes modulo seven and so modulo 63.

Fix a blue 17-set $J$ witnessing a flip with eight reds. Call red eight-sets $I$ with $I\cup J$ flipped blocks. The coefficient of $x_J$ on a red nine-set is $c_8$ times the number of blocks inside it modulo 63. Since $\gcd(63,c_8)=7$, every nine-set contains zero or nine blocks. Starting from one block, all exchanges preserve membership. Thus every eight-set is a block. But the number of blocks containing any fixed red five-set must be divisible by nine. Indeed for each subset $W$ of those five reds the number avoiding $W$ is divisible by nine by taking the coefficient at $J$ on $A\setminus W$ and using complementation. Apply inclusion-exclusion. The actual number $\binom{20}{3}=1140$ is six modulo nine, a contradiction.

## 2. A small-degree extension from one rank

We recall two elementary facts over $\mathbb F_7$. A pair difference compares a set containing $x$ with the set obtained by exchanging $x$ for $y$. Iterated differences use disjoint pairs and a common background avoiding all pairs.

**Representation.** If all differences of order $j+1$ of a function on a rank vanish, the function is represented there by a multilinear polynomial of degree at most $j$. Here is a proof over any field. At $j=0$ this follows by exchanges. At rank $r$ on $n$ points with $r\le j$ or $n-r\le j$, use indicators of selected or omitted sets. Otherwise fix a point $p$. By induction on $n$ represent the restriction with $p$ absent and subtract its representative. The residual function is zero with $p$ absent and still has zero differences of order $j+1$ since a pair difference lowers polynomial degree. With $p$ present its differences of order $j$ vanish by adjoining a pair consisting of $p$ and an unused point, available since $n\ge r+j+1$. Apply induction with degree $j-1$ there and multiply by the bit of $p$.

**Transfer.** Suppose a polynomial of degree $d<7$ vanishes on rank $r$ with $d\le r\le n-d$. It vanishes on every rank congruent to $r$ modulo seven. To prove this, reduce all powers of membership bits using $x^2=x$. For positive $d$, the array of degree-$d$ coefficients has all order-$d$ differences zero. Indeed apply such a difference to the original polynomial with any background of size $r-d$ outside the $2d$ points. Only monomials choosing one from each pair survive. By representation, this coefficient array agrees on rank $d$ with a polynomial of degree at most $d-1$.

The array is therefore the sum over immediate predecessors of some array $p$ on $(d-1)$-sets. In fact summing any monomial of degree $l<d$ over these predecessors multiplies it by $d-l$, a unit in the field. Subtract from the original polynomial the multilinearization of
$$
 \left(\sum_v x_v-r\right)\sum_{|J|=d-1}p(J)x_J.
$$
This removes the degree-$d$ terms and does not change the values on any rank congruent to $r$. Induct down to degree zero. This proves transfer including when the destination rank is smaller than $d$.

## 3. Why a cubic is enough

Fix a blue 16-set $K$ witnessing a flip with nine reds. On the nine-sets of $A$ put $z(I)=1$ if $I\cup K$ is flipped and zero otherwise. From now on work over $\mathbb F_7$. For $U_t$ summing over subsets and $L_t$ summing over supersets $t$ ranks away,
$$
 L_tz=0\quad(1\le t\le9),\qquad U_2z=0.
$$
For the first assertion count blocks avoiding subsets of a fixed smaller set by taking coefficients at $K$ in complementary rows, just as in Section 1, using that $c_9$ is a unit modulo seven. For the second, take the same coefficient on a red eleven-set. Its row vanishes modulo seven because $7\mid c_{11}$.

Choose the greatest order $j$ of a nonzero iterated difference of $z$, allowing order zero. The resulting function on $(9-j)$-sets of $25-2j$ points is a nonzero constant by maximality and exchange connectivity. Differences commute with the two counting operators on the remaining points. With a single pair the terms using both points cancel for the superset sum, and those using neither cancel for the subset sum. Thus $U_2z=0$ gives
$$
 \binom{11-j}{2}=0\pmod7 .
$$
There is room for the upper rank since $j\le9$. This leaves $j=3,4$. The equation $L_1 z=0$ similarly gives $17-j=0$ modulo seven since $9-j>0$. Hence $j=3$. The representation fact supplies a polynomial $Q$ of degree at most three agreeing with $z$ on rank nine.

## 4. Three ranks and the complement

The multilinearization of $Q^2-Q$ has degree at most six and vanishes on rank nine. Transfer shows that $Q$ takes values zero or one also on ranks two, sixteen and twenty-three.

Write $Q_{\le2}$ for the terms of $Q$ of degree at most two. At a red sixteen-set $R$, summing $Q$ over its nine-subsets multiplies monomials of degrees $0,1,2,3$ by $\binom{16-l}{7}$, respectively $2,2,2,1$ modulo seven. On the other hand inclusion-exclusion over $A\setminus R$ and the $L_t$ identities give
$$
 Q(R)+Q_{\le2}(R)
   =\sum_{I\subseteq R,\ |I|=9}z(I)
   =(-1)^9 z(A\setminus R)
   =-Q(A\setminus R).
$$
The polynomial $Q(x)+Q(1-x)+Q_{\le2}(x)$ therefore vanishes on rank sixteen. Transfer it to rank two, where the cubic terms of $Q(x)$ vanish. We get
$$
 2Q(x)+Q(1-x)=0.
$$
Both terms before weighting are binary, so both are zero. Hence $Q_{\le2}$ vanishes on rank two and, by transfer from that rank with degree at most two, on rank sixteen. The previous equation there now gives $Q(R)+Q(A\setminus R)=0$. Both values are binary again, so both vanish. This contradicts the choice of $K$.

The two possible first ranks are exhausted. This finishes the theorem.

## Checks

Run the [graph checker](eleven25.md#4-finite-graph-inequality) and **python -B check.py** from this directory. The latter verifies the small arithmetic in this note as well as that of the earlier reductions. All rank arguments above are algebraic, with no enumeration of blue coordinates or bound on their number.
