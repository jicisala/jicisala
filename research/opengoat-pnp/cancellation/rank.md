# Character parity and three independent labels

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this argument. It has not undergone peer review or formal verification.

Use the notation of [the distance lemma](distance.md). Let $r=\dim V$ and
assume $r\le3$. Suppose $t=(-1)^h$ is a single Walsh character. Then
the pair is a fixed split.

Write $t=\chi_A$. Reduction modulo three shows that $A$ belongs to
$\mathcal C$, so $|A|=a$. Put $p(S)=|S\cap A|$ and $F_0=2^p$,
$H_0=(-2)^k/F_0$. Suppose $F\ne F_0$.

## 1. A first nonzero residue

Let $j\ge1$ be the minimum $3$-adic valuation of a nonzero value of
$F-F_0$. The exact product identity implies

$$
 H-H_0=-\frac{(-2)^k}{F F_0}(F-F_0)
       \equiv -(F-F_0)\pmod{3^{j+1}}.
$$

The quotient $(F-F_0)/3^j$ modulo three is consequently supported at
frequencies in $\mathcal C$. Indeed the lower and upper levels vanish by
the respective degree bounds, and outside $\mathcal C$ at the shared
level one true coefficient vanishes, while both standard coefficients
vanish there.

Since $h-p$ is even, write $F/F_0=4^{(h-p)/2}$. For nonzero integers $u$,
$v_3(4^u-1)=1+v_3(u)$ by the binomial theorem, including negative
integers by inversion. Hence the following function is well-defined
and nonzero over $\mathbb F_3$.

$$
 P=\frac{h-p}{2\cdot 3^{j-1}}\pmod3 .
$$

In fact $P=\chi_A(F-F_0)/3^j$ modulo three, because
$4^{3^{j-1}}\equiv1+3^j\pmod{3^{j+1}}$ by successive cubing.
Thus $P$ has Walsh support in $\mathcal C+A\subseteq V$.

Set $Z=V^*$, the binary dual space. Assign coordinate $i$ the label
$z_i\in Z$ given by $z_i(D)=\mathbf 1_{i\in D}$ for $D\in V$.
Then $P$ is a function on $Z$, evaluated at $\sum_{i\in S}z_i$.
The labels span $Z$ since they separate points of $V$.

## 2. Label constraints

Let $E$ be the nonzero labels of coordinates inside $A$, and $N$ those
outside $A$. Put $E_0=E\cup\{0\}$ and $N_0=N\cup\{0\}$.

* $P$ vanishes on $E_0+N_0$. Singletons agree with the standard values
  by parity, and on a mixed pair $h$ is odd and at most two, hence one.
* On $U=\operatorname{span} E$, the values of $P$ belong to $\{0,-1\}$.
  Indeed each label in $U$ is a sum of at most three distinct labels in
  $E$, so on the corresponding set $h-p$ can be only zero or $-2$.
  A nonzero difference here forces $j=1$. On $T=\operatorname{span}N$
  the same argument gives $\{0,1\}$.
* The sums of $P$ over all cosets of $U$ are equal modulo three, and
  likewise for $T$. To see this, each nonzero frequency $D$ of $P$
  satisfies $|A+D|=|A|$, so $D$ meets $A$ and its complement.
  As a character of $Z$, it is therefore nonconstant on each of
  $U,T$, and sums to zero on every coset.

Neither subspace can have dimension zero, since otherwise $P$ would
have only the constant frequency and $P(0)=0$.

## 3. Exhausting the dimensions

If one subspace is a line, say $T$, both its elements lie in $N_0$.
Write $v$ for its nonzero element. The coset sums give
$P(z+v)=-P(z)$ everywhere. If $U=Z$, the sign constraint on $U$
forces $P=0$. Otherwise $Z=U\oplus T$, so the sum over $U$ is the
negative of the sum over $U+v$ and hence zero. Here $\dim U\le2$,
and $P$ already vanishes on $E_0$, which contains zero and a basis.
At most one value on $U$ remains, so it also vanishes. Translation by
$v$ gives the contradiction on all of $Z$. Interchanging $U,T$ and
negating $P$ handles the other orientation.

If both subspaces are $Z$, the two sign constraints directly give
$P=0$. If $U=Z$ and $T$ is a proper plane, then $\dim Z=3$.
The signs force $P=0$ on $T$. The other coset has at least three zeros
because $E$ contains a label outside $T$ and $N_0$ has at least three
elements. Its sum vanishes, so the possible fourth value is also zero.
Again the other orientation is identical after negating $P$.

Finally, suppose $U,T$ are distinct planes in dimension three. On their
common line $P=0$ by the signs. On each plane at most one value remains
undetermined since zero and a basis are known. Both plane sums equal half
the total sum over $Z$ in $\mathbb F_3$. Their possible values have
opposite signs, so both are zero and $P$ vanishes on both planes. The two
points outside the union have sum zero. One is a sum of labels from
$E\setminus T$ and $N\setminus U$ and hence a zero. Therefore both
vanish, contradicting the choice of $j$ and proving the claim.
