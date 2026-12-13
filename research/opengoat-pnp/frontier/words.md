# A finite reduction for all degree caps through eleven modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $1\le a\le11$, $b\ge0$ and $|X|=a+b$. Suppose
$0\le h(S)\le |S|$ is integral on subsets of $X$, and put
$$
 F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)}.
$$
Assume that the multilinear degrees of $F,G$ in membership bits
are at most $a,b$ modulo 63. A bit is essential for $F$ modulo a
modulus if some flip changes its residue.

**Theorem.** For each such $a$ the number of essential bits for $F$
modulo 63 is bounded by a computable constant independent of $b$.
Consequently the statement that every such $F$ splits as
$F(S)\equiv 2^{|S\cap A|}\pmod{63}$ for some fixed $a$-set $A$
reduces to a finite test. The Ramsey bounds given below are too large
for a practical enumeration. This reduction does not establish the
split in all the indicated degrees.

The main point is to control bits that are inessential modulo seven. On these
bits the powers can still change sign modulo nine. The argument
extracts a family of disjoint blocks, records their assignments as
words, and uses the period of a sign sequence to exclude a nonzero
coefficient of highest degree.

## 1. Bits visible modulo seven

Write $R_j(u;c)$ for the finite Ramsey number guaranteeing a
monochromatic $u$-set in a $c$-coloring of the $j$-subsets. For
brevity define
$$
 \mathcal R(u;c)=R_1(R_2(\cdots R_a(u;c)\cdots;c);c).
$$
Successive applications for $j=1,\ldots,a$ yield a set of $u$
points on which each of the $a$ colorings is separately constant.

A nonzero multilinear polynomial of degree at most $d$ on a Boolean
cube is nonzero on at least a fraction $2^{-d}$ of inputs. Indeed,
fixing all other bits arbitrarily preserves the nonzero coefficient
of a highest-degree monomial. Thus at least one assignment on the
bits of that monomial gives a nonzero value. Apply this to first
differences of $F$ modulo seven. Each essential bit changes $F$
modulo seven at a fraction at least $2^{1-a}$ of the inputs.
If more than
$$
 N_7=2^{a-1}(\mathcal R(2107;6)-1)
$$
bits were essential modulo seven, some input $U$ would have at least
$\mathcal R(2107;6)$ such flips. On these bits let
$Q(J)=F(U\triangle J)$. Color the $j$-sets by $Q$ modulo 63, using
the six residues $1,2,4,8,16,32$. Select 2107 bits as above.
Complementing input bits and fixing other bits preserves the degree
cap. By inclusion–exclusion the coefficients at sets of size
$j\le a$ on the selected cube depend only on $j$. Hence
$$
 Q(J)\equiv\sum_{j=0}^a c_j\binom{|J|}{j}\pmod{63}.
$$

For $1\le j\le11$, $9$ divides $\binom{81}{j}$ and seven divides
$\binom{49}{j}$. These follow from
$j\binom{m}{j}=m\binom{m-1}{j-1}$. Thus the binomial expression
has period 81 modulo nine and 49 modulo seven by the binomial
theorem. Since $2107=26\cdot81+1=43\cdot49$, its value at 2107
agrees with that at one modulo nine and with that at zero modulo
seven. But the six powers modulo 63 are distinguished modulo nine,
so the values at one and zero must agree modulo seven, a
contradiction. This proves the bound $N_7$.

## 2. A sign sequence lemma

Let $\psi(k)$, $k\ge0$, take values in $\mathbb Z/9\mathbb Z$.
Write $E\psi(k)=\psi(k+1)$ and $\Delta=E-1$. Suppose
$\Delta^{12}\psi=0$ and all values are $\pm c$ for one unit $c$.
Then $E^3\psi=\psi$.

Indeed $E^{81}=(1+\Delta)^{81}$ acts as the identity on $\psi$
by the divisibilities above. If the least period is $3q\ge9$,
then $q$ is a power of three and $q\ge3$. Put $D=E^q-1$.
Since $D$ is divisible by $\Delta$ as an operator and
$(1+D)^3\psi=\psi$, we have
$$
 D^3\psi=-3D(1+D)\psi,\qquad D^4\psi=-3D^2 E^q\psi.
$$
Modulo nine we may write $D=\Delta^q+3B$ for a polynomial $B$
in $\Delta$, since $q$ is a power of three. Thus
$$
 D^4\psi=\Delta^{4q}\psi+12B\Delta^{3q}\psi=0\pmod9.
