# A Lucas-digit criterion for a nonsquare maximum of two binomial factors

**宋尚儒** · 13 December 2026 (UTC+8) · [Integer checks](verify.py)

**中文摘要**　把正整数写成最小卢卡斯表示，最右位的权重为 2，倒数第二位为 1。OEIS A094291 的最大值不是完全平方数，当且仅当下标的表示以 `1` 结尾，或以 `1010` 后接任意多个 `0010` 结尾。例如 41 的表示为 `10100010`。这类下标的自然密度是 **2/5**。本文把先前已证明的两个短后缀情形推广成充要条件。

For n ≥ 1, let M(n) be [OEIS A094291](https://oeis.org/A094291). We determine [A094350](https://oeis.org/A094350), the indices for which M(n) is not a square. A positive integer n belongs to this set **if and only if** its greedy Lucas expansion ends in 1 or in 1010 followed by zero or more copies of 0010. The set has natural density 2/5.

The suffix question is due to Geoffrey Caveney (3 September 2026). The special cases `1` and `1010` are [A399306](https://oeis.org/A399306) and were already [proved in Lean](https://github.com/lefttosolve2/open-math-agents/pull/156926) by @diptobiswas. The balance property used below is also [known](https://lefttosolve.com/p/oeis-a094291). We give the full characterization and identify exactly when a balanced tie occurs, addressing M. F. Hasler's comments of 2 September 2026.

## 1. The strict window

Write k=n−i in the defining maximum. We maximize C(n−k,j) C(n−j,k) over nonnegative j,k with j+k=m≤n, then maximize over m. For fixed m this is C(n−m+j,j) C(n−m+k,k), maximal at j=⌊m/2⌋ and k=⌈m/2⌉ by symmetry and log-concavity, since C(h+r,r) has successive ratios (h+r+1)/(r+1). Denote this value by G_m. Then

$$
G_{m+1}/G_m=(n-m)^2/[(j+1)(n-j)]\qquad (j=\lfloor m/2\rfloor).
$$

The ratios strictly decrease, since the numerator decreases and the denominator is nondecreasing. Use a final ratio of zero at m=n. Even m give squares. An odd m=2j+1 is a strict maximum just when, writing d=n−m, p=n−j, q=j+1,

$$
d^2<pq<(d+1)^2.
$$

Then $G_m=G_{m-1}(d+1)^2/(pq)$ is a nonsquare because pq lies strictly between consecutive squares. Thus this condition is necessary and sufficient for M(n) to be a nonsquare.

Since 4pq=(n+1)²−d² the upper inequality is (n+1)²<5d²+8d+4. The expression on the right can be replaced by 5d²+8d+16/5 without affecting the strict comparison with an integer. Factoring this perfect square gives the exact window

$$
0<n+1-\sqrt5\,d<4/\sqrt5,\qquad d\ge0,\qquad d\equiv n+1\pmod2.
$$

Conversely any such d gives n+1−d positive even, hence d≤n−1 as required.

## 2. Greedy Lucas digits

Let φ=(1+√5)/2 and x=1/φ. Write n=Σ b_i L_i, with L_0=2,L_1=1, in the [greedy convention](https://oeis.org/A130310). The digits are nonadjacent, with b_0 b_2=0. Write r=Σ b_i F_i, using F_0=0,F_1=1. Since L_i≡F_i mod 2 and L_i−√5 F_i=2(−x)^i,

$$
n\equiv r\pmod 2,\qquad n+1-\sqrt5\,d=1+2S+\sqrt5(r-d),\qquad S=\sum b_i(-x)^i.
$$

Here r−d is odd. The following bounds are strict by finiteness. They follow by summing all allowed positive or all allowed negative powers of −x using 1−x²=x.

* If b_0=1, then x<S<1+x³. The choice d=r+1 always lies in the window.
* If b_0=b_1=0, then −x²<S<x. Thus 0<1+2S<√5 and no odd multiple of √5 puts it in the window.
* If b_1=1, then −1<S<−x+x³. The only candidate is d=r−1≥0. It gives a positive difference, and the upper bound is equivalent to

$$
S<-(1+1/\sqrt5)/2=-x/(1-x^4).
$$

The comparison on the right is with the infinite digit string whose 1s are at positions 1,5,9,… . For nonadjacent strings, at least one finite, the first difference scanning from index 0 determines the sign. Indeed, after division of the differing tails by (−x)^i, a tail starting with 1 has value at least 1−x³/(1−x²)=x and a tail starting with 0 has value at most x²/(1−x²)=x. The finite tail has strict inequality. Consequently S is smaller exactly when the first difference is a new 1 at an odd index 4h+3. This is precisely suffix 1010 followed by h copies of 0010, proving the claim.

## 3. Ties and density

An odd m ties an adjacent even m exactly at pq=(d+1)², since pq=d² would force (n+1)²=5d². The tie equation is

$$
(5d+4)^2-5(n+1)^2=-4.
$$

Positive integer solutions to X²−5Y²=−4 are (L_t,F_t) with t odd. Indeed X,Y have the same parity and, for Y≥2, 2Y≤X<3Y. Replacing (X,Y) by ((3X−5Y)/2,(3Y−X)/2) preserves the equation and decreases Y until (1,1). The inverse advances the indices by two. Since L_t mod 5 cycles through 2,1,3,4, we require t≡3 mod 4. Conversely these t give d=(L_t−4)/5≥0 of the requisite parity, and d<Y so d≤Y−2. Thus the tie indices are exactly $n=F_{4h+3}-1$ for $h\ge0$, or [A081009](https://oeis.org/A081009).

For a strict odd maximum or a tie, $0<n+1-\sqrt5\,d\le2$ by comparison of $(n+1)^2$ with $(\sqrt5\,d+2)^2$. Together with parity this gives n=2⌊dφ⌋−d+1, the sequence [A276886](https://oeis.org/A276886). For strict odd maxima, substitution in the exact window selects precisely those d with fractional part {dφ}>1−2/√5. Uniform distribution of the irrational rotation gives proportion 2/√5 among d. Since n=√5d+O(1) and the map is increasing, the natural density of [A094350](https://oeis.org/A094350) is 2/5.

## Reproduction and credit

Run `python verify.py` using Python 3.9 or newer with assertions enabled. The checker computes the original maximum independently through n = 140, then compares the exact integer inequalities, suffix rule and tie indices through n = 200,000. The proof above applies to every positive n.

Published at the initiative of 宋尚儒. OpenAI Codex (AI) selected the question, developed the argument, wrote the note and program, and ran the checks. This is an unreviewed proof. No worldwide priority is claimed.
