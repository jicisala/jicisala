# The middle layer for caps eight and twelve

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use [Sections 1–4 of the small-input theorem](powers.md). Write $a=2m$ with $m=4$ or $6$. We have $|A|=2m$, $|B|=b$, $D=F-2^i$ homogeneous in membership variables of degree $2m$ and $D(S^c)\equiv D(S)\pmod{63}$. Its coefficients vanish modulo 63 except possibly on sets containing $m$ reds. The [integer recovery lemma](lift.md) and its initial step make all coefficients with fewer than $m$ red vertices zero over the integers.

## 1. Recovering the upper rows

For each red set $I$ put $f_I(T)=F(I\cup T)/2^{|I|}$ on blue inputs $T\subseteq B$. The blue degree is at most $m$ since every nonzero term in $D$ uses at least $m$ red bits. For $|I|<m$ the function is one. For $|I|>m$ its values are powers of 64 with integral, possibly negative, exponents. Indeed the complement has fewer than $m$ reds, giving $D(I\cup T)\equiv0$ modulo 63.

**Upper-row claim.** For $|I|>m$, $f_I$ is identically one.

On any blue face of dimension $m+1$ the two parity halves have equal sums of $f_I$, by degree. Each half has $2^m\le64$ terms. Equal sums of equally many powers of 64 in this range have identical multisets. For fewer than 64 terms this is uniqueness of base-64 digits after clearing denominators. With 64 terms a carry requires that all 64 are equal. The sum then has digit sum one, forcing a carry on the other side as well. Therefore every indicator of a value of $f_I$ has degree at most $m$ by the same face test. In particular $P=1/f_I-1$ has degree at most $m$.

On the other hand, $G(I\cup T)-2^{|T|}=2^{|T|}P(T)$ has degree at most $b-m$ in blue. Every monomial of the global difference uses at least $m$ red bits since it vanishes on the lower red rows. For $b<m$ this proves the claim immediately. For $b\ge m$ average $P$ by substituting a common variable $z$ for the blue bits in its multilinear polynomial. Call this average $p(z)$. The average of $2^{|T|}P(T)$ equals
$$
 (1+z)^b p\left(\frac{2z}{1+z}\right),
$$
as follows by weighting each $T$ by $z^{|T|}(1-z)^{b-|T|}$. Expanding $p$ around 2 shows it has a zero of order at least $m$ there. Indeed its term of order $j$ contributes a constant multiple of $(1+z)^{b-j}$, and degrees above $b-m$ must vanish.

First take $|I|=m+1$. We have $P(\varnothing)=0$ by the small-input hypothesis. Thus $p$ has degree at most $m$, a root of order at least $m$ at 2 and a root at zero. It vanishes identically. Consequently on each blue rank the sum of $P$ is zero, by independence of the polynomials $z^k(1-z)^{b-k}$.

For $|T|<m-1$ we have $f_I(T)=1$. For $|T|=m-1$ an exponent increase by six is impossible since there are fewer than six blues. Hence $P(T)\ge0$ and the rank sum forces all these values to be zero. Now the indicator of $f_I\ne1$ vanishes below blue rank $m$ and has degree at most $m$ by the face argument. It is a sum of degree-$m$ monomials with coefficients zero or one. At the full blue input their sum is at most one. A unique nonzero coefficient would contradict the zero sum of $P$ on rank $m$. Thus $f_I=1$.

In particular, for any blue $m$-set $J$ and red $(m+1)$-set $U$,
$$
 \sum_{I\subset U,\ |I|=m}d_{I\cup J}=0.
$$
Indeed all blue deletions from $U\cup J$ have zero discrepancy. Summing over $(m+1)$-subsets and dividing by the common positive multiplicity shows that the middle terms contribute zero on **every** row with more than $m$ reds.

If a higher-red coefficient were nonzero, choose a minimal red set $I$ supporting such a coefficient. On that row only terms with precisely the red part $I$ now contribute. Every nonzero one divided by $2^{|I|}$ is at most $1/64-1$ since its blue part has size $2m-|I|<6$. Positivity at the full blue input permits at most one. A unique term contradicts the full blue coefficient of $G$ as in the [integer recovery lemma](lift.md), also for $I=A$. This proves the upper-row claim.

## 2. The middle rows

Fix any blue $T$. Summing the middle terms as above gives
$$
 \sum_{I\subset U,\ |I|=m} f_I(T)=m+1
 \qquad (|U|=m+1).