$$
The first term vanishes because $4q\ge12$. In the second,
$\Delta^{3q}\psi\equiv(E^{3q}-1)\psi=0\pmod3$ by periodicity.
It follows that $D^2\psi=0$ modulo three, since $E^q$ permutes
the period. This means that $\psi(k),\psi(k+q),\psi(k+2q)$
sum to zero modulo three. Three signs times the same unit do
this only if all three signs agree. This contradicts minimality
of the period and proves the lemma.

## 3. Top coefficients on disjoint blocks

Call a bit passive if it is inessential for $F$ modulo seven.
On flipping such a bit the exponent does not change modulo three.
Since $2^3\equiv-1$ modulo nine and the six powers are distinct
there, a passive bit essential modulo 63 must change the sign
$t=(-1)^h$ somewhere.

The function $t$ modulo three uses only Walsh characters
$\chi_I(S)=(-1)^{|I\cap S|}$ of level $|I|=a$. Indeed, $F$ and
$\chi_X G$ both reduce to $t$ modulo three. They use levels at
most and at least $a$, respectively, because
$x_i=(1-\chi_{\{i\}})/2$ and multiplication by $\chi_X$
complements character indices. The characters form a basis since
$2^{|X|}$ is a unit modulo three. In particular a passive essential
bit belongs to some $a$-set $I$ with $[x_I]F\ne0$ modulo three.
To see this, the bit belongs to some supported character, and
the coefficient at its full monomial is its Walsh coefficient
times $(-2)^a$, a unit multiple.

Here are finite parameters for the proof. For $1\le j\le a$
define recursively
$$
 L_j=1+80\sum_{r=1}^{j-1}\binom jr L_r,\qquad
 B_*=81\sum_{j=1}^a\binom aj L_j .
$$
Set
$$
 C_*=9^{\,2^{a+a^2}},\qquad
 s=N_7+\mathcal R(B_*;C_*)+1,\qquad
 N_P=a\cdot a!(s-1)^a.
$$
If more than $N_P$ passive bits are essential, there are more
than $a!(s-1)^a$ distinct $a$-sets with the stated nonzero
coefficient. Choose $s$ such sets with a common pairwise
intersection $C$. For completeness, this sunflower bound is
immediate for one-element sets. For larger sets, either there
are $s$ disjoint ones or a maximal disjoint family has union of
size at most $a(s-1)$ meeting every set. Some point then lies in
more than $(a-1)!(s-1)^{a-1}$ sets. Remove that point from those
sets, apply induction, then restore it.

After removing $C$, the remaining blocks are disjoint and all
of the same positive size $l=a-|C|$. Discard any block containing
a nonpassive bit. At most $N_7$ blocks are discarded. Order the
remaining blocks and identify the positions in each with
$P=\{1,\ldots,l\}$. For each $1\le j\le a$ color a $j$-set of
blocks by the whole table of $F$ modulo nine on the core $C$
and these blocks in increasing order, with all other bits zero.
There are at most $9^{2^{|C|+jl}}\le C_*$ colors. Retain $B_*$
blocks homogeneous for every one of these colorings.

## 4. Recording block assignments by words

Work over $\mathbb Z/9\mathbb Z$. For each nonempty $I\subseteq P$
introduce a symbol $X_I$ of weight $|I|$. Form the associative
algebra with basis all ordered strings of symbols of total weight
at most $a$, including the empty string $1$. Multiply by concatenating,
setting strings of larger weight to zero. In particular a product
of terms of weights at least $u$ and $v$ has weight at least $u+v$
or vanishes.

For each assignment $U\subseteq C$, there is a linear functional
$\lambda_U$ on this algebra with the following property. For
$S\subseteq P$ let
$$
 M_S=1+\sum_{\varnothing\ne I\subseteq S}X_I .
$$
For any word of length $m\le B_*$ consisting of assignments
$S_1,\ldots,S_m$ to successive blocks, with all other bits zero,
the value of $F$ modulo nine equals
$$
 \lambda_U(M_{S_1}\cdots M_{S_m}).                          \tag{9}
$$
Indeed, with $U$ fixed, define $\lambda_U$ on a string
$X_{I_1}\cdots X_{I_j}$ as the coefficient of the monomial
using positions $I_1,\ldots,I_j$ in any $j$ increasing blocks
and no other block variables. This is well defined by homogeneity
and inclusion–exclusion, since $j\le a$. For the empty string
use the value at $U$. Expanding the product in (9) gives exactly
the multilinear expansion.

