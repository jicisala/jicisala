# A seven-coordinate test for a quintic factor

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Suppose $|X|=5+b$, $b\ge5$, and at each subset $S$ we have
$$
 F(S)=2^{h(S)},\quad G(S)=2^{|S|-h(S)},\quad
 h(S)\in\{0,\ldots,|S|\},\quad \deg F\le5,\quad\deg G\le b
$$
over the integers. A split means $h(S)=|S\cap A|$ everywhere for
some five-element $A$.

**Theorem.** A split exists if and only if there is a pair $i,j$ of
distinct coordinates such that
$$
 h(T\cup\{i,j\})\equiv h(T)+1\pmod6
 \quad\text{whenever } T\subseteq X\setminus\{i,j\},\quad |T|\le5. \tag{1}
$$
In particular, **one complementary pair of columns in the common
top support suffices**, without restrictions on the other columns,
the number of coordinates or the amount of cancellation.

Here the common top support consists of the five-sets $I$ with both
$[x_I]F\ne0$ and $[x_{X\setminus I}]G\ne0$ in the multilinear
membership variables. The columns at $i,j$ are complementary if
every such $I$ contains exactly one of them. The
[whole-pair congruence](../uniform/matching.md#1-which-rows-control-the-residues)
then gives (1). The same implication holds if the columns are
complementary just on the smaller row family $\mathcal D$ of that proof.

For necessity choose one coordinate of each color in a split.
We prove sufficiency in two steps. The first step recovers an
integer identity on all inputs from (1). The second uses the
[quartic theorem](proof.md).

## 1. A nonnegative family of five-sets

Put $Y=X\setminus\{i,j\}$, $F_0(T)=F(T)$, $F_1(T)=F(T\cup\{i,j\})$
for $T\subseteq Y$. Define
$$
 P=2F_0-F_1 .
$$
This table has degree at most five, and $F_1-F_0$ has degree at most
four since every contributing monomial uses a removed coordinate.
Thus at a five-set $K\subseteq Y$ the coefficient of $P$ equals
$f_K=[x_K]F$.

Since two has order six modulo 63, condition (1) implies $63\mid P(T)$
through rank five. If $|T|\le4$, both powers have exponents between zero
and six, with $h(T)+1$ between one and five. Congruence forces equality.
If $|K|=5$, the exponent ranges are $1,\ldots,6$ and $0,\ldots,7$,
giving $P(K)\in\{0,63,-126\}$. Since $P$ vanishes at every proper
subset, $P(K)=f_K$. But the alternating sum for $f_K$ gives
$$
 f_K\ge16-\left(1+\binom52 4+\binom54 16\right)=-105.
$$
Indeed the sixteen odd subsets each contribute at least one.
Therefore
$$
 P(T)=63q(T),\qquad
 q(T)=\#\{K\in\mathcal E:K\subseteq T\},\qquad
 \mathcal E=\{K\subseteq Y:|K|=5,\ f_K=63\}. \tag{2}
$$

## 2. Why 32 exceptional sets cannot occur

Suppose $\mathcal E$ is nonempty. The
[quintic height bound](../mixed/eleven.md) gives $h\le11$.
The [reflection law](../general/README.md) at cap five is
$h(S^c)\equiv h(S)+5-2r(S)\pmod6$, where $r$ counts deletions
changing exponent parity. In particular $h(X)$ is five or eleven.

Now $P(Y)>0$ is a multiple of 63. Thus $1+h(Y)$ exceeds $h(X)$
by a positive multiple of six, and $1+h(Y)\le12$.
Necessarily $h(X)=5$, $h(Y)=10$ and $q(Y)=32$.
For every $q(T)>0$ the exponent gap is exactly six since a gap
of at least twelve would give $P(T)\ge4095>63\cdot32$.
Consequently
$$
 F_1(T)=q(T),\qquad F_0(T)=32q(T) \qquad(q(T)>0). \tag{3}
$$

For $u\in Y$, the number of members of $\mathcal E$ avoiding $u$ is
$q(Y\setminus\{u\})$. If positive it equals $F(X\setminus\{u\})$
by (3), and is at most 32. Reflection at the singleton therefore
gives 16 for a red coordinate and 32 for a blue one. Call vertices
in some but not all members varying. Each varying vertex is red and
belongs to exactly 16 members. If $5-d$ vertices are common to all
members, counting incidences shows there are $2d$ varying vertices.
We have $1\le d\le5$ since the 32 members are distinct.

For distinct varying vertices $u,v$ let $m_{uv}$ count members
avoiding both. When positive, this is $F(X\setminus\{u,v\})$.
For first exponents zero, one and two on the red pair, the residues
of the complementary exponent modulo six are respectively one,
zero and three. Hence
$$
 m_{uv}\in\{0,1,2,8\}.
$$
For fixed $u$ every member avoiding $u$ avoids exactly $d-1$
other varying vertices. Thus
$$
 \sum_{v\ne u}(8-m_{uv})=8(2d-1)-16(d-1)=8
$$
where $v$ ranges over varying vertices. Each deficit is zero, six,
seven or eight. Exactly one deficit is eight and all others vanish.

So the varying vertices are paired. For each such pair every member
contains at least one endpoint, and the two incidence counts sum to 32.
Every member therefore contains exactly one endpoint per pair. The 32
distinct members require $2^d\ge32$, whence $d=5$. All choices of
one endpoint from each pair occur.

Take two disjoint members $K,L$. For every $T\subseteq L$, exactly
$2^{|T|}$ members lie inside $K\cup T$. Formula (3) gives
$F(K\cup T)=32\cdot2^{|T|}$. The coefficient at $L$ on this face
is 32. It must also equal $f_L$ since no monomial properly containing
$L$ has degree at most five. This contradicts $f_L=63$.

## 3. Exact deletion and lifting

We have proved $P=0$, so adding both coordinates doubles $F$
exactly. The product relation shows it doubles $G$ too.
Identify the two indicators with a single bit $z$ and multilinearize.
The resulting tables are $(1+z)F_0$ and $(1+z)G_0$. Identification
does not raise degree, so the coefficients at $z$ have integer
degrees at most four and $b-1$. The quartic theorem gives a split
on $Y$.

For completeness, the lift can be applied even if we started only
with (1). No five-set omitting both coordinates can have a nonzero
top coefficient of $F$ since $\deg F_0\le4$. Similarly no top
monomial of $G$ omitting both can be nonzero. A common row must
therefore contain precisely one member of the pair.

If the common row matrix has constant columns, delete them by
[exact coordinate deletion](../general/recovery.md#5-which-coordinates-can-be-removed).
Each deleted coordinate contributes a factor $1+x_v$ to its assigned
table and is absent from the other. Thus the common rows of the smaller
problem are exactly the restrictions of the original rows. If a red
constant column is removed, the remaining first cap is at most four,
and the quartic or [smaller-cap theorem](../general/direct.md)
finishes the proof. Otherwise only blue constants have been removed.
The chosen pair persists, as does the split on the other coordinates
by restriction. The second cap is now some $b'\ge1$.

Match just the chosen pair in the full common support. The residual
caps are $4,b'-1$ (with $b'=b$ if there were no deletions), and the
residual split holds over the integers. The
[residual-four lifting theorem](../unpaired/lift4.md) now recovers
the exact split, and restoring any constant coordinates preserves it.

## 4. Scope

This improves the earlier modular reduction at cap five. We have
not shown that a qualifying pair must exist. Any quintic counterexample
must provide, for **every** pair, a witness to failure of (1) on at
most seven coordinates including the pair. In particular its
common row family cannot contain complementary columns.

The elementary checks on powers, counts and the last contradiction
are reproduced by [five.py](five.py). The quartic proof and the
earlier lifting theorem have separate reproduction instructions.
