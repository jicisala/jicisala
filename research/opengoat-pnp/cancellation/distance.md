# Walsh distance, parity classes and mixed differences

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this argument. It has not undergone peer review or formal verification.

Let $X$ have $n=a+b$ elements. Assume $F,G$ take positive integer values on subsets of $X$, satisfy $F(S)G(S)=2^{|S|}$, and have multilinear degrees at most $a,b$ in the membership indicators. Write

$$
 k(S)=|S|,\qquad F=2^h,\qquad t=(-1)^h,\qquad H=(-1)^kG .
$$

We identify subsets with vectors over $\mathbb F_2$, using $+$ for symmetric difference. The Walsh characters are $\chi_I(S)=(-1)^{|I\cap S|}$ and $\widehat f(I)=2^{-n}\sum_S f(S)\chi_I(S)$. Congruences for dyadic rationals use the inverses of powers of two. Write $v_3$ for the exponent of three, with $v_3(0)=+\infty$.

Let $\mathcal C$ be the set of indices where **both** $\widehat F(I)$ and $\widehat H(I)$ are nonzero. Write $x_i=(1-\chi_{\{i\}})/2$. Then $F$ has levels at most $a$, and $H=\chi_X G$ has levels at least $a$. In particular $\mathcal C$ consists of $a$-sets. It is nonempty because

$$
 \sum_I \widehat F(I)\widehat H(I)=2^{-n}\sum_S(-2)^{|S|}=(-1/2)^n .
$$

Fix $A\in\mathcal C$ and let

$$
 V=\operatorname{span}_{\mathbb F_2}\{I+A:I\in\mathcal C\},\qquad W=A+V.
$$

Thus $W$ is the affine hull of the common support. Its elements need not all have the same cardinality. Let $K=V^\perp$ for the binary dot product, and put $L(S)=(\chi_D(S))_{D\in V}$. Two sets have the same label $L$ precisely when their difference belongs to $K$.

## 1. A distance bound at every precision

**Theorem 1.** For every $I$,

$$
 \min\{v_3(\widehat F(I)),v_3(\widehat H(I))\}
 \ \ge\ \operatorname{dist}(I,W):=\min_{J\in W}|I+J|.
$$

**Proof.** Since $F=t(-2)^h$ and $H=t(-2)^{k-h}$, both equal $t$ modulo three. Their common reduction is supported on $\mathcal C$. Consequently $t\,\chi_A$ modulo three is constant on every label class. This also holds exactly because $1,-1$ have distinct residues. Translation by $K$ fixes $t\,\chi_A$, so its real Walsh support is contained in $V$. In particular $\widehat t$ is supported in $W$ over the rationals.

Modulo $3^j$ the assertion is that each coefficient vanishes to order at least the smaller of $j$ and its distance from $W$. The preceding argument gives $j=1$. Suppose it holds at $j\ge1$. For each of $F,H$, lift the coefficients modulo $3^j$ to integer representatives, choosing zero for the zero residue, and write $F_*,H_*$ for the corresponding tables. Their coefficients already satisfy the distance bound over the integers, since the coefficients at distance at least $j$ are zero.

In a product the frequencies add. For $I,J$ at distances $r,s$ from $W$, the frequency $I+J$ is within $r+s$ of $W+W=V$. Thus the coefficients of $F_*H_*$ vanish to order at least their distance from $V$. The same is true of $(-2)^k=\prod_i(1-3x_i)$, because its coefficient at $I$ is divisible by $3^{|I|}$. Therefore

$$
 U=\frac{(-2)^k-F_*H_*}{3^j}\pmod3
$$

is supported within distance $j$ of $V$. The quotient is defined since the two lifted tables are correct modulo $3^j$.

Let $f=(F-F_*)/3^j$ and $g=(H-H_*)/3^j$. Expanding $FH$ modulo $3^{j+1}$ gives $t(f+g)\equiv U\pmod3$. Since $t^2=1$, the sum $f+g$ modulo three is supported within distance $j$ of $W$. At a frequency farther away the two lifted coefficients are zero, and at least one of the two true coefficients is zero by definition of $\mathcal C$. Thus both corrections vanish there modulo three. This proves the induction step. $\square$

Multiplying by $t$ shifts the bound to distance from $V$, by the same convolution argument. In particular $F/t=(-2)^h$ modulo $3^{j+1}$ on any fixed label class is represented by a multilinear polynomial of degree at most $j$. Indeed each surviving character is $\chi_D\chi_E$ with $D\in V$ and $|E|\le j$, and the first factor is constant there.

## 2. The first correction on each label class

Let $r(S)$ count the coordinates $i\in S$ for which $t(S)\ne t(S\setminus\{i\})$.

