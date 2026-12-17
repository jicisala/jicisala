# Odd caps 79 through 87 and the ninth lower sum

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and the arithmetic checks. This research note has not undergone peer review or Lean verification.

Use the [setting and small-input hypothesis of the preceding note](odd77.md), now with $a\in\{79,81,83,85,87\}$ and arbitrary $b\ge0$. In particular $h(S)=r(S)$ is assumed when $|S|<a$. A flip is a nonzero discrepancy modulo 63.

**Theorem.** The number of reds equals $a$. If there is any flipped coefficient, its least red rank $i$ satisfies $a-2i\in\{3,9\}$. If $k$ is the first red rank with any integer discrepancy, then
$$
 b\ge a+k,\qquad
 \text{either } a-2k\in\{3,9\}\ \text{or }\ 16\le k\le a-65.
$$
Thus for $a=79$ the previous conclusion continues unchanged, including the split for $b\le113$. For $a=81,83,85,87$ this proves the split for $b<a+16$. At those four caps the proof allows early discrepancies that vanish modulo 63.

The [degree-65 continuation](majority65.md) further excludes $k=a-65$, giving the split for $a=81$ through $b=116$.

## 1. Excluding gap 27

Apply Sections 1–3 of the [preceding note](odd77.md). The support estimate $64a/63<a+2$ still gives $|A|=a$. In the modulo-seven test for gap 49 one has $d\le19$, so $\binom{d+14}{14}$ is still a unit. If the first flipped coefficient has gap prime to three, its gap is at most seven and $a-i+1\le48<63$, again impossible.

For a first flip of gap $g>9$, the same argument gives $9\mid g$, $i\ge8$ and a nonzero indicator $z$ at a fixed blue part with
$$
 L_qz=0\quad(1\le q\le i),\qquad U_1z=U_3z=0\pmod9.
$$
The highest nonzero order $j$ of pair differences modulo three gives $d=i-j\equiv26$ modulo 27. Since $g\ge27$, now $i\le30$, leaving only $g=27$, $d=26$ and $0\le j\le4$.

