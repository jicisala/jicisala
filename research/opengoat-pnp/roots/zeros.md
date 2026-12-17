# Three zeros of a reciprocal and a bound on the first exceptional row

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proofs and programs. These are research notes without peer review or Lean verification.

On a set of $a+b$ coordinates suppose $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear degrees at most $a,b$, with integral $0\le h(S)\le |S|$. Write $A$ for the red coordinates, defined by $h(\{v\})=1$, $B$ for the blues and $r(S)=|S\cap A|$.

**Small-input hypothesis throughout.** Assume $h(S)=r(S)$ whenever $|S|<a$. A fixed split means $|A|=a$ and $h(S)=r(S)$ everywhere.

**Theorem.** There is a fixed split in each of the following ranges.

* Odd $25\le a\le47$ and $b<a+(a-9)/2$.
* $82\le a\le406$, $a\equiv2\pmod4$ and $b<a+d$ with $d$ taken from the last applicable column of this table.

| Lower threshold for $a$ | 82 | 90 | 102 | 122 | 138 | 150 | 178 | 202 | 302 | 370 | 406 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $d$ |16|18|20|22|24|26|28|30|32|34|35|

The [subsequent cap-25 proof](cap25.md) removes the bound on $b$ for $a=25$. The odd result here covers $a=25,b\le32$ and $a=47,b\le65$. The even result covers $a=406,b\le440$. Neither part assumes agreement on complements of small inputs. The hypothesis about small inputs themselves is essential to the proof. The [odd-rank argument](odd.md) and the even valuation exclusions below also constrain examples for larger $b$.

## Polynomial identities on one row

Write $\mathbf c$ for a vector whose entries are all $c$. Polynomial extensions of functions on a cube are always the unique multilinear ones, including those of reciprocals. Congruences use dyadic rationals and odd moduli.

Suppose $|A|=a$ and take a first exceptional red set $I$, of size $i$, minimal by size among rows differing from the fixed split. We will have $i>0$. On blue subsets $Y$ put
$$
 m=a-i,\qquad f(Y)=2^{h(I\cup Y)-i},\qquad P=f-1,\qquad V=1/f-1.
$$
The difference $F-2^r$ is homogeneous of degree $a$ in the membership bits by the small-input hypothesis. All coefficients with fewer than $i$ reds vanish, so $P$ is homogeneous of degree $m$. Every monomial of $G-2^{|S\cap B|}$ also needs at least $i$ reds. Thus $2^{|Y|}V(Y)$ has degree at most $b-i$ in the blue bits. If $b<i$ this already forces equality.

Equivalently the expansion of $V$ at $\mathbf 2$ has no terms of degree below $i$. Indeed multiplication on the cube by $\prod_v(1+x_v)$ takes a term $\prod_{v\in J}(x_v-2)$ to $(-2)^{|J|}\prod_{v\notin J}(1+x_v)$. The products on the right are a basis respecting the degree filtration. More generally, if $2^{|Y|}H(Y)$ has degree at most $d$ on $N$ bits, then $H$ vanishes to order at least $N-d$ at $\mathbf 2$. For a bound solely on $G$ restricted to the blue cube this applies to $H=1/f$. Applying it to $V$ requires a degree bound on the difference from the standard blue product.

If $V\equiv cP$ with $c$ a unit modulo $M$, then for every $W\subseteq B$ of size less than $i$,
$$
 P(B\setminus W)\equiv0\pmod M.                        \tag{1}
$$
Indeed $P$ has the same order of vanishing modulo $M$ at $\mathbf 2$. Homogeneity transfers it to $\mathbf 1$ by scaling the variables. Setting the bits of $W$ to zero gives (1). Pointwise congruences suffice because multilinear inversion uses only integer additions and subtractions.

## Three zeros

Suppose now that $f(B\setminus W)=1$ exactly for every $|W|<i$. Then
$$
                         b\ge m+2i=a+i.                 \tag{2}
$$
In fact the polynomial $v(z)=V(\mathbf z)$ has degree at most $b$. It has a zero of order at least $m$ at zero by homogeneity of $P$ and agreement on smaller inputs, a zero of order at least $i$ at one by agreement after fewer than $i$ deletions, and another of order at least $i$ at two by the degree calculation. The first two statements follow by multilinear inversion at their respective corners. Also $P(\mathbf z)=z^m P(B)=0$. Thus $v(1/2)$ is the uniform average of
$$
 V+P=(f-1)^2/f
$$
on the cube. It is strictly positive because the row is exceptional. The three orders give (2). If $m=0$ the assumption $f(B)=1$ would already force equality.

For bounding the possible exponents, suppose $f$ takes integral powers of $Q>1$. At an inclusion-minimal maximizer $T$ of value $M_0>1$ all deletions are at most $M_0/Q$. Summing the monomials of $P$ after one deletion gives
$$
 m+(|T|-m)M_0=\sum_{v\in T}f(T\setminus\{v\})\le |T|M_0/Q.
