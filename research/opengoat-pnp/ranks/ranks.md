# A divisibility argument for every even first degree

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

**Setting.** Take $a+b$ coordinates and an integer exponent $0\le h(S)\le |S|$ on each subset. The multilinear degrees of $F=2^h$ and $G=2^{|S|-h}$ are at most $a,b$. Call a coordinate red if its singleton has exponent one, and blue otherwise. Write $A,B$ for these classes, $r(S)=|S\cap A|$.

**Hypothesis throughout.** The first cap $a\ge 2$ is even. Assume $h(S)=r(S)$ whenever $|S|<a$.

**Theorem.** For arbitrary $b\ge 0$ we have $|A|=a$ and
$$
 h(S)\equiv r(S)\pmod 6 \qquad (2r(S)\ne a).
$$
If $a\equiv2\pmod4$ this holds on every input. In that case for $a\le 62$ the equality $h(S)=r(S)$ holds over the integers on every input. In particular the small-input test now covers $34,38,42,46,50,54,58,62$ without a bound on $b$.

The result about residues has no upper bound on $a$. The last step to integer equality uses a separate lemma with a size bound. This argument does not classify tables with errors on the small inputs.

## Setup

For [degree two](../general/direct.md) and [degree four](../quartic/) the unconditional classification already gives the full result. Assume $a\ge6$ below. Use the [reduction for even caps](../higher/evenmore.md#reduction-to-the-lower-red-counts). Its argument for $|A|=a$ works for every even $a$. For clarity, the [interpolation](../higher/powers.md#1-interpolation) gives $p=|A|\le a$ and
$$
 F(S)-F(S^c)\equiv 2^{r(S)}-2^{a-r(S)}\pmod {63}.
$$
If $p<a$ there must be a blue $a$-set with discrepancy nonzero modulo 63. A nonzero difference of powers of two among $1,2,4,8,16,32$ determines its ordered pair modulo 63, so this requires $6\mid a$. If $p>0$, add a red point to the blue set. The new discrepancy and those on all blue deletions are zero modulo 63 by that same uniqueness. Homogeneity forces the original discrepancy to be zero as well. If $p=0$, the [intersecting-family argument](../higher/powers.md#2-the-case-of-no-red-vertices) gives value one on the complement of every exceptional $a$-set, again impossible.

Hence $p=a$. Put $D=F-2^r$. We use
$$
 D(S)=\sum_{K\subseteq S,\ |K|=a}d_K,\qquad
 D(S)\equiv D(S^c)\pmod {63}.
$$
The first identity is exact by the low input hypothesis. On a row with red set $R$, write $k=|R|$ and $g_k=a-2k$. The whole row vanishes modulo 63 for $3\nmid g_k$, by the uniqueness of differences. Here and below a vanishing row means $D(R\cup Y)=0$ in the stated ring for every blue $Y$.

## Counting operators on red subsets

For an array $z$ on red $k$-sets, let $U_j z$ on $(k+j)$-sets sum entries **inside** the set. Let $L_j z$ on $(k-j)$-sets sum entries **containing** the set. Take the identity for $j=0$ and zero for a missing rank. At $k<a/2$ we use
$$
 U_j U_l=\binom{j+l}j U_{j+l},\qquad
 L_s U_s z=\sum_{q=0}^s\binom{g_k}{s-q}U_q L_q z.       \tag{1}
$$
The first counts intermediate sets. For two $k$-sets differing by $d$ exchanges, the left side of the second identity has entry $\binom{a-k-d}{s-d}$. On the right it is $\sum_q\binom{g_k}{s-q}\binom{k-d}{q-d}$, the same integer by choosing $s-d$ points from two disjoint sets.

Fix $J\subseteq B$ of size $a-k$ and set $z(I)=d_{I\cup J}$ for $|I|=k$. For $|P|\le k$ write
$$
 w(P)=\sum_{I\cap P=\varnothing}z(I)=(U_{a-k-|P|}z)(A\setminus P).
$$
This is the coefficient of the blue monomial $x_J$ in the row at $A\setminus P$. If the row at $P$ vanishes, then $w(P)=0$ by complementation. With $w_l$ denoting its array on $l$-sets, inclusion-exclusion gives
$$
 L_q z=\sum_{l=0}^{k-q}(-1)^l U_{k-q-l} w_l,\qquad
 U_q L_q z=\sum_{l=0}^{k-q}(-1)^l\binom{k-l}q U_{k-l}w_l.     \tag{2}
$$
Indeed summing $(-1)^{|P|}w(P)$ over $P$ inside a fixed set counts just the entries containing it. These identities need no division in the coefficient ring.

## First remove residues modulo seven

Suppose some coefficient below the middle survives modulo seven, and choose its least red rank $k$. All earlier rows vanish in that ring. Thus $L_q z=0$ for $q>0$ by (2). Write $s=7^{v_7(g_k)}$, where $v_p$ counts factors of $p$. Then $s\le g_k$ and $3\nmid s$. The row at rank $k+s$ vanishes since $3\mid g_k$ but $3\nmid g_k-2s$. Its coefficient at $J$ gives $U_s z=0$. Now (1) gives $\binom{g_k}s z=0$. The scalar is a unit modulo seven, a contradiction.

For the arithmetic here and below, if $p^e\mid n$ and $1\le q\le p^e$, then
$$
 v_p\binom nq=v_p(n)-v_p(q).
$$
In $\binom nq=(n/q)\prod_{j=1}^{q-1}(n-j)/j$ every ratio in the product has valuation zero.

All rows below the middle therefore vanish modulo seven. On such a row the possible residues of $2^{-k}D$ modulo 63 are just **zero and seven**, since the full list is $0,1,3,7,15,31$. In particular, vanishing modulo three now implies vanishing modulo 63 there.

## Iterating powers of three

Let $t=3^e$, $e\ge1$, and $s=t/3$. We prove the following two properties for every such $t$.

1. Every row below the middle vanishes modulo 63 unless $t\mid g_k$.
2. For each $k$ below the middle with $t\mid g_k$, and each blue $J$ of size $a-k$, we have $U_s z=0$ modulo nine.

For $t=3$ the first is already known. The second holds since the row at $k+1$ vanishes by $3\nmid g_k-2$, so its coefficient at $J$ vanishes.

**From $t$ to $3t$, first property.** Work in increasing order of $k<a/2$. It suffices to remove the case $v_3(g_k)=e$. The previously treated rows can be nonzero only at ranks $l<k$ with $3t\mid g_l$. We first prove that every coefficient $z$ at rank $k$ vanishes modulo nine.

For $1\le q\le s$ use (2). For a surviving term put $d=k-l$, so $t\mid d$ and $3t\nmid d$ because $2d=g_l-g_k$. Thus
$$
 v_3\binom dq=e-v_3(q)\ge1,\qquad v_3(g_k+d)=e,
$$
the latter because $g_k+d=g_l-d$. But $w_l$ is the complementary array of $U_{g_k+d}z$. Applying $U_{g_k+d-s}$ to $U_s z=0$ modulo nine shows
$$
 \binom{g_k+d}s w_l=0\pmod9.
$$
This binomial has valuation one, so $w_l$ is divisible by three. Each term on the right of (2) is therefore zero modulo nine. For $q>k$ the operator already vanishes. Equation (1) now gives $\binom{g_k}s z=0$ modulo nine. Again the scalar has valuation one. Hence $z=0$ modulo three and therefore modulo 63 by the two-residue restriction.

We must also remove the **whole row**, including contributions from earlier ranks. For an earlier surviving rank $l$ and any fixed blue monomial there, denote its coefficient array by $z_l$. Its contribution on red $k$-sets is $U_d z_l$. By the second property at $t$,
$$
 \binom ds U_d z_l=U_{d-s}U_s z_l=0\pmod9.
$$
The scalar has valuation one, so this contribution is zero modulo three. The entire row vanishes modulo three, hence modulo 63. This completes the increasing-rank argument.

**From $t$ to $3t$, second property.** If $3t\mid g_k$ and $k<a/2$, then $g_k\ge6t$ since it is even. Thus $k+t$ is below the middle, and $3t\nmid g_k-2t$. Its row vanishes by the first property just established. Taking the coefficient at $J$ gives $U_t z=0$, as required.

Every positive gap eventually fails divisibility. This removes all rows below the middle modulo 63, and complementation removes all rows above it.

## The middle rank

Let $m=a/2$. If $m$ is odd, the coefficient at a blue $m$-set $J$ in a red $m$-row $I$ is the negative modulo 63 of the coefficient at the same $J$ on the complementary red row. Indeed these rows have blue degree at most $m$ modulo 63 since all smaller red ranks vanish. Complementing blue bits multiplies their degree-$m$ coefficients by $(-1)^m$. After normalizing by $2^m$, the two representatives in $0,1,3,7,15,31$ must sum to a multiple of 63. Their sum is at most 62, so both vanish.

Thus for odd $m$ the full table agrees modulo 63. The multiplicative order of two modulo 63 is six. For $a\le62$, the [integer recovery lemma](../higher/lift.md) now gives the fixed split. For even $m$ the proof leaves the middle rank to be studied separately.

The [arithmetic check](ranks.py) illustrates the identities and the valuation steps. The argument for arbitrary degree is the induction above.
