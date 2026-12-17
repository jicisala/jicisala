# Twenty tests on five blue coordinates for caps four and six

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and software. This is an unreviewed computer-assisted result. It has not been formalized in Lean.

Let $X$ have ten coordinates. Suppose $0\le h(S)\le |S|$ is integral, $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$, and their multilinear degrees are at most four and six respectively **modulo 63**. A singleton is red if its exponent is one and blue if zero.

**Theorem.** Suppose there is a set $C$ of five blue coordinates such that $h$ vanishes on the ten pairs and ten triples in $C$. Then there are exactly four red coordinates, forming a set $A$, and
$$
 h(S)\equiv |S\cap A|\pmod6\qquad(S\subseteq X).
$$
The modular conclusion concerns residues. For example, adding six to the standard exponent on the set of all six blues preserves both residues and respects the exponent bound. No red-blue pair or red-red pair is prescribed. In particular, if all the incorrect blue pairs and triples can be hit by removing one vertex from six blue coordinates, the conclusion follows. Combined with [lifting](lift4.md) this gives an integer result for the original common-support problem after any number of matched pairs.

## Restrictions on a face

Write $m=|S|$, let $x,y$ be the representatives in $[0,5]$ of $h(S)$ and $h(X\setminus S)$ modulo six, and let $d$ count deletions changing parity. The [Walsh argument](nine.md#1-one-face-determines-all-residues) applies with ten in place of nine in the dimension and with the same first cap four. It gives
$$
 y\equiv x+4-2d\pmod6,\qquad
 \#\{i:h(S)\not\equiv h(S\triangle\{i\})\pmod2\}\equiv 1\pmod3.
$$
In particular there are one or four reds since five blues are known. Work modulo 63. The differences $R=F-F^c$ and $T=G-G^c$ have degrees at most three and five since complementation cancels the even top terms. On $C$, $R=-15$ through size three, hence everywhere by interpolation. The only possible difference of two powers among $1,2,4,8,16,32$ that is $-15$ modulo 63 is $1-16$. Thus $x=0$ on all of $C$.

The [checker](fiveblue.cpp) extends a face one mask at a time, in increasing order. For each of $F,G,R,T$ it stores the coefficient at the current mask by subtracting the sum of the coefficients at strict submasks from the corresponding entry of
$$
 (2^x,2^{m-x},2^x-2^y,2^{m-x}-2^{10-m-y}).
$$
It tries $0\le x\le\min(5,m)$ subject to any stated prescriptions, computes $y$ by reflection, requires $y\le10-m$, and tests that coefficients above the four bounds vanish modulo 63. At sizes below four the mate size bound is automatic. From size four the value of $R$ is forced, and from size five that of $F$ determines $x$ uniquely if it exists. All computations are integral. Each stored coefficient on a mask of size $m$ has magnitude at most $1024\cdot2^m$ by inclusion-exclusion. The intermediate sums are bounded by $1024\cdot3^8$.

## One more blue

Fix a sixth blue $b$. For $Y\subseteq C$, record $h(Y\cup\{b\})$ modulo six. First sort the five values at singletons $Y$, which is allowed by relabeling $C$. There are 2,560 surviving rows. Taking the lexicographically largest image under all 120 permutations of $C$ gives 267 representatives. The all-zero row gives six standard blues. For each of the other 266 representatives the checker adjoins one red, trying all choices without further symmetry restrictions.

| Number of red extensions | Number of nonstandard representatives |
| ---: | ---: |
| 0 | 264 |
| 1 | 1 |
| 16 | 1 |

If there are four reds, their four extensions for a nonstandard representative must come from the same list. At each subset of the six blues we know its value and those of all ten neighbors from the list and the blue face. The neighbor congruence fails somewhere for every multiset of four rows. This tests one choice on the one-row list and $\binom{19}4=3876$ choices on the other. Thus a nonstandard sixth blue is impossible with four reds.

## One red is impossible

A standard sixth blue cannot coexist with a seventh blue. The checker finds no extension after sorting the six new pair values. If there is just one red $u$, all four blues outside $C$ must therefore have nonstandard rows. For each such $b$ the preceding search includes its extension by $u$.

Let $w$ count the pairs of $u$ with $C$ having exponent different from one. It is the same for all four choices of $b$. On every surviving extension the checker verifies the following alternatives.

* $w=1$ and $h(\{u,b\})=0$.
* $w=2$ and $h(\{u,b\})=1$.
* $w=0$, $h(\{u,b\})=1$, and $x(Y\cup\{u\})=1$ for every $Y\subseteq C$. Exactly one pair $Y\subseteq C$ has $h(Y\cup\{b\})$ odd.

In the first two cases the number of wrong pairs through $u$ is respectively five and two. It must be a multiple of three by the neighbor congruence at $\{u\}$, since deletion changes parity. In the last case apply the congruence at each pair in $C$. The red neighbor changes parity and none of the five internal flips does. Thus the number of odd extensions by the four outside blues is divisible by three for each pair. Summing over the ten pairs gives four, impossible.

## Four reds and six standard blues

Write $B=X\setminus A$. The checker finds 1,441 labeled extensions by a single red. For red $i$ write $P_i(Y)=2^{x(Y\cup\{i\})}$ for $Y\subseteq B$. Score this row by the sum of its twenty cubic coefficients as **integers**.

| Score | Rows |
| ---: | ---: |
| 0 | 1 |
| $-2$ | 480 |
| $-4$ | 960 |

For any fixed blue triple, the corresponding coefficient as a function of the four red bits is affine modulo 63 by the cap on $F$. It vanishes with no reds, since $F=1$ on the blue face, and with all reds, since reflection gives $F=16$ there. Hence the sum of its four singleton values vanishes modulo 63. The four scores must therefore sum to zero modulo 63. The sum is in $[-16,0]$, so all four scores vanish. The unique row of score zero has constant exponent one.

Now fix two reds. Both one-red rows and the blue face are known. Permute the six blues to sort the six triple values obtained by adjoining one blue to this red pair. There is one extension, with exponent two throughout. This works for every pair. Reflection on faces with zero and one red gives the remaining faces with four and three reds. This proves the theorem.

## Reproduction and scope

~~~sh
g++ -O3 -std=c++17 -pthread fiveblue.cpp -o fiveblue
./fiveblue 8
~~~

The optional argument sets the number of background workers, from 1 to 32. The last line must be **Verified.** The program checks the row properties used above as well as the counts. A direct extension search with the sixth blue ordered last instead of first gave the same two nonempty nonstandard list sizes.

The existence of $C$ is an extra hypothesis of the argument on this page. The [seven-coordinate calculation](mixed7.md) now proves it is automatic with these caps. In particular, the argument does not exclude seven or ten red singletons. The [nine-coordinate test](q9.md) independently requires every coordinate of any exceptional ten-bit table to affect $F$ modulo seven. The [integer quartic theorem](../quartic/) applies under the stronger integer degree assumptions.
