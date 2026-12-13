# A covering-radius obstruction at the first nonzero digit

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X=A\sqcup B$, $a=|A|$, $b=|B|$. Suppose $F=2^h,G$ take
positive integer values with $FG=2^{|S|}$ on the cube and satisfy
$\deg F\le a,\deg G\le b$. Write $p(S)=|A\cap S|$ and assume
$h\equiv p\pmod2$. Thus the sign table is a character.

Suppose $F\ne F_0=2^p$. Let $j\ge1$ be the minimum $3$-adic valuation
of a nonzero difference $F-F_0$ and put
$$
 L=2\cdot3^{j-1},\qquad
 w=(h-p)/L,\qquad V_1=\operatorname{span}_{\mathbb F_2}
      \operatorname{supp}\widehat{(w\bmod3)},\qquad K_1=V_1^\perp.
$$
Here Walsh characters are indexed by binary vectors with addition
given by symmetric difference. For a binary subspace $C$ on $A$ its
covering radius is $\rho(C)=\max_{u\subseteq A}\min_{c\in C}|u+c|$.
Write $\pi_A,\pi_B$ for coordinate projections.

**Theorem.** Both $\rho(\pi_AK_1)$ and $\rho(\pi_BK_1)$ are at least
$L$. This implies $a,b\ge2L$. The two radius bounds also hold with
$K_1$ replaced by the orthogonal complement of the direction space of
the affine hull of the common top support.

## 1. The first digit

Write $v_3(0)=+\infty$. Define the common top support as the set of indices where both Walsh coefficients of $F$ and $H=(-1)^{|S|}G$ are nonzero.
For $u\ne0$, $v_3(4^u-1)=1+v_3(u)$ by successive cubing and the
binomial theorem, using inversion for negative exponents. Thus $w$
is integer-valued and nonzero modulo three. Let $k=|S|$,
$H=(-1)^kG$, $H_0=(-2)^k/F_0$. Then
$$
 H-H_0=-(-2)^k(F-F_0)/(FF_0)\equiv-(F-F_0)\pmod{3^{j+1}}.
$$
Hence $(F-F_0)/3^j$ modulo three has Walsh support in the common
level $a$ of $F,H$ because $F,F_0$ use levels at most $a$ and $H,H_0$
use levels at least $a$. In fact only their common indices may occur:
the standard pair contributes at that level only at $A$, which is
a common index by reduction modulo three.

Since $4^{3^{j-1}}\equiv1+3^j\pmod{3^{j+1}}$, multiplying the last
quotient by $\chi_A=(-1)^p$ gives $w$ modulo three. Its Walsh support
therefore consists of indices $D$ with $|D+A|=a$, equivalently
$$
 |D\cap A|=|D\cap B|.
$$
In particular $V_1$ lies in the direction space of the common affine
hull, and the full vector $X$ lies in $K_1$. Each projection contains
the full vector of that side, so its covering radius is at most half
the corresponding size. Replacing a subspace by a smaller one can
only increase its covering radius.

## 2. A degree bound modulo a composite integer

Set $Z=2^L$ and $Q=Z^2+Z+1$. Since $Z\equiv1\pmod3$, $3\mid Q$. To obtain a unit determinant below, we remove
the factor three and use the modulus
$$
 Q'=(Z^2+Z+1)/3.
$$
It is prime to six, since $Q=3+3(Z-1)+(Z-1)^2\equiv3\pmod9$.
The table $R=F/F_0$ modulo $Q'$ equals $Z^w$, which takes values in
$\{1,Z,Z^2\}$. As $w\bmod3$ is invariant under translation by $K_1$,
the same is true of $R$.

Put $d=\rho(\pi_AK_1)$. We claim that $R$ has degree at most $d$ in
the variables of $B$ over this residue ring. For $J\subseteq B$ let
$R_J$ be its partial Walsh coefficient at $J$, viewed as a function
of $A$. Then $F_0R_J$ has degree at most $a-|J|$ in the $A$ variables.
Indeed only monomials containing all $B$ variables of $J$ can
contribute. For any $U\in\pi_AK_1$ choose $U+T\in K_1$ with $T\subseteq B$. Under the flip $U$, $R_J$ is multiplied by the sign $\chi_J(T)$.
Thus $F_0(\cdot+U)R_J$ has the same degree bound.

Write $z_i=1+x_i$ and $z'_i=2-x_i$. The two functions $1/z_i,1/z'_i$
are a basis on a bit, since their determinant is $3/4$, a unit.
Expand $R_J$ in the tensor basis indexed by $\omega\subseteq A$,
using $1/z'_i$ on $\omega$ and $1/z_i$ elsewhere. Multiplication by
$F_0(\cdot+U)$ changes matched factors to constants and the others to
$z_i/z'_i$ or its inverse. These are affine with leading coefficient
$\pm3/2$, a unit. For fixed $U$ the resulting terms have distinct
leading monomials on the supports $\omega+U$. By taking terms of
maximal size first, the degree bound implies that every nonzero
coefficient has $|\omega+U|\le a-|J|$ for every $U\in\pi_AK_1$.
Equivalently $|(\omega+A)+U|\ge|J|$. Therefore $|J|\le d$ as claimed.

## 3. Returning to the first digit

Assume $d<L$. Fix the $A$ inputs and any $(d+1)$-face in $B$.
For $i=0,1,2$ let $n_i$ be the difference between counts of the value
$w\equiv i\pmod3$ on the two parities of this face. The degree bound
and the sizes of the two classes give
$$
 n_0+n_1+n_2=0,\qquad |n_i|\le2^d\le Z/2,\qquad
 n_0+Zn_1+Z^2 n_2\equiv0\pmod{Q'}.
$$
The last sum is also divisible by three since $Z\equiv1\pmod3$.
Thus it vanishes modulo $Q$ itself. In particular
$$
 (n_0-n_2)+Z(n_1-n_2)\equiv0\pmod Q.
$$
The absolute value is at most $Z+Z^2<Q$, so equality holds over the
integers. A nonzero difference $n_0-n_2$ would have magnitude $Z$,
forcing $n_0=-n_2=\pm Z/2$ and $n_1=0$. This is incompatible with the
equality since $Z\ge4$. Thus all three counts vanish.

All such faces have zero alternating sum of $w$ modulo three.
Consequently $w\bmod3$ has $B$-degree at most $d$, also immediate if
there is no face of that dimension. By the balanced Walsh support of
Section 1 its $A$-degree is at most $d$ as well. But whenever at most
$d$ inputs from each part are present,
$$
 -d\le h-p\le d.
$$
This forces $w=0$ there since $L>d$. These inputs determine every
coefficient of a polynomial of degrees at most $d$ in the two parts
by inclusion–exclusion. This contradicts the first digit being nonzero.

Interchanging $A,B$ and $F,G$ negates $w$ without changing $V_1$.
This proves the other bound.