$$
Also $f_I(T)=f_{A\setminus I}(T)$. To prove this, form the homogeneous polynomial on the red bits of degree $m$ with coefficients $f_I(T)-1$. Its values are zero off rank $m$, by the sum identities. Complementation in red preserves its top coefficients since $m$ is even. The difference from its complement therefore has degree less than $m$ and vanishes below rank $m$, so it vanishes everywhere.

For $m=4$, the five values $16 f_I(T)$ in each identity sum to 80. Each is a power of two at most 64. None equals one since 79 has five ones in binary and cannot be a sum of four powers. Thus these values lie in $\{2,4,8,16,32,64\}$.

For $m=6$, the seven values $64 f_I(T)$ sum to 448. Each is a power of two at most 256. Neither one nor two can occur, since 447 and 446 each have more than six ones in binary. The weights $w_I=16 f_I(T)$ thus belong to $\{1,2,4,8,16,32,64\}$ and sum to 112 in each seven-set. We exclude weight one by the finite search in Section 4.

Consequently for either $m$, the values of $16 f_I(T)$ lie in the same six-element list, pairwise distinct modulo 63. Congruence with complements gives the exact equality
$$
 f_I(T)=f_{A\setminus I}(B\setminus T).
$$
Here multiplication or division by a power of two preserves congruence modulo 63.

## 3. Four roots with multiplicities

Summing the identities over all $U$ gives $\sum_I f_I(T)=\binom{2m}{m}$ where the sum ranges over all red $m$-sets. Thus
$$
 L(T)=\sum_I(1/f_I(T)-1)=\sum_I\frac{(f_I(T)-1)^2}{f_I(T)}\ge0.
$$
This function is invariant under blue complementation, and has degree at most $5m$. Indeed on six possible values the reciprocal agrees with a polynomial of degree at most five, and each argument has degree at most $m$.

The coefficient of the full red monomial of $G$, as a function of the blue bits, is $2^{|T|}L(T)$. The standard table has no red dependence and the only changed rows have $m$ reds, with positive inclusion-exclusion sign. Thus $2^{|T|}L(T)$ has degree at most $b-2m$. For $b<2m$ it vanishes identically.

Let $\ell(z)$ be the Bernoulli average of $L$ as in Section 1. Then $\deg\ell\le5m$ and $\ell(z)=\ell(1-z)$. Because $L$ vanishes below size $m$, $\ell$ has zeros of order at least $m$ at zero and one. By the weighted average argument it has a zero of order at least $2m$ at 2, and by symmetry also at $-1$.

The required total multiplicity is at least $6m$, exceeding $5m$. Therefore $\ell$ is identically zero. At $z=1/2$ this is an average of nonnegative numbers with strictly positive weights. Hence every $L(T)=0$ and every $f_I(T)=1$.

## 4. Finite check needed only at cap twelve

Suppose $w_K=1$ for a six-set $K$. Exactly 13 sorted seven-entry patterns have sum 112. Only $(1,1,2,4,8,32,64)$ contains one. In every seven-set containing $K$ there is exactly one additional six-set of weight one. The same is true for the seven extensions of any five-subset of $K$, by red complement symmetry.

Make a six-by-six array of the weights obtained by deleting one element of $K$ and inserting one outside it. Each row and column is a permutation of $(1,2,4,8,32,64)$. We can label the outside elements so that the ones are on the diagonal. Simultaneously permute the rows and columns other than the first to put the first row in increasing order. No ordering of the first column is imposed.

The [checker](middle.py) uses one choice of weight for each complementary pair of six-sets, with Boolean variables for the seven possibilities. For every seven-set it chooses one of the 13 patterns and equates each of the seven multiplicities to its count among the six-subsets. It adds the indicated normalization and two redundant implications from the list of patterns. The model is infeasible. The [second encoding](middle_full.py) keeps all 924 variables separate, imposes the equations at both ranks five and seven, and sorts the first column instead. It drops the equality between complementary weights, so its infeasibility is sufficient on its own. Both use the same CP-SAT solver. Neither is a formally verified proof certificate.

Reproduce with Python and OR-Tools 9.15.6755. Both check the return status explicitly. A timeout or unknown result is a failed check.

~~~sh
python middle.py
python middle_full.py
~~~

Each reports 13 patterns and INFEASIBLE.
