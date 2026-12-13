# Lifting through arbitrarily many pairs at residual cap five

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the proof and checker. This research note has
not undergone peer review or formal verification.

Use either row family of the [matching argument](../uniform/matching.md).
After deleting constant columns and selecting any collection of disjoint
complementary column pairs, suppose the residual caps are $5,s$ and
the residual coordinates are $Y=A\sqcup B$, $|A|=5$, $|B|=s$.
Assume that with all removed coordinates absent the two tables split
modulo 63 as $z_A,z_B$, with $z_I(y)=2^{|I\cap y|}$.

**Theorem.** The split extends modulo 63 across all the matched pairs
and constant columns. For the full common family $\mathcal C$ it holds
over the integers.

There is no restriction on $s$ or the number of matched pairs.
This removes the fifteen local assumptions in the
[earlier lifting theorem](../frontier/lift5.md). The split on the residual cube
is still a hypothesis. In particular this proof concerns restoring
pairs, and does not classify all residual quintic tables.

## 1. A consequence of the reciprocal constraints

Suppose there is a first failure of the proposed split with a minimum
number $l$ of pairs represented by just one member. Use the notation
of the [ratio bounds](../frontier/liftrows.md). For general residual caps $r,s$,
write $J,K$ for the common factors in the two orientation formulas,
and put
$$
 U=J/z_A,\qquad V=K/z_B,\qquad UV=1.
$$
Over $\mathbb F_7$, these ratios take values in $\{1,2,4\}$. Let
$x_i$ be membership bits and put $y_i=1-x_i/2=1/(1+x_i)$ on the cube.
Write $y_I$ for a product. In the $y$-basis, (1)–(2) of the ratio
bounds show that the monomials of $U-1$ have at least $l$ more
indices in $A$ than in $B$. For $V-1$ the inequality is reversed.

**Claim.** Every monomial in either difference has total degree at
least $2l$ in these variables.

Indeed let $I$ index a monomial of $U-1$ and $J_0$ one of $V-1$.
The two signed weights $|I\cap A|-|I\cap B|$ and
$|J_0\cap A|-|J_0\cap B|$ differ by at least $2l$. Thus
$|I\mathbin{\triangle}J_0|\ge2l$. When multiplying and reducing by
$y_i^2=(3/2)y_i-1/2$, every index in the symmetric difference stays
present. Therefore $(U-1)(V-1)$ has no term of degree below $2l$.
This product equals $-(U-1)-(V-1)$, and the two summands have disjoint
monomial supports. The claim follows.

Consequently every monomial of $U-1$ has at least
$\lceil 3l/2\rceil$ indices in $A$. Since $z_A y_I$ cancels the
factors on $I\cap A$, we have
$$
 \deg_A(J-z_A)\le r-\lceil 3l/2\rceil\qquad\text{over }\mathbb F_7.
 \tag{1}
$$
The symmetric assertion holds for $K-z_B$.

## 2. The one remaining case

For $r=5$, the [sharper bound](thirds.md) $3l\le r$ leaves only $l=1$.

It remains to rule out $l=1$. Fix the pair. The proposed first
factor on that pair doubles at the unique member with $F$ singleton
equal to two. Write $S\subseteq A$, $T\subseteq B$, $p=|S|$,
$b=|T|$, $k=p+b$. On the two single choices the true first factor
modulo 63 is $J$ and $2J$, where $J=2^q$, $0\le q\le5$.
Let $d=0$ if the doubled member gives $2J$ and $d=1$ otherwise,
and put $\sigma=1-2d$. By the orientation and reflection formulas
of that earlier theorem,
$$
 q\equiv p\pmod2,\qquad q\le k\ \text{for }k\le3,\qquad
 \bar J=2^{q+5-2R}\pmod{63}.                                  \tag{2}
$$
Here $\bar J$ is the value on the complementary residual set, and
$R$ counts residual deletions changing $(-1)^{p+d}$. The exponent in
the last formula is reduced modulo six. At the origin $d=q=0$.
**No other initial state is prescribed.**

Write $z=2^p$, $\bar z=2^{5-p}$. We recall the four functions from
Section 2 of that proof, with their degree caps on the residual cube.

| Function | Total cap | Modulus |
|---|---:|---:|
| $f=J-z$ | 4 | 7 |
| $u=J-\bar J-z+\bar z$ | 3 | 7 |
| $v=\sigma(J+\bar J)-z-\bar z$ | 4 | 63 |
| $g=\sigma J-z$ | 5 | 63 |

The first cap comes from extracting both bits of the pair and the
last from subtracting the single orientations. The two middle caps
follow by cancelling the top terms under complementation.
The new bound (1) gives the additional condition
$\deg_A f\le3$. In particular it applies at $T=\varnothing$, where
the total degree cap alone gives only four.

