# Fixed splits of the Boolean weight table

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed the arguments and programs for the [OpenGoat switch problem](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875). This is a collection of mathematical notes, including a finite computational proof. It has not undergone peer review or formal verification.

Let $X$ have $n$ elements. Suppose that $F,G$ are positive integer functions on its subsets, with

$$
F(S)G(S)=2^{|S|},\qquad \deg F\le a,\qquad \deg G\le b,\qquad a+b=n.
$$

Degree is that of the multilinear polynomial on membership indicators. Write $F(S)=2^{h(S)}$, where $0\le h(S)\le |S|$, and $\bar S=X\setminus S$.

**Follow-up.** A [later note](../cancellation/) raises the necessary negative mass from eight to twelve, rules out common supports of affine dimension at most three, and improves the one-factor homogeneity result. The arguments below remain the baseline for that note.

## Results and limitations

The [classification problem](https://opengoat.com/pnp/lemmas/og-3b3e7a6277ba) asks whether there must be a single set $A\subseteq X$ of size $a$ such that $h(S)=|S\cap A|$ for all $S$. We call this a fixed split. The following arguments treat separate parts of this question.

| Scope | What is proved here |
| --- | --- |
| Smaller cap at most three, every dimension | [Direct proof](direct.md) of a fixed split. [Independent finite reduction](cubic.md) using the two C++ programs. |
| At most eight coordinates, every cap | Fixed split by the reflection argument and finite check below. |
| Arbitrary caps | [Reconstruction and a sign criterion](recovery.md). A nonstandard pair needs at least eight units of total negative contribution among complementary top coefficients, by the [additional support argument](small-support.md). |
| Any fixed first cap | [Explicit upper bound](degree-bound.md) on the number of variables that influence the first factor. This reduces the problem at a fixed cap to a finite computation whose size may be impractical. |
| First cap four | [An exponent bound of nine](quartic.md) and at most 518 relevant variables. The full quartic classification remains open here. |
| Homogeneity in $1+x_i$ | [Fixed split](homogeneous.md) if both factors are homogeneous, or if the first is homogeneous and the other cap is at most eight. |

To pass from the cubic result to any first cap $a<3$, introduce $3-a$ fresh variables and multiply $F$ by their factors $1+x_i$. The new caps are $3,b$. Each fresh coordinate must belong to the three-set in the resulting split. Removing them proves the original assertion. Exchange the factors if the second cap is smaller.

For the [switch problem](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875) introduce one extra coordinate $u$ and form $F=U+x_u D$, $G=V+x_u E$. Its hypotheses give exactly the displayed product and degree bounds. Positivity of each second factor follows from positivity of the first and their product. The alternating sums in the formal statement are the multilinear coefficients up to sign. In every case where the split is proved, $u$ belongs to just one group, so one increment is identically zero and the required sum is zero.

For a minimal counterexample with no extra assumptions, the smaller cap must be at least four and $n\ge9$. Each coordinate must matter to both factors, by deletion of a coordinate irrelevant to either one. The general sign bound remains to be proved. None of these results determines whether P equals NP.

The [three public OpenGoat findings](findings.json) are short informal reports. The second reports the initial lower bound of six. The additional support argument here strengthens it to eight. The third gives the coordinate deletion argument and the fixed-cap reduction. Public posting does not certify a proof.

## Reflection and the eight-dimensional check

**Reflection lemma, all dimensions.** Let $r(S)$ count those $i\in S$ for which $h(S\setminus\{i\})$ and $h(S)$ have opposite parity. Then

$$
h(\bar S)\equiv h(S)+a-2r(S)\pmod 6.
$$

In particular $h(X)\equiv a$ and $h(X\setminus\{i\})\equiv a-h(\{i\})$ modulo six.

**Finite theorem.** For $n\le 8$ there is a fixed set $A$ of size $a$ with $h(S)=|S\cap A|$ for every $S$. Thus for any fixed coordinate, one of the two factors has zero increment on every edge in that direction. The switch sum is zero.

## 1. Proof of the reflection lemma

Write $\chi_I(S)=(-1)^{|I\cap S|}$ and $\chi_i=\chi_{\{i\}}$. The Walsh expansion uses these characters as an orthogonal basis. Its coefficients have denominators dividing $2^n$, so the formulas below can be reduced modulo 3 or 9. The span of the levels $|I|\le a$ equals the space of multilinear functions of degree at most $a$ by $x_i=(1-\chi_i)/2$. Complementation multiplies level $j$ by $(-1)^j$.

Let $k(S)=|S|$, $t(S)=(-1)^{h(S)}$, $H=\chi_XG$. Then $F$ is supported on levels at most $a$, and $H$ on levels at least $a$ since multiplication by $\chi_X$ complements the frequency set. We have

$$
F=t(-2)^h,\qquad H=t(-2)^{k-h}.
$$

Both are congruent to $t$ modulo 3. Thus $t$ modulo 3 is supported entirely at level $a$. In particular $t(\bar S)=(-1)^a t(S)$ exactly, since the two possible signs are distinct modulo 3. Further, if $d(S)$ counts all neighbors with opposite sign, then

$$
(n-2d(S))t(S)=\sum_{i\in X}t(S\triangle\{i\})
\equiv(n-2a)t(S)\pmod3.
$$

Indeed, the neighbor sum multiplies each level-$a$ character by $n-2a$. Hence $d(S)\equiv a\pmod3$.

Now denote by $P$ the projection onto levels strictly below $a$ with parity opposite to $a$. Since $H$ has no such levels and $F$ has degree at most $a$,

$$
F(S)-(-1)^aF(\bar S)=2P(F+H)(S).
$$

Modulo 9, $(-2)^j=(1-3)^j\equiv1-3j$. Therefore $F\equiv t-3ht$ and $F+H\equiv (2-3k)t$. Complement parity gives $Pt=0$ exactly. Substitution and division by $-3$ give

$$
t(S)(h(S)-h(\bar S))\equiv 2P(kt)(S)\pmod3.
$$

Use $2k=n-\sum_i\chi_i$. Modulo 3 each frequency of $t$ has size $a$, so multiplication by $\chi_i$ moves it down one level if it contains $i$ and up one otherwise. Projecting onto those containing $i$ takes the half-difference with the flip of coordinate $i$. Consequently

$$
2P(kt)(S)\equiv
-\sum_i\chi_i(S)\frac{t(S)-t(S\triangle\{i\})}{2}
=t(S)(2r(S)-d(S))\pmod3.
$$

Division by $t(S)$ proves the claimed congruence modulo 3. The exact complement parity of $t$ supplies the congruence modulo 2, proving the lemma.

## 2. Reduction to a finite search

When a cap is zero its factor is constantly one, proving the result. Otherwise exchange factors if necessary so $a\le b$. To reach $n=8$, adjoin $8-n$ coordinates to the second factor, multiplying it by $\prod_i(1+x_i)$ over the new indices. This raises its degree cap by $8-n$ and preserves the hypotheses. A coordinate split in the enlarged cube restricts to a split of the original size because the first factor is independent of every new coordinate. More generally this operation can equalize any two caps by padding the smaller one.

The checker treats $n=8$ and $1\le a\le4$. By relabeling, the doubled singletons of $F$ are the first $p$ indices. Since $p=d(\varnothing)$, one need only consider $p\equiv a\pmod3$. For equal caps, exchange of factors also permits $p\le4$.

Introduce the reflected differences

$$
R_F(S)=F(S)-(-1)^aF(\bar S),\qquad
R_G(S)=G(S)-(-1)^bG(\bar S).
$$

The entire highest allowed Walsh level cancels in each, giving degree bounds $a-1,b-1$. The checker visits the 128 subsets $S$ omitting the last coordinate in increasing bit-mask order, assigning values to both $S$ and $\bar S$. Every complement pair occurs once. It tries all pairs $x=h(S),y=h(\bar S)$ in the allowed ranges with the required parity. It checks the prescribed singleton values, including the last singleton via its complement, and the reflection lemma when the needed neighbors have been assigned.

For any table $J$, its coefficient at a mask $S$ is $J(S)$ minus the sum of its coefficients at the proper submasks of $S$. All those submasks precede $S$. The program uses this recursion on $R_F,R_G$ restricted to the face omitting the last coordinate. When $a\ne b$ it also uses it on $F,G$ on that face. It rejects a coefficient above the respective cap if nonzero. These are necessary tests. The finite argument only needs that every true solution reaches a leaf.

## 3. The middle layer and leaf checks

For $a=b=4$ and $|S|=4$, if $R_F(S)=0$ then $x=y$ and also $R_G(S)=0$. All admissible choices with these differences can be represented by one deferred pair. Both reflected values are already forced by their caps, so every passing candidate at this step has the same differences. The program records $-1$ in both exponent positions. It skips later congruence checks involving an unknown neighbor and uses only the reflected tables for coefficient tests in this case.

At **every** leaf, the program requires $p=a$ and compares every assigned exponent with $h_0(S)=|S\cap\{1,\ldots,a\}|$. For every deferred position it checks that $a=b=4$, $|S|=4$ and $h_0(S)=2$. To finish, write $F_0=2^{h_0}$ and $G_0=2^{k-h_0}$. The function

$$
J=F+G-F_0-G_0
$$

has degree at most four and is supported on the deferred positions. There $FG=16$ so $F+G\ge8=F_0+G_0$, with equality only at $F=G=4$. For any five-element set $W$, its degree-five coefficient in $J$ is $-\sum_{S\subset W,\ |S|=4}J(S)=0$. Every four-set lies in such a $W$, so nonnegativity forces all terms to vanish. This establishes the claimed split even at the deferred positions.

## 4. Reproduction

Compile [check.cpp](check.cpp) with a C++17 compiler using 32-bit or wider integers. For example, run the following on a system with GCC.

~~~sh
g++ -std=c++17 -O2 check.cpp -o check
./check
~~~

The [recorded output](results.txt) lists the numbers of partial branches reaching each indicated mask. The final column counts leaves. Exactly one leaf occurs whenever $p=a$, and all other rows have zero leaves. A mismatch in any leaf or count exits with a nonzero status. All degree calculations use integers. An input to a reflected table has absolute value at most 512, its Möbius coefficients at most $512\cdot 2^7$, and each coefficient sum uses fewer than $2^7$ terms. The program uses no external solver.