**Theorem 2.** The residue $h(S)-r(S)\pmod3$ depends only on $L(S)$.

**Proof.** Write $P$ for projection onto Walsh levels strictly below $a$. Since $H$ has no such levels,

$$
 PF=P(F+H)\equiv 2Pt-3P(kt)\pmod9.
$$

At any level-$a$ frequency outside $W$, $\widehat t(I)=0$ and $\widehat{kt}(I)\equiv0\pmod3$. The latter follows since $2k=n-\sum_i\chi_{\{i\}}$, and $t$ modulo three is supported at level $a$. Hence $\widehat F(I)+\widehat H(I)\equiv0\pmod9$. At least one summand vanishes exactly, so both vanish modulo nine. Together with the lower levels and the degree cap this shows that $F+3P(kt)$ modulo nine has support in $W$. Dividing by $t$ thus gives a function constant on each label class modulo nine.

Let $d(S)$ count all sign-changing neighbors of $S$. The neighbor sum has eigenvalue $n-2a$ on level $a$, so $(n-2d)t\equiv(n-2a)t\pmod3$ and $d\equiv a\pmod3$. Multiplying a level-$a$ character by $\chi_{\{i\}}$ moves it below $a$ precisely if its index contains $i$. Selecting such characters by the half-difference under a flip yields

$$
 2P(kt)(S)\equiv-\sum_i\chi_{\{i\}}(S)
     \frac{t(S)-t(S+\{i\})}{2}
 =t(S)(2r(S)-d(S))\pmod3.
$$

Consequently $(F+3P(kt))/t\equiv1-3(h-r)-3a/2\pmod9$, proving the assertion. $\square$

In particular, for $D\in K$ we have $t(D+T)=t(D)t(T)$ for every $T$, by the character representation above and $t(\varnothing)=1$. Thus $r(D)=\sum_{i\in D}h(\{i\})$. When $D$ has size two, Theorem 2 at $D$ and $\varnothing$ gives $h(D)=r(D)$ exactly, since both values lie between zero and two.

## 3. Mixed differences along the kernel

For disjoint blocks $D_1,\ldots,D_m\in K$ and a base $B$ disjoint from all of them, define

$$
 \Delta h=\sum_{J\subseteq[m]}(-1)^{m-|J|}h\left(B\cup\bigcup_{j\in J}D_j\right).
$$

**Theorem 3.** For $m\ge2$ the integer $\Delta h$ is divisible by $2\cdot3^{m-1}$.

**Proof.** The parity of $h$ on this block cube is affine in its block indicators by the translation law for $t$, yielding divisibility by two. For divisibility by three, normalize $(-2)^h$ by its value at $B$, and denote the resulting table on this cube by $1+g$. All inputs have the same label. The polynomial representation after Theorem 1 remains valid after replacing coordinates by constants or block indicators and multilinearizing. It follows that

$$
 g=\sum_{\varnothing\ne J\subseteq[m]} g_J x_J,\qquad
 v_3(g_J)\ge |J|.
$$

Here $x_J$ denotes a product of block indicators. The constant term is zero by normalization.

In the convergent $3$-adic series $\log(1+g)=\sum_{q\ge1}(-1)^{q-1}g^q/q$, group the ordered products by multiplicities $m_J$ of their nonempty sets $J$, with $\sum_J m_J=q$. After multilinearization each group contributes at the union $U$ of the occupied sets. Its rational multiplier up to sign is $(q-1)!/\prod_J m_J!$. Multiplying this by any positive $m_J$ gives an integer multinomial coefficient. The loss of valuation is therefore at most $v_3(m_J)\le m_J-1$, which is absorbed by $\sum_T m_T|T|-|U|\ge m_J-1$. Each contribution has valuation at least $|U|$. The series can be evaluated pointwise and then multilinearized, since there are only finitely many cube points and $g$ is divisible by three everywhere.

Now $\log(1+g)=(h-h(B))\log(-2)$ on the cube, with $v_3(\log(-2))=1$. These logarithm identities follow from the power series on $1+3\mathbb Z_3$, with the first term $-3$ in $\log(1-3)$ and all further terms divisible by nine. Taking the full coefficient proves the desired valuation. $\square$

**Consequence.** On any union of disjoint members of $K$ of size at most two,

$$
 h(S)=\sum_{i\in S}h(\{i\}).
$$

Indeed, the one-block statement was proved above. In a minimal failing subcollection of $m\ge2$ blocks, the discrepancy from the displayed sum equals $\Delta h$. Its absolute value is at most $2m$, strictly less than $2\cdot3^{m-1}$. This contradicts Theorem 3.
