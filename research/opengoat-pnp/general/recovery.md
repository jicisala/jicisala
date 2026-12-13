# Recovering the factors from their highest-degree coefficients

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed the arguments and program. These are unreviewed partial results for the [positive integer table problem](https://opengoat.com/pnp/lemmas/og-3b3e7a6277ba).

Let $F,G$ have complementary degree caps $a,b$ on an $n=a+b$ element set $X$ and satisfy $F(S)G(S)=2^{|S|}$ in positive integers. Write $x_I=\prod_{i\in I}x_i$. For every $a$-set $I$, let $c_I$ be the coefficient of $x_I$ in $F$, and let $d_I$ be the coefficient of $x_{X\setminus I}$ in $G$. These are integers by inclusion–exclusion. Call the pair **standard** if for some $a$-set $A$ one has $F(S)=2^{|A\cap S|}$ for all $S$.

**Theorem 1.** A pair is standard if and only if $c_I d_I\ge0$ for every $I$. In fact it is enough to have $c_I d_I\ge-1$ for every $I$.

**Theorem 2.** Fix $R\ge1$ with $2\cdot 3^{R-1}>\min(a,b)$. At each index $I$, choose to keep either $c_I$ or $d_I$, recording which one. Keeping just its residue modulo $3^R$ at each index determines the entire pair uniquely among admissible solutions.

The first theorem leaves an explicit sign condition open. The second is a uniqueness result. Arbitrary residue data need not come from any solution.

## 1. The common Walsh level

Set $k=|S|$, $H(S)=(-1)^kG(S)$ and $\chi_I(S)=(-1)^{|S\cap I|}$. In the [Walsh expansion](README.md), $F$ uses levels at most $a$ and $H$ uses levels at least $a$. At a frequency $I$ of size $a$ the respective coefficients are

$$
\widehat F(I)=(-1/2)^a c_I,\qquad
\widehat H(I)=(-1/2)^b d_I.
$$

Indeed, replacing $x_i$ by $(1-\chi_i)/2$ yields the first formula, and multiplying by $\chi_X$ complements frequencies for the second. All denominators here are powers of two.

Pointwise $FH=(-2)^k\equiv1\pmod3$ and $F$ is a unit modulo $3$. Each unit is its own inverse there. Hence $F\equiv H\pmod3$, and the common residue is supported on level $a$. Both multipliers in the display are $1$ modulo $3$, so $c_I\equiv d_I\pmod3$. In particular $c_I d_I$ cannot equal $-1$.

## 2. Lifting one digit at a time

Consider two solutions $F,H$ and $F',H'$ with matching selected data modulo $3^R$. Section 1 gives $F\equiv F'$ and $H\equiv H'$ modulo $3$. Write $\delta F=F-F'$ and $\delta H=H-H'$. If both vanish modulo $3^j$ for $1\le j<R$, then

$$
\delta H=-\frac{(-2)^k}{FF'}\,\delta F
          \equiv-\delta F\pmod{3^{j+1}},
$$

since $FF'\equiv1\pmod3$. Thus $\delta F+\delta H$ vanishes to the next precision. Below level $a$ only the first term can contribute, and above it only the second can. At level $a$, the recorded coefficient fixes one of the two terms modulo $3^R$ at each frequency, forcing the other to vanish modulo $3^{j+1}$ as well. Inverting the Walsh transform proves the induction.

The order of $2$ modulo $3^R$ is $2\cdot3^{R-1}$. Indeed its order modulo $3$ is two. Starting from $4=1+3$, cubing $1+3^j u$ with $3\nmid u$ and $j\ge1$ increases the exact power of three dividing the difference from one by one. Raising it to a power prime to three leaves that valuation unchanged by the binomial formula.

For $|S|\le\min(a,b)$ the powers $2^0,\ldots,2^{|S|}$ are therefore distinct at the final precision. The factor with smaller cap is known exactly on those layers. Inclusion–exclusion recovers all its coefficients there, and higher coefficients vanish. The product determines the other factor. This proves Theorem 2.

## 3. A sign criterion

The coefficient of $x_X$ in the multilinearization of $FG=\prod_i(1+x_i)$ is

$$
1=\sum_{|I|=a} c_I d_I.
$$

Only disjoint monomials of the full allowed degrees can cover $X$. This identity also appears in keeperxy's note in the [public task thread](https://opengoat.com/c/pnp/t/3b3e7a6277ba.json).

If every term is at least $-1$, Section 1 rules out $-1$. Integrality then forces a unique nonzero product at an index $A$, equal to $1$. Its two coefficients are both $1$ or both $-1$. At every other index at least one coefficient vanishes, so both vanish modulo three. The common residue of $F,H$ is therefore $\pm\chi_A$. Evaluating at the empty set fixes the plus sign.

Compare with the standard pair for $A$. At $A$ the two top coefficients agree with the standard values. At each other index choose the one that is zero. These selections agree exactly with the standard pair, so Theorem 2 forces equality everywhere. Conversely a standard pair has a single nonzero product, equal to one. This proves Theorem 1.

Consequently any counterexample must have at least one product at most $-2$ and a total positive contribution of at least $3$. Establishing the sign bound unconditionally would settle the positive integer classification.

## 4. The cost of cancellation

**Theorem 3.** Define

$$
M=\sum_{|I|=a}\max(0,-c_I d_I).
$$

Either the pair is standard or $M\ge6$. Equivalently, the sum of the absolute products is one or at least thirteen.

To prove this, write $F=2^h$, $t=(-1)^h$. On the common level one has the stronger congruence

$$
c_I+d_I\equiv 2\widehat t(I)\pmod9.
$$

In fact $F+H\equiv(2-3k)t\pmod9$. Since $t$ is supported on level $a$ modulo three, the level-$a$ part of $kt$ is $nt/2$ modulo three, using $2k=n-\sum_i\chi_{\{i\}}$. Meanwhile $(-1/2)^j=(1-3/2)^j\equiv1-3j/2\pmod9$. The correction terms on both sides cancel by $c_I\equiv d_I\equiv\widehat t(I)\pmod3$ and $a+b=n$.

Suppose $0<M<6$. The positive terms sum to $M+1\le6$. By Section 1, each product is congruent to one modulo three or is a multiple of nine. The possible lists are therefore

| $M$ | Negative products | Positive products |
|---:|---|---|
| 2 | $-2$ | $1,1,1$ |
| 4 | $-2,-2$ | $4,1$ or five ones |
| 5 | $-5$ | $4,1,1$ or six ones |

In particular some product equals one, and the nonzero indices are exactly the support $\mathcal S$ of $\widehat t$ modulo three. Its size is four or seven.

Identify subsets with vectors over $\mathbb F_2$. Every nonzero sum of two distinct members of $\mathcal S$ must occur at least twice among unordered pairs. Otherwise the corresponding coefficient of $t^2=1$ modulo three would be twice a product of two nonzero residues.

The affine dimension of $\mathcal S$ is at most three. Otherwise an affine change of coordinates puts $0,e_1,e_2,e_3,e_4$ into $\mathcal S$. Their ten different pair sums require at least twenty pairs, out of at most twenty-one. No additional distinct sum is possible, as that would require two more pairs. An additional point, paired with zero, would therefore have to be $e_i+e_j$ among the first four positions. Pairing it with a third basis vector gives a new sum, a contradiction. The five starting points by themselves also violate the pair count.

After multiplication by one character, $t$ modulo three now depends on at most three independent parities. This dependence holds over the integers as well, since the two possible signs remain distinct modulo three. Each real Walsh coefficient is therefore a multiple of $1/4$. Indeed it either vanishes or is an average of signs on a cube of dimension at most three, with even numerator in positive dimension.

At an index where $c_Id_I=1$ we have $c_I=d_I=\pm1$. Thus $\widehat t(I)\equiv\pm1\pmod9$. The only multiples of $1/4$ in $[-1,1]$ with either residue are $1$ and $-1$. Attaining either forces $t$ to be a signed character, contrary to the support size. This proves Theorem 3 by Section 3. An [additional argument](small-support.md) rules out six and seven as well.

## 5. Which coordinates can be removed?

Let $\mathcal C=\{I:c_Id_I\ne0\}$. If no member contains $i$, then $F$ is independent of $i$. If all members contain $i$, then $G$ is independent of $i$. The converse statements follow directly from the top coefficients.

For the first assertion, let $Y=X\setminus\{i\}$ and write subscripts $0,1$ for the restrictions at $i$. Take $a\ge1$, since otherwise $F$ is already constant. On $Y$ set

$$
P=F_1-F_0,\qquad Q=\chi_Y(G_1-2G_0).
$$

The levels of $P$ are at most $a-1$ and those of $Q$ are at least $a-1$. At level $a-1$ indexed by $J$, the two coefficients are $(-1/2)^{a-1} c_{J\cup\{i\}}$ and $-(-1/2)^b d_{J\cup\{i\}}$, because the top degree of $G_1$ and $G_0$ on $Y$ agrees. At least one is zero. Thus $P,Q$ have disjoint Walsh supports.

Modulo three $P\equiv t_1-t_0$ and $Q\equiv-t_1+t_0$. Disjointness gives $P\equiv Q\equiv0$. Moreover, with $k=|S|$ on $Y$,

$$
Q=-2(-2)^k P/(F_1F_0).
$$

The multiplier is one modulo three since $F_1\equiv F_0$. Whenever $P$ vanishes modulo $3^j$, $Q\equiv P\pmod{3^{j+1}}$. The same disjointness proves both vanish to the higher precision. Hence $P=Q=0$ exactly. Interchanging the factors complements $\mathcal C$ index by index and proves the second assertion.

A minimal counterexample under coordinate deletion must therefore have $\bigcup\mathcal C=X$ and $\bigcap\mathcal C=\varnothing$. For each coordinate some nonzero product must include it and some nonzero product must omit it.

## 6. Reproduction

[recover.py](recover.py) implements mixed reconstruction for $a\le b$. It first uses the common level modulo three. At precision $3^{j+1}$ it computes $H_* =(-2)^k/F_*$ from the current lift of the Walsh coefficients, with higher frequencies zero. The required correction to $F_*$ equals the projection of $H_*$ below level $a$, by the same linearization as in Section 2. At each boundary frequency either the given $F$ coefficient fixes the correction directly, or the given $H$ coefficient fixes it with opposite sign. Higher levels of $F$ remain zero.

The program checks the exact product, degree caps and recorded data after recovering the low layers. Running it with Python 3.10 or newer tests all $9^6$ possible data vectors for a fixed mixed selection with $n=4,a=b=2$, and also tests standard pairs under several selections in larger dimensions. The run accepted exactly the six standard pairs and also passed 384 round trips. The proof above does not depend on enumeration.