## 3. Row test

For each fixed $T$ the 32 states $(q,d)$ on $A$ form a row.
We enumerate the possible rows at $T$ given the rows at every
proper subset of $T$. For $b=0$ there are no preceding rows.

Visit the masks $S$ in increasing binary order. For $d=0$ the
number of sign-changing deletions is
$$
 R_0=
 \sum_{i\in S}\big(1-d(S\setminus\{i\},T)\big)
 +\sum_{j\in T}d(S,T\setminus\{j\}).
$$
For $d=1$ it is $k-R_0$. Everything on the right is already known.
We try all choices in (2), obtain $\bar J$ from the deletion count,
and compute the four functions.

For any one of these functions $H$ put
$$
 L_H(S)=\sum_{D\subsetneq T}(-1)^{b-|D|+1}H(S,D).
$$
The coefficient of $x_T$ in the expansion on the $B$ bits is the
function $H(\cdot,T)-L_H$ on $A$. At $b=0$ the empty sum is zero.
If $H$ has cap $c$, the coefficient on $S$ in this function must
vanish whenever $p+b>c$. By inclusion–exclusion this fixes the
entry at $S$ modulo the indicated modulus from earlier entries.
For $f$ also require the coefficient to vanish whenever $p>3$,
using (1). This is an extra test only at $b=0$.

## 4. Passing from single coordinates to arbitrary subsets

First enumerate the initial rows up to all permutations of the
five $A$ coordinates. For each representative, the row test at
$b=1$ gives a finite list of possible singleton rows. Assign a
type to each such row. Every bit in $B$ now has a type, and many
bits may have the same type.

For $b=2,3,4,5$ test each multiset of $b$ types, **including
repetitions**. The result of the calculation is that whenever
all proper submultisets have survived, the current row has either
zero or one possible extension. Thus by induction the row on
each realizable multiset is determined by that multiset.
Permuting $B$ bits of a subset preserves every constraint. Every
proper submultiset is visited by the test, with multiplicity in
the sums in Section 3. The checker builds sorted lists by appending
one type to each surviving prefix. A multiset with any excluded
submultiset cannot occur.

The other outcome of the calculation is that at $b=3,4,5$ every
surviving extension satisfies
$$
 f(S,T)-L_f(S)=0\pmod7\qquad(S\subseteq A).
$$
Thus all cubic and quartic coefficients in the $B$ variables vanish.
Larger ones vanish by the total cap four on $f$, so $\deg_B U\le2$
modulo seven. Section 3 of the [ratio bounds](../frontier/liftrows.md), including
its [quadratic row check](../frontier/liftrows.py), now gives $U=1$ modulo seven.
Section 2 of those bounds excludes a pure sign discrepancy at residual
cap five. This contradicts the choice of a first failure.

For $\mathcal C$ the [covering-radius theorem](../uniform/cover.md)
applies just as in the earlier lifting proof. The modular split gives
a lower bound of six on the radius if an integer discrepancy persists.
Clearing constant and matched positions and complementing the five
residual positions on the first side gives an upper bound of two.
This proves the integer assertion.

## 5. Reproduction

The [checker](pair5.cpp) uses the C++17 standard library. Run, for
example, with twelve worker threads.

~~~text
g++ -O3 -std=c++17 -pthread pair5.cpp -o pair5
./pair5 12
~~~

The thread count changes only which worker handles each initial
prefix. The initial prefixes are chosen by sorting the singleton
$d$ values and selecting the least pair word under all permutations
fixing those singletons. For each pair the four possibilities are
$q=0,2$ and $d=0,1$. For a fixed prefix the program keeps the
least full state row under its stabilizer. Together these steps give
one representative per orbit. The tables of choices are generated
by (2). The single-bit search uses the same tests as the other
searches with the mask fixed at compile time.

The following counts are sums over the independent searches.
The tests at $b=0$ count initial prefixes. At $b=1$ they count
initial row representatives, and at larger $b$ they count multisets
whose proper submultisets survived. Nodes include the roots and leaves.
Empty counts tests without any extension. Retained counts initial
row orbits when $b=0$ and all surviving rows thereafter. The multiple
column records singleton tests with several results. At $b\ge2$ any
such event terminates the checker with an error. The nonlinear column
counts surviving rows with a nonzero coefficient of $x_T$ in $f$
for $b\ge2$.

~~~text
b tests nodes empty retained multiple nonlinear
0 306016 3335423364 251992 166447 0 0
1 166447 148109066127 0 180066 11498 0
2 197551 173388229 17057 180494 0 3
3 180498 10652971 4 180494 0 0
4 180494 5956302 0 180494 0 0
5 180494 5956302 0 180494 0 0
~~~
