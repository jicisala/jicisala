# Testing the tails of both color counts

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof and arithmetic checks. This note has not undergone peer review or Lean verification.

Let $X=A\sqcup B$ with $1\le a=|A|\le b=|B|$ and $n=a+b$. The candidate split $A,B$ is specified in advance. If needed, determine it by the $n$ singleton tests and check the counts. Call the points of $A$ red and those of $B$ blue. Suppose $F,G$ are positive on subsets of $X$ with
$$
 FG=2^{|S|},\qquad \deg F\le a,\qquad\deg G\le b
$$
in the multilinear membership representation. We seek to certify $F(S)=2^{|S\cap A|}$ for every $S$. All arguments here work for positive real values. The second factor is then determined. The case $a>b$ follows by exchanging the factors and colors.

**Theorem.** Order the red counts $0,\ldots,a$ by increasing $\binom ai$ and the blue counts $0,\ldots,b$ by increasing $\binom bj$, breaking ties arbitrarily. Write $i_r,j_s$ for the counts in positions $r,s$, starting at zero. Check every input in the cells
$$
      (|S\cap A|,|S\cap B|)=(i_r,j_s),\qquad r+s\le b.       \tag{1}
$$
These tests suffice. They have minimum total input count among sets of complete cells determining every polynomial of total degree at most $b$ on the count grid. For unequal caps the positivity argument below can save additional tests.

For $a=b=1000$, (1) uses less than $1.48\cdot10^{-115}$ of the whole cube. For arbitrary caps, the better of (1) and testing every input of size at most $a$ uses at most $4\exp(-n/18)$ of the cube. These are sufficient conditions with an exponential number of tests. The tests in (1) include large inputs as well as small ones. For a criterion using just the smaller sizes see [the one-sided test](adaptive.md).

## 1. Two polynomials on the count grid

For $i$ red and $j$ blue points let $P(i,j),Q(i,j)$ be the respective cell averages of $F-2^i,G-2^j$. These are polynomials in $i,j$ of total degrees at most $a,b$ respectively. Indeed, the mean of a membership monomial on $u$ red and $v$ blue points is
$$
                 \frac{\binom iu\binom jv}{\binom au\binom bv}.
$$
The two baselines also have multilinear degrees $a,b$ since they are products of $1+x$ over the relevant color.

At each input let $f=F/2^i$, so $1/f=G/2^j$. On a cell,
$$
        2^{-i}P(i,j)+2^{-j}Q(i,j)
                  =\operatorname{mean}\frac{(f-1)^2}{f}\ge0. \tag{2}
$$
If both polynomials vanish there, every input in the cell is correct. If just $P$ vanishes then $Q\ge0$.

For total degree at most $b$, a basis on the grid consists of
$$
 N_{r,s}(i,j)=\prod_{u<r}(i-i_u)\prod_{v<s}(j-j_v),
 \qquad 0\le r\le a,\quad 0\le s\le b,\quad r+s\le b .
$$
Reduction by the two monic grid polynomials in $i,j$ preserves the total degree bound. The products span by their leading terms and are independent by triangular evaluation on (1), since $N_{r,s}$ vanishes at positions $(p,q)$ unless $p\ge r,q\ge s$. Thus (1) forces $P=Q=0$ everywhere. This proves the theorem by (2).

Any set of cells determining that space has a nonsingular square evaluation minor using all basis columns. A nonzero term of its determinant assigns each $N_{r,s}$ a distinct sampled cell at positions $p\ge r,q\ge s$. Its number of inputs $\binom a{i_p}\binom b{j_q}$ is at least the cost of $(i_r,j_s)$. Summing proves the stated optimality. The same argument works for degree $a$ with $r+s\le a$.