$$
Consequently $|T|\le Qm/(Q-1)$ and $M_0\le2^{|T|}$. Every value is at least $2^{-i}$.

## Odd degrees

The [odd-rank proof](odd.md) gives $|A|=a$. If there is an exceptional row the least such rank $i$ satisfies $a-2i=3$ or $9$, and on each such row $f$ takes powers of eight. Moreover $f$ is either $1$ or $8$ modulo 63. Thus
$$
 V\equiv-P/8\pmod{63},\qquad V\equiv-P\pmod{49}.
$$
The second congruence follows from $V+P=P^2/f$ and $7\mid P$. By (1) every $f(B\setminus W)$ for $|W|<i$ is one modulo both moduli. Its exponent to base two must be divisible by 42, the least common multiple of the orders 6 and 21. But $m\le28$, $i\le22$ and the maximum bound for $Q=8$ makes that exponent at most 32. It is zero. Now (2) proves the odd claim.

There is a further restriction for arbitrary $b$. The maximum cannot reach 64 since then every superset of $T$ would still attain $M_0$. Indeed if $Y$ strictly contains $T$, induction and the deletion identity give
$$
 f(Y)\ge\frac{(|Y|-|T|)M_0-m}{|Y|-m}>M_0/8
$$
using $m\le28$ and $|T|-m\le4$ (the worst lower estimate is $(M_0-28)/5>M_0/8$). This contradicts $f(B)=1$. If no blue $m$-set has $f<1/8$, the coefficients of $P$ are multiples of $1/8$, so all positive values of $f$ belong to $\{1/8,1,8\}$. Then $V$ is a polynomial of degree at most two in $f$ on the cube and $\deg v\le2m$. For gap three, or gap nine with $a\ge29$, we have $2i>m$, contradicting the same three zeros. Thus a first exceptional row in either of these cases requires a blue $m$-set with $f\le1/64$.

## Even degrees congruent to two modulo four

The [even-rank theorem](../ranks/ranks.md) gives $|A|=a$ and $h\equiv r$ modulo six everywhere. The [zero-red argument](../higher/lift.md) already gives the standard row with no reds. A first exceptional row thus has $i>0$ and $f$ takes powers of 64. Therefore $V\equiv-P$ modulo $63^2$, and (1) shows that the exponent of $f(B\setminus W)$ to base two is a multiple of 378 for $|W|<i$. Indeed the order of two modulo $63^2$ is 378 by expanding $(1+63)^t$.

First we show $i\ge d$. Fix the column header $a_0\le a$ for the claimed $d$. Apply the [binary valuation test](../binary/binary.md#3-applying-the-test-to-red-rows) through rank $a_0$ with the same parameter $a_0$ in its search for witnesses. The red ground set now has size $a$, so the bounds $t+u\le a_0-2k$ still give enough points for every difference test. The fixed blue part has size $a-k$, not $a_0-k$. Only its being fixed and the homogeneity of $F-2^r$ enter the argument. All coefficients with zero reds vanish. Rank bounds start at the residue of the rank modulo six and no middle exception occurs. The [checker](check.py) verifies that $Z_1$ becomes infinite and $Z_k\ge k$ for $1\le k<d$. Thus on such a first row all degree-$m$ coefficients of $P$ are nonnegative, since a negative one would require $h(I\cup J)<i$.

For clarity, a nonzero homogeneous $P$ with these nonnegative coefficients is impossible here even if $m$ is large. Rank one is excluded outright by $Z_1$. For $i\ge2$ both $f(B)$ and its one-point deletions are powers of $2^{378}$. Each point appearing in a nonzero coefficient strictly lowers $f(B)$ on deletion, so lowers it by at least $(1-2^{-378})f(B)$. Their total drop is $m(f(B)-1)$. Thus there are fewer than $m+1$ such points since $m\le406$. There can be only one nonzero coefficient. Then $V$ is a nonzero multiple of a single monomial, contradicting $V(\mathbf 2)=0$.

Now $m\le a-d\le372$ in the table. The [integer recovery lemma](../higher/lift.md) excludes $m\le63$ by the minimal-union argument on the blue row. Thus $i\le406-64=342$. The maximum estimate with $Q=64$ gives an exponent at most $64\cdot372/63<378$. The minimum is at least $-342$. Hence every exponent after fewer than $i$ deletions is zero. Apply (2).

## Reproduction

Run **python -B check.py** with Python 3.10 or newer, retaining the adjacent binary directory. This recomputes the rank thresholds, the orders of two, the odd arithmetic ranges and the small graph count checks. It uses the standard library. The algebraic implications and graph argument are proved in the text. This calculation does not enumerate the original Boolean tables or settle the unrestricted classification.