By [pair-difference representation over a field](cap25.md#2-a-small-degree-extension-from-one-rank), $z$ is represented on the rank modulo three by a degree-at-most-$j$ polynomial $Q$. Lift its coefficients to integers. Then $Q^3$ represents $z$ modulo nine because $z$ takes only zero and one, and integers congruent to zero or one modulo three cube to zero or one respectively modulo nine.

Multilinearize $Q^3$ and take $j$ pair differences witnessing nonvanishing modulo three. The resulting polynomial has degree at most $2j\le8$ on 79 remaining points. Its constant is a unit modulo three and its other coefficients vanish modulo three. Indeed $Q^3$ multilinearizes to $Q$ modulo three by the characteristic-three power identity, and each difference reduces the degree by at least one. The chosen difference is nonzero on the rank.

Lower sums commute with the differences on the remaining points, since terms using both members of a pair cancel. Thus the resulting polynomial on 26-sets has ninth lower sum zero modulo nine. Evaluate that sum at any 17-set $P$. A monomial using $h$ points outside $P$ contributes its coefficient times
$$
                         \binom{62-h}{9-h}.
$$
For $h=0$ this multiplier is six modulo nine. For $1\le h\le8$ it is zero modulo nine. Consequently the constant contributes a nonzero value modulo nine and the other terms all vanish, a contradiction. This proves the modular assertion.

## 2. Earlier integer discrepancies

Suppose the first exceptional integer rank $k$ has no flipped coefficient. All coefficients up to that rank vanish modulo 63. The [initial step and recovery lemma](../higher/lift.md) give $k>0$ and $m=a-k\ge64$. On the exceptional row write $f=2^{h-k}$, $P=f-1$ and $V=1/f-1$ as functions of the blue bits. Again $P$ is homogeneous of degree $m$, $f$ takes powers of 64, and $V$ vanishes to order at least $k$ at the all-twos point. The [row identities](zeros.md#polynomial-identities-on-one-row) and $V\equiv-P$ modulo $63^2$ show that $f(B\setminus W)$ has exponent divisible by 378 for $|W|<k$. Each exponent lies between $-k$ and $64m/63$ by the [minimal maximizer estimate](zeros.md#three-zeros), so these values are all one. The [three-zero argument](zeros.md#three-zeros) gives $b\ge a+k$.

To exclude $k\le15$ we use the [binary valuation test](../binary/binary.md#3-applying-the-test-to-red-rows), including its full modulus up to 64. Put $q=(a-9)/2$. By Section 1 and complementation, the possible residues of the exponent at red rank $r$ are contained in
$$
 T_r=
 \begin{cases}
 \{r\bmod6\}&r<q\text{ or }r>a-q,\\
 \{r\bmod6,(a-r)\bmod6\}&q\le r\le a-q.
 \end{cases}
$$
Initialize the lower bounds $L_r$ on exponents and $Z_r$ on nonzero coefficient valuations at $\min T_r$, setting $Z_0$ to infinity. Run three passes. In each, apply the binary test to increase $Z_r$ only for $1\le r<q$. Here the coefficient valuations are congruent to $r$ modulo six as required. The test may use all higher ranks with $t+u\le a-2r$, since it only needs the lower bounds $L_{r+t}$. Then update each $L_r$ by rounding $\min(r,Z_0,\ldots,Z_r)$ up to the least integer having residue in $T_r$, including equality. This is valid by the homogeneous expansion of $D$ and the residue restriction. The [checker](odd87.py) gives $Z_r\ge r$ for $1\le r\le15$. A negative coefficient would have valuation less than $r$. Thus $k\le15$ would force $P$ to have nonnegative coefficients, impossible since $P(B)=0$.

## 3. Blue degree 64 with arbitrary negative powers

We also exclude $m=64$. The maximum of $f$ is at most 64. Indeed an inclusion-minimal maximizer of value $M\ge4096$ has size at most 65. Every superset still has value $M$ by the deletion identity as in [the complete family argument](../ranks/carry.md#a-complete-family-of-exceptional-sets), since $(M-64)/2>M/64$. This contradicts $f(B)=1$.

Call a blue 64-set a block when its contribution $f(J)-1$ is nonzero. A positive contribution equals 63 and a negative one lies in $(-1,-63/64]$. For a sum of two through 65 such contributions to be a possible value of $P$, it must contain exactly one positive and 64 negatives. Indeed with no positives it is below $-1$, with two or more it exceeds 63, and with one positive and at most 63 negatives it is strictly between zero and 63. In the allowed case the sum is nonpositive.

Thus every 65-set with two blocks has all 65 blocks. As in [the component proof](../ranks/carry.md#a-complete-family-of-exceptional-sets), each exchange-connected component consists of all 64-sets of a set $C$. Its propagation uses only this fullness rule. Two components would give a minimal union of blocks from distinct components with between two and 33 blocks, also excluded by the sum test. Hence there is just one component, and $|C|\ge65$ since $P(B)=0$. Every 65-set inside it has nonpositive sum. Summing these values counts each block $|C|-64$ times and gives zero, so each 65-set is balanced. The [reciprocal argument on the component](../ranks/carry.md#the-reciprocal-on-the-component) now gives $V(\mathbf2)\ne0$, a contradiction. This step permits all negative powers consistent with positivity.

## 4. If the first discrepancy is a flip

Here $k=i$ and $m=a-i\le48$. Use the [height argument](odd77.md#5-the-upper-bound-on-the-height) for powers of eight. We first justify its strict lower bound $f>2^{-42}$. The only case needing attention is $a=87$, $i=42$. If any value on this row has $h=0$, then $D$ is odd there, so some coefficient at rank 42 with a fixed blue 45-set is odd by minimality and homogeneity. Reduce that array modulo two. On ranks $42+t$ with $t=1,2$, the exponent residues are one or two. For $t=4,8,16,32$ the complementary rank is below 42, so the residues are respectively four, two, four, two. Thus the corresponding $U_t$ all vanish modulo two. By the pair-difference test (1) in [Section 2](odd77.md#2-incidence-tests), adding each successive power of two to $d=42-j$ must produce a binary carry. The size condition $t\le3+d$ holds inductively since the preceding tests give $d\ge t-1$. This forces $d\ge63$, a contradiction.

For the remaining numerical bounds in the height argument the minimal maximizer size satisfies $s\le\lfloor8m/7\rfloor\le54$ and $s-m\le6$. Propagation still works since $(512-48)/7>512/8$. A maximum at least $2^{42}$ would equal $2^{42}$ by the two congruences at $B$ and the upper bound $2^{54}$. The essential $m$-set $E$ must attain this value because $2^{39}+63\binom{54}{6}<2^{42}$. The unique lowest-valuation term of $V(\mathbf 2)$ at $E$ gives the same contradiction. Thus all values after fewer than $i$ deletions from $B$ equal one, and the three zeros again prove $b\ge a+i$.

## Checks

Run **python -B odd77.py** and **python -B odd87.py**. Both use only the Python standard library. The second checker repeats the full binary test for the five new caps and checks the numerical changes above. Neither program formalizes the proofs.