For a different choice of tests, fix each individual red subset $I$ of size $k$. One can omit **any $k$ blue sizes** on that row, testing all inputs at the other sizes. Indeed, induct on $k$. All proper red subsets already agree on the full blue cube. Hence on this row the discrepancies have blue degrees at most $a-k,b-k$, by taking the coefficient at $I$ in the red variables. Their averages on blue sizes are polynomials of these degrees with at least $b+1-k$ roots, so both vanish. Equation (2) on that row gives pointwise equality. This uses the [first-row degree observation](zeros.md#polynomial-identities-on-one-row) without any initial-size hypothesis.

## 2. A uniform bound on the fraction tested

For a count $i_r$, we have $2\min(i_r,a-i_r)\le r$ by binomial symmetry. Thus each tested input in (1) has distance at most $b/2$ from at least one of the four subsets $\varnothing,A,B,X$, using symmetric difference as distance. The fraction is bounded by
$$
 4\cdot 2^{-n}\sum_{l=0}^{\lfloor b/2\rfloor}\binom nl
     \le 4\exp(-a^2/(2n)).
$$
The last step uses the [fair-bit tail bound](adaptive.md#4-fraction-of-inputs-tested). Direct interpolation of the degree-$a$ discrepancy $F-2^i$ on all inputs of size at most $a$ costs a fraction at most $\exp(-(b-a)^2/(2n))$. As $\max(a,b-a)\ge n/3$, the better test gives the claimed uniform estimate.

## 3. A smaller interpolation and an alternating sum

Here and below write $\delta=b-a$. Interpolate only $P$ on the smaller triangle $r+s\le a$. This gives $Q\ge0$ on every cell. Put $u=\lfloor b/2\rfloor$. In addition, test all inputs of sizes in
$$
             E=\{u,u-2,u-4,\ldots\}\ \cup\
                \{u+a+1,u+a+3,\ldots\},
$$
keeping only sizes between zero and $n$. These tests suffice.

Indeed, choose $W(t)$ of degree $a-1$ with roots at the successive half-integers between $u+1$ and $u+a$, choosing the overall sign so $(-1)^t W(t)>0$ on these $a$ consecutive integers. Outside this interval the sign alternates, so its failure set is precisely $E$. Since $W(|S|)(G(S)-2^j)$ has degree below $n$, its alternating sum over the cube is zero. Grouping by cells gives
$$
           \sum_{i,j}\binom ai\binom bj (-1)^{i+j}W(i+j)Q(i,j)=0.
$$
On $E$, $Q=0$ by the added tests. All other multipliers are positive and $Q\ge0$, so this proves $Q=0$ everywhere.

For even $b$ take smaller counts first in ties on both axes. For odd $b$ do so on red and take larger counts first on blue. All the extra tests then lie in (1). Indeed on the lower tail $r+s\le2(i+j)+(b\bmod 2)\le b$. On the upper tail $r+s\le2(n-i-j)+2-(b\bmod 2)\le b$.

The number of inputs with sizes in $E$ is optimal for this sign condition alone. For even $b$ it is $\sum_{l=0}^u\binom nl$ by reflecting the upper tail. For odd $b$ it is $2\sum_{l=0}^u\binom{n-1}l$ by reflection and Pascal's identity. If any polynomial of degree at most $a-1$ in the membership bits failed to have strictly positive product with $(-1)^{|S|}$ on fewer inputs, choose a nonzero function $Z$ vanishing on those failures. For even $b$ take $Z$ from the space of degree at most $u$. For odd $b$ allow degree at most $u$ in the first $n-1$ bits with unrestricted dependence on the last bit. The dimensions are precisely the two counts above, so such a $Z$ exists by linear algebra. Its square has multilinear degree at most $b$ in either case. The product of this square with the proposed polynomial has degree below $n$, yet its alternating sum is strictly positive. This is impossible. This optimality claim counts the failures alone, excluding any cost for interpolation.

## 4. Removing rows and columns in mixed order

There is a second refinement for unequal degrees. At a step with $r$ red rows and $s$ blue columns already established as correct, choose another red row. On this row $P,Q$ have degrees at most $a-r,b-r$ in the blue count. Indeed one can divide the grid polynomials by the $r$ factors for the established rows. Each vanishes identically as a polynomial in $j$ at those rows since the degree in $j$ is at most $b$. The analogous statement for columns uses degree at most $a$ in $i$ after grid reduction.

Choose an omitted subset $U$ of the remaining blue counts. Test every other remaining cell in this row. It suffices that
$$
       |U|\le\delta+r,\qquad \text{number of parity runs in } U\le r .          \tag{3}
$$
A parity run is a maximal consecutive group of entries of the sorted list having the same parity. The empty list has zero runs. The cardinality bound first forces $P=0$ by univariate interpolation including the already established columns. Thus $Q\ge0$ in this row.

If $U$ is nonempty, take a polynomial $Z$ of degree at most $r-1$ with $(-1)^j Z(j)>0$ on $U$, using one root between successive runs and choosing its sign. The alternating binomial sum of $Z(j)Q(i,j)$ is zero since its degree is below $b$. All terms outside $U$ vanish and those in $U$ are nonnegative with strictly positive multipliers of $Q$. This proves agreement on the row. Conversely if $U$ has at least $r+1$ runs, choose one count from each of $r+1$ consecutive runs. The product of the linear factors at all other counts has degree $b-r$ and a common nonzero sign on those chosen, because consecutive chosen counts differ by an odd number. Up to sign this gives a nonnegative polynomial showing that nonnegativity and the row degree alone cannot suffice in that case.

For a new blue column the corresponding conditions on the omitted red counts are
$$
             |U|\le s,\qquad \text{number of parity runs in } U\le\max(0,s-\delta).
$$
The proof uses $P$ of degree at most $a-s$ and $Q$ of degree at most $b-s$ on $a+1$ counts. A negative degree bound means the polynomial vanishes. These rules prove the result by induction until one axis has no counts left.

The [checker](tails.py) minimizes the number of tested inputs under these rules for the given order on each axis. To minimize the cost at one step, scan remaining counts in numerical order. Retain the maximum omitted binomial weight for each triple of omission count, number of parity runs and last parity. Keeping or omitting the next count gives all possible transitions, using a separate initial state for no omissions. Subtract the maximum allowed omitted weight from the total and multiply by the binomial weight of the row or column. For the mixed procedure take the smaller of the row cost plus the optimum at $(r+1,s)$ and the column cost plus the optimum at $(r,s+1)$, ending with zero cost on exhausting either axis. This is exact since all cells of the removed line are established whichever omissions were used.

## 5. Exact counts

These counts are numbers of individual inputs for a specified split. For the mixed and row-only procedures the two binomial orders use smaller counts first in ties. The sign method uses Section 3's tie rule and counts the union of its two sets of tests.

| $(a,b)$ | Triangle (1) | Smaller triangle and sign | Rows only (3) | Mixed steps |
|---|---:|---:|---:|---:|
| $(8,9)$ | 10,406 | 10,406 | 9,082 | 8,780 |
| $(10,10)$ | 40,288 | 40,288 | 40,288 | 40,288 |
| $(10,12)$ | 215,671 | 163,507 | 168,679 | 163,621 |
| $(12,15)$ | 4,236,382 | 2,476,822 | 3,244,821 | 3,186,466 |
| $(15,20)$ | 593,193,595 | 312,535,525 | 440,583,500 | 423,355,483 |

At equal caps $50,100,500,1000$ the fractions from (1) are below $5.54\cdot10^{-7}$, $8.32\cdot10^{-13}$, $1.35\cdot10^{-58}$ and $1.48\cdot10^{-115}$, respectively. Run **python -B tails.py** to reproduce the counts, check the signs and compare the omission recurrence to exhaustive subsets of short lists. Neither the triangle optimality nor the sign lower bound claims optimality among arbitrary tests of the original factorization problem.
