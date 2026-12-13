# Two counts of adjacent flips at cap nineteen

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

**Theorem.** In the [small-input theorem](powers.md) one can also take $a=19$, with arbitrary $b$. Agreement with the red count through size 18 suffices.

Use the notation and argument of Sections 1 and 3 there. In particular $p\le19$ and
$$
 D(S)=\sum_{K\subseteq S,\ |K|=19}d_K,\qquad
 d_K\equiv0\ \text{or}\ c_{i(K)}\pmod{63},\qquad c_j=2^{19-j}-2^j.
$$
In fact $D(S)$ modulo 63 is zero or $c_{i(S)}$ at every input. Call the second case a flip. The full-input test and the singleton count congruence leave $p=1,7,13,19$. The [deletion test](oddtypes.py) gives

| $p$ | Types surviving the descending test |
|---|---|
|1|0, 1|
|7|5, 6, 7|
|13|5 through 13|
|19|5 through 14, 17, 18, 19|

For $p=7,13$ there is no blue flip, contradicting the Walsh gap in Section 1 of the earlier proof. For $p=1$ the blue count is zero or one modulo 63 since $c_0\equiv1$. A minimal union of two flipped blue sets would contain between two and twenty flips, impossible. A single flip gives a nonzero singleton Walsh coefficient on the blue cube, also impossible.

Suppose $p=19$ and some coefficient is flipped. By $D(S^c)\equiv-D(S)$ its complement must contain another flipped set. Thus the least red count $i$ of a flipped coefficient satisfies $5\le i\le9$. Fix its blue part $J$, of size $19-i$, and let $\mathcal E$ consist of the red $i$-sets giving flips with $J$.

For every red $(i-1)$-set $W$, the number of members of $\mathcal E$ containing $W$ is divisible by
$$
 M_i=63/\gcd(63,c_i).
$$
Indeed for each $L\subseteq W$ the discrepancy is zero modulo 63 on the red row $L$ by minimality, and hence on the complementary red row $A\setminus L$. The coefficient of the blue monomial indexed by $J$ on the latter row is $c_i$ times the number of members disjoint from $L$ modulo 63. Inclusion-exclusion over $L\subseteq W$ proves the divisibility.

For $i=6,7,9$ this divisor is 63, larger than the available number $20-i$ of extensions. For $i=5,8$ it is nine, so every $(i-1)$-subset of a fixed $I\in\mathcal E$ lies in exactly nine members. Thus exactly $8i$ other members differ from $I$ by one exchange.

Adjoin any red vertex outside $I$. In the resulting $(i+1)$-set of reds and $19-i$ blues let $u,v$ count flipped red and blue deletions. We have
$$
 1\le u\le i+1,\qquad 0\le v\le19-i,\qquad
 uc_i+vc_{i+1}\equiv0\ \text{or}\ c_{i+1}\pmod{63}.
$$
For $i=5$ this forces $u=5$, and for $i=8$ it forces $u=7$ or $9$. Each new red vertex therefore yields at least four or six other members, respectively. No member at distance one exchange is counted twice, since the inserted vertex is unique. For $i=5$ this gives at least $14\cdot4=56>40$, and for $i=8$ at least $11\cdot6=66>64$. Both are impossible.

All coefficients of $D$ vanish modulo 63. Applying the [integer recovery lemma](lift.md) finishes the proof.