Define the core difference
$$
 \lambda=\sum_{U\subseteq C}(-1)^{|C|-|U|}\lambda_U .
$$
It kills every string of weight greater than $l$, because the
coefficient including the entire core would have degree above $a$.
On the other hand $\lambda(X_P)$ is the selected coefficient
at the core and one entire block. Thus
$$
 \lambda(X_P)\ne0\pmod3.                                    \tag{10}
$$

For any element $M=1+A$ with $A$ of positive weight, $M^{81}=1$
by the divisibilities of Section 1 and $A^{12}=0$. Inverses may
therefore be written using 80 copies. Fix a total order on the
nonempty subsets of $P$ by increasing cardinality with arbitrary
tie-breaking. Recursively define $K_J$ by requiring
$$
 M_S=\prod_{\varnothing\ne J\subseteq S}^{\text{in order}} K_J
 \qquad(S\subseteq P).
$$
Indeed the last factor for nonempty $S$ is $K_S$, so multiply
$M_S$ on the left by the inverse of the earlier product.
This shows that $K_J$ is representable by a word in the $M_S$
of length at most $L_{|J|}$.

Put $A_J=K_J-1$. Every string in $A_J$ has weight at least $|J|$.
For a proof, only symbols $X_I$ with $I\subseteq J$ occur.
For any $i\in J$, set to zero all symbols whose index contains
$i$. This preserves multiplication and sends $M_S$ to
$M_{S\setminus\{i\}}$. Inductively the earlier factors $K_H$
with $i\in H$ go to one, and those avoiding $i$ are unchanged.
The recursion for $K_J$ therefore sends it to one. Hence every
string with nonzero coefficient in $A_J$ uses each position of $J$
at least once, proving the weight bound.

## 5. Contradiction at the highest degree

In the algebra,
$$
 X_P=\sum_{S\subseteq P}(-1)^{l-|S|}M_S .
$$
Substitute the ordered factorizations and expand $K_J=1+A_J$.
A product $A_{J_1}\cdots A_{J_u}$ survives precisely when the
distinct indices in it cover $P$, by inclusion–exclusion.
Its weight is at least $\sum_i|J_i|\ge l$. We show each such
product is sent to zero modulo three by $\lambda$.

Choose one factor $A_J=K_J-1$ of the product. On replacing
this factor by $K_J^3-1$, its image under $\lambda$ is zero
modulo nine. To see this expand the other factors as differences
of $K_H$ and one, and expand the definition of $\lambda$. For
each resulting term, consider the sequence
$$
 \psi(k)=\lambda_U(W_1 K_J^k W_2),\qquad k\ge0,
$$
where $W_1,W_2$ are the products of retained factors before and
after the chosen factor. This sequence has period dividing 81
in the algebra. For $0\le k\le80$, all words involved have length
at most $B_*$ by the definition of $L_j$ and the fact that each
subset occurs at most once before the repetition. Consequently
(9) is applicable. The blocks consist of passive bits, so the
exponent stays equal to $h(U)$ modulo three. Thus every term of
the sequence equals $\pm F(U)$ modulo nine. Finally the twelfth
forward difference inserts $(K_J-1)^{12}=0$, so Section 2 gives
$\psi(3)=\psi(0)$. This proves the claimed vanishing.

Now $K_J^3-1=3A_J+3A_J^2+A_J^3$. The terms using a higher power
of $A_J$ have weight strictly greater than $l$ because the original
product already covered $P$. They are killed by $\lambda$.
Thus three times the image of the original product vanishes
modulo nine. Summing over all surviving products contradicts
(10). This proves the bound $N_P$.

## 6. Deletion and scope

At most $N_7+N_P$ bits are essential modulo 63. Let $T$ be the
set of the other bits and $F',G'$ the tables with those bits zero.
Modulo 63 the product identity and the fact that all values of $F$
are units give
$$
 F=F',\qquad G=G'\prod_{i\in T}(1+x_i).
$$
Extracting the product of all deleted variables gives
$\deg G'\le b-|T|$, so $|T|\le b$ because $G'(\varnothing)=1$.
The exponent bounds still hold on the remaining cube. A split there
lifts to the original by allocating all deleted bits to $G$.

The proof genuinely uses a degree bound in the sign sequence lemma.
For example, the periodic sequence taking value $-1$ at residues
three, four and five modulo nine and $1$ elsewhere has degree
twelve in the binomial basis modulo nine. This can be seen by taking
successive forward differences. It has no period three, so that lemma
cannot be applied unchanged in degree twelve.
