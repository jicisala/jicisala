# A 73-input parity test for residual caps five and five

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof, program and text. This computer-assisted result has not undergone peer review or Lean verification.

Take the [two degree-five factors modulo 63](parity23.md) on ten points. Write $h$ for the exponent of the first factor and $s(S)$ for the number of doubled singletons present. We call doubled singletons red and the other points blue.

**Theorem.** After reading the ten singleton values, it suffices to check $h(S)\equiv s(S)\pmod 2$ at **27 specified pairs and 46 specified triples** to force exactly five reds and $h(S)\equiv s(S)\pmod6$ everywhere. The positions matter. Fewer than 73 errors, or 73 arbitrary checks, are not hypotheses of this result.

This gives a test for the residual table after removing complementary column pairs. The [cap-five lifting theorem](../deviations/pair5.md) then gives the integer split in the full common family. The unrestricted modular case remains open here.

## Choosing the inputs

By [reflection](../frontier/balanced.md#reflection) there are 2, 5 or 8 red points. If there are eight, interchange the factors, replacing $h$ by $|S|-h$. This preserves the parity error at each input. Write $p=2$ or $5$ for the resulting red count.

Set aside two blue points $a,b$. Number the remaining set $Y$ from 0 to 7, reds first. Within either color choose any order.

* Test every pair in $Y$ except $\{0,7\}$. This gives $28-1=27$ checks.
* Test every triple in $Y$ except the ten on the appropriate line below. This gives $56-10=46$ checks. Each word lists three point labels.

| $p$ | Triples **omitted** |
|---|---|
|2|017 145 046 137 123 136 016 012 127 167|
|5|245 145 037 017 157 126 457 156 246 237|

## Recovering the omitted entries

Let $c_i=-1$ on red and $+1$ on blue, $c_S=\prod_{i\in S}c_i$. Let $q_S$ be one for a parity error and zero otherwise. Work modulo three. The difference between $t=(-1)^h$ and $c_S$ is $c_Sq_S$. The neighbor sum of $t$ vanishes by pure Walsh level five. That of $c_S$ also vanishes since its eigenvalue is $10-2p\equiv0$. Thus at each singleton $i$ and pair $ij$,

$$
\sum_{v\ne i}c_v q_{iv}=0,\qquad
\sum_{v\notin\{i,j\}}c_v q_{ijv}=0.                 \tag{1}
$$

At the empty set and singletons the signs agree by definition.

For pair errors use the first equation on $i\in Y$, multiply by $c_i$ and sum. The two equations at $a,b$ then give

$$
q_{ab}=\sum_{\{i,j\}\subseteq Y} c_i c_j q_{ij}.
$$

Only $\{0,7\}$ could remain on the right, with coefficient $-1$. As both bits must be zero or one, both vanish. Now $q_{ai}+q_{bi}=0$ for every $i\in Y$, forcing both to vanish.

For triples apply the same argument at fixed $i\in Y$ using the second equation in (1) on all pairs through $i$. It gives

$$
q_{abi}=\sum_{\{j,k\}\subseteq Y\setminus\{i\}}c_jc_k q_{ijk}.      \tag{2}
$$

We can also sum the signs over rank three. Each level-five character sums to zero there, the cubic coefficient of $(1-z^2)^5$. For $c_S$ the corresponding coefficient of $(1-z)^p(1+z)^{10-p}$ is $K_2=8$ or $K_5=0$, where the subscript denotes $p$. Therefore $\sum_{|S|=3}c_S q_S=-K_p$. In this sum the terms with just one of $a,b$ sum to zero by (1) at pairs in $Y$, since each triple inside $Y$ is counted three times. The terms with both sum to zero by (1) at $ab$. Consequently

$$
\sum_{T\subseteq Y,\ |T|=3} c_T q_T=-K_p.                         \tag{3}
$$

The [checker](test73.py) enumerates the $2^{10}$ subsets of each line of omitted triples. Require (3) and require all eight residues in (2) to lie in $\{0,1\}$. No selection passes for $p=2$. Only the empty selection passes for $p=5$. Hence no triple inside $Y$ is wrong and all $q_{abi}$ vanish. Finally (1) at $ij$ in $Y$ gives $q_{aij}+q_{bij}=0$, forcing both bits to vanish. The [pair and triple parity theorem](parity23.md) now applies.

## Reproduction

Run **python -B test73.py** with Python 3.10 or later. The expected counts of surviving selections are zero and one, respectively. For the step from all pair and triple parities to exponent residues, run the checks in [parity23.md](parity23.md), [star55.md](star55.md) and [through3.md](through3.md) as well.
