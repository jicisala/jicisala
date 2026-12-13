# Four further even caps from two incidence identities

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

**Theorem.** Let $a\in\{18,22,26,30\}$ and $b\ge0$. On the subsets of an $(a+b)$-element set $X$ take integers $0\le h(S)\le |S|$ such that $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear degrees at most $a$ and $b$ respectively. Let $A$ consist of the vertices of singleton exponent one and put $B=X\setminus A$. If $h(S)=|S\cap A|$ for every $|S|<a$, then $|A|=a$ and the equality holds for all $S$.

## Reduction to the lower red counts

Write $i(S)=|S\cap A|$ and $p=|A|$. The argument of [Section 1 of the small-input theorem](powers.md) applies without change. In particular $p\le a$,
$$
D(S)=F(S)-2^{i(S)}=\sum_{K\subseteq S,\ |K|=a}d_K,\qquad
F(S)-F(S^c)\equiv 2^{i(S)}-2^{a-i(S)}\pmod{63}.
$$
If $p<a$, some blue $a$-set $K$ has $d_K\not\equiv0$ modulo 63.

For $p=0$ this is impossible by the intersecting-family argument of [Section 2](powers.md). Indeed $a$ must be divisible by three and hence by six. Every $a$-set with $d_K\ne0$ intersects all others of that kind, giving $F(K^c)=1$ and then $d_K\equiv0$. For $0<p<a$, a nonzero residue of $D(S)$ requires $a-2i(S)\equiv0\pmod6$ by the uniqueness of nonzero differences in [Section 4](powers.md). Thus a blue $a$-set of nonzero residue forces $6\mid a$. Adjoining a red vertex makes the discrepancy zero modulo 63, as does each subsequent blue deletion. The displayed sum then forces the original discrepancy to be zero as well.

Hence $p=a$ and $D(S^c)\equiv D(S)$ modulo 63. All remaining calculations through the middle rank are modulo 63.

## Counting neighbors twice

Suppose some coefficient is nonzero below the middle red count. Let $i<a/2$ be the least such count. Then $6\mid a-2i$. Fix a blue $(a-i)$-set $J$ supporting such a coefficient and write
$$
 z_I=2^{-i}d_{I\cup J}\in\{0,1,3,7,15,31\}
 \qquad (I\subseteq A,\ |I|=i).
$$
For each red $(i+1)$-set $U$,
$$
 \sum_{I\subset U,\ |I|=i} z_I=0. \tag{1}
$$
Indeed $D(U\cup J)$ and the discrepancies on all its blue deletions vanish because the red count $i+1$ is no longer ambiguous. This already excludes $i=0$.

For each red $(i-1)$-set $W$ we also have
$$
 \sum_{I\supset W,\ |I|=i} z_I=0. \tag{2}
$$
For every $L\subseteq W$ the row with red set $L$ vanishes by minimality. By complementation the row with red set $A\setminus L$ vanishes too. In the latter row the coefficient of the blue monomial indexed by $J$ is $2^i\sum_{I\cap L=\varnothing}z_I$ by homogeneity. Inclusion-exclusion over $L\subseteq W$ gives (2).

Fix an $i$-set $I$. Sum (1) over the $(i+1)$-sets containing $I$, then subtract the sum of (2) over the $(i-1)$-sets inside $I$. Each other $i$-set differing from $I$ by one exchange occurs once on each side. The coefficient of $z_I$ gives
$$
 (a-2i)z_I=0.
$$
Here $a-2i$ is a positive multiple of six at most 30. In the displayed residue list the only possible nonzero value is seven, and it requires $a-2i=18$. Indeed residues coprime to 63 would require a multiple of 63 and those of greatest common divisor three a multiple of 21, both impossible in this range. Thus $i\le6$. The sum in (1), using the ordinary representatives zero and seven, is at most $7(i+1)\le49$. It must vanish as an integer, contradicting the choice of $J$.

## Completion

All lower red counts now give zero discrepancy. The higher ones do too by complementation. Put $m=a/2$, which is odd for each of the four caps. For any red $m$-set $I$ and blue $m$-set $J$, compare the coefficient at $J$ in the two complementary rows. Since no lower red count survives, each row has blue degree at most $m$ and we obtain
$$
 2^{-m}d_{I\cup J}=-2^{-m}d_{(A\setminus I)\cup J}.
$$
Both normalized residues lie in the same list as before. Their ordinary representatives sum to at most 62, forcing both to be zero. Thus every $d_K$ is divisible by 63. The [integer recovery lemma](lift.md), including its initial step, applies since $p=a\le64$ and proves the theorem.
