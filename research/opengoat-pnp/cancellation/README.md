# Excluding cancellation through eleven in Boolean weight factorizations

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the arguments, software and text and ran the checks. These are unreviewed research notes for the [positive integer classification](https://opengoat.com/pnp/lemmas/og-3b3e7a6277ba) and [switch inequality](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875). The results in this directory have not been formalized in Lean.

## Results

Let $X$ have $n=a+b$ elements. Suppose that $F,G$ are positive integer functions on subsets $S$ of $X$, satisfying

$$
 F(S)G(S)=2^{|S|},\qquad \deg F\le a,\qquad \deg G\le b.
$$

Degree means degree of the unique multilinear representation in the indicators $x_i$. For each $a$-set $I$ let $c_I$ be the coefficient at $I$ in $F$, $d_I$ the coefficient at the complement of $I$ in $G$, and $p_I=c_Id_I$. Set

$$
 \mathcal C=\{I:p_I\ne0\},\qquad M=\sum_I\max(0,-p_I).
$$

Inclusion–exclusion gives integer coefficients. The coefficient of $x_X$ in the product gives $\sum p_I=1$. A **standard pair** means that $F(S)=2^{|S\cap A|}$ for one fixed $a$-set $A$, with $G$ determined by the product.

**Theorem.** Either the pair is standard or all of the following are necessary.

* $M\ge12$, equivalently $\sum_I|p_I|\ge25$.
* The affine dimension of $\mathcal C$ over $\mathbb F_2$ is at least four. If every point of its affine hull has weight $a$, that dimension is at least five.
* $\min(a,b)\ge4$ and $n\ge9$, by the [earlier results](../general/).

The first conclusion uses finite checks independent of $n$. The second has a [direct proof](low-rank.md) relying on a [divisibility bound at all powers of three](distance.md) and a [character case](rank.md). The affine hull is taken after identifying subsets with binary membership vectors. The dimension measures the number of independent binary differences between indices. It is distinct from the number of indices and the number of coordinates of the input.

Three further results are included.

* A [bound in terms of the first error](first-error.md) applies at arbitrary dimensions and degrees. If the affine hull has constant weight, a nonstandard pair needs $M\ge20$, strengthened to $M\ge189$ when the sign table is a character.
* Under homogeneity of $F$ in $1+x_i$, the [first discrepancy theorem](first-six.md) gives the standard pair for $a\le7$ or $b\le12$. The [six-vertex argument](six-hand.md) permits checking that theorem by hand.
* The [uniqueness bound](rigidity.md) shows that agreement with a standard first factor modulo $3^j$ on the entire cube suffices if $\min(a,b)<3^j$ or $\max(a,b)<4\cdot3^{j-1}$.

**Remaining gap.** The hypotheses alone have not been shown to prohibit $M\ge12$. The unrestricted classification and switch inequality remain open here. In every case classified, each coordinate affects only one factor, so the switch sum vanishes term by term. None of this settles P versus NP.

[Three follow-up findings](findings.json) report the distance argument, the cancellation bound through eleven and the shifted-homogeneity case in the public OpenGoat discussions. The additional first-error bounds are given here in full. Public posting does not constitute mathematical acceptance.

## 1. Reducing the remaining lists

The [recovery theorem](../general/recovery.md) proves that $M=0$ forces a standard pair. The [previous bound](../general/small-support.md) excludes $1\le M\le7$. We now take $8\le M\le11$.

Write $F=2^h$, $t=(-1)^h$. For the Walsh transform use the normalization $\widehat t(I)=2^{-n}\sum_{S\subseteq X}t(S)(-1)^{|I\cap S|}$. Denominators are powers of two. The earlier [common-level calculation](../general/recovery.md) gives

$$
 c_I\equiv d_I\equiv\widehat t(I)\pmod3,\qquad
 c_I+d_I\equiv2\widehat t(I)\pmod9.
$$

Consequently $p_I\equiv\widehat t(I)^2\pmod9$ by subtracting $(c_I-d_I)^2$ from $(c_I+d_I)^2$ and dividing by four. Outside level $a$ the transform vanishes modulo three. Let $\mathcal S$ be the support of $\widehat t$ modulo three, $m=|\mathcal S|$ and $d$ its affine dimension. Thus $\mathcal S$ comprises the indices with product prime to three. The distinction between $\mathcal S$ and $\mathcal C$ matters when a product is divisible by nine.

Every product is one modulo three or divisible by nine. The negative magnitudes sum to $M$ and the positive terms to $M+1$. Hence the only possible negative magnitudes are $2,5,8,9,11$ and positive products are $1,4,7,9,10$. Also $m\equiv1\pmod3$ and $m\le M+1+\lfloor M/2\rfloor\le17$. We need only $m=1,4,7,10,13,16$.

[products.py](products.py) enumerates integer partitions of both totals with those parts in nondecreasing order and applies the tests below. These counts are of multisets of products, before assigning their indices.

| $M$ | All lists | Lists needing the label checks |
|---:|---:|---:|
| 8 | 10 | 1 |
| 9 | 12 | 1 |
| 10 | 21 | 1 |
| 11 | 24 | 2 |

## 2. Spectral exclusions

As in the [small-support proof](../general/small-support.md), after multiplying $t$ by a character from the affine span, the resulting sign depends on $d$ independent parities. Thus all real Walsh coefficients outside that span are zero.

* **One point.** At most two further nonzero products, each of magnitude nine, can occur. Hence $\mathcal C$ has affine dimension at most two, covered by [low-rank.md](low-rank.md).
* **Four points.** They form an affine plane and the real coefficients are $\pm1/2$. All four products must be seven modulo nine. The only surviving list is four $-2$ and a single $+9$. At $+9$ both coefficients must be equal to $3$ or both to $-3$, which contradicts the sum congruence since the frequency is outside the plane.
* **Seven points.** The affine dimension is three. In fourths all eight Walsh numerators have common parity. Parseval forces them to be odd, with magnitude three at the missing index and one on the seven. All seven products must then be four modulo nine. No list passes.
* **Ten points.** Each candidate here contains a $+1$. The [ten-point argument](../general/small-support.md) gives dimension four and numerators in eighths of magnitude one on the ten and three on the rest of the span. All ten products must be one modulo nine. The only remaining lists have either nine $+1$ and one $-8$, or ten $+1$ and one $-9$. The $-9$ must be outside the span because its coefficients are opposite threes, whereas at a missing point inside the span the sum is congruent to $\pm6/8$ modulo nine.
* **Thirteen points.** The [finite spectral lemma](spectral.md) gives $(s,v)=(12,1)$ or $(0,1)$, where $s,v$ count squared residues one and seven modulo nine, respectively. Only the first profile occurs among our lists, and it forces dimension four. The possibilities are $(-2,-8)$ with eleven $+1$, $(-11)$ with twelve $+1$, or $(-2,-9)$ with twelve $+1$.
* **Sixteen points.** The only candidate profiles are $(11,5)$ and $(12,3)$. The [same lemma](spectral.md) excludes dimension at least six. We give the remaining argument just below.

### Sixteen points in dimensions four or five

If $d=4$, the real spectrum has denominator eight. If $d=5$, use denominator sixteen. In the latter case the numerators have the same parity since changing a character reverses sixteen signs. If odd, each of the at least eleven products with squared residue one requires a numerator congruent to $\pm16$ modulo nine, of magnitude at least seven. Their squared sum alone would exceed $256$. Thus in either dimension we can use integer numerators in eighths, with squared sum $64$.

For squared residues $1,4,7$ the minimum absolute numerators in eighths are $1,2,4$, respectively. The profile $(11,5)$ exceeds the budget. For $(12,3)$ the minimum is already $12+4+3\cdot16=64$. Thus there are exactly three numerators of magnitude four, one of magnitude two and twelve of magnitude one. Consider the nonzero difference between two indices of magnitude four. Its unordered-pair correlation must vanish over the reals since $t^2=1$. The chosen pair contributes magnitude sixteen. Among the remaining disjoint pairs the largest possible sum of magnitudes is $4\cdot2+6=14$, by pairing the largest numbers together. This contradiction finishes the sixteen-point case.

## 3. The five remaining lists

The remaining assignments must satisfy congruences on each input, as well as the common weight of the top indices. If $r(S)$ counts the deletions that reverse $t(S)$, then $h-r$ modulo three depends only on the parities determined by the common support. The [distance theorem](distance.md) proves this fact. The coefficient calculation in [ten.md](ten.md) specifies the finitely many possible residue tables in these five cases.

The [ten-frequency tests](ten.md) and [thirteen-frequency tests](thirteen.md) exclude all five lists. They use bases of **occurring** coordinate labels, allow both orientations and test necessary conditions for extensions. A rank test or a sign test controls arbitrary multiplicities of those coordinates. No bound on $n$ is imposed. This proves $M\ge12$ for any nonstandard pair.

## 4. Reproducing the checks

The scripts use Python 3.10 or later with its standard library. The spectral search uses C++17 with at least 32-bit integers. Run these commands in this directory.

~~~sh
python -B products.py
g++ -std=c++17 -O2 spectral.cpp -o spectral
./spectral
python -B ten.py
python -B nine.py
python -B trio.py
python -B eleven.py
python -B six_vertices.py
~~~

The [spectral output](spectra.txt) and [Python output](checks.txt) record the results. The last script is optional for the homogeneity theorem. It is independent of the cancellation bound.
