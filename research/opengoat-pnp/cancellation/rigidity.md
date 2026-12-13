# A larger uniqueness range around a fixed split

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this argument. It has not undergone peer review or formal verification.

Let $X=A\sqcup B$, $a=|A|$, $b=|B|$. Suppose $F,G$ take positive
integer values on subsets of $X$, with

$$
FG=2^{|S|},\qquad\deg F\le a,\qquad\deg G\le b .
$$

Degrees refer to the multilinear polynomial on membership indicators.
Write $F=2^h$, $S=I\cup J$ with $I\subseteq A$, $J\subseteq B$,
$i=|I|$, $j=|J|$, and put $F_0=2^i$, $G_0=2^j$.

**Theorem.** Suppose a positive even integer $L$ divides $h(S)-i$
for every $S$. If $\min(a,b)<3L/2$ or $\max(a,b)<2L$, then
$F=F_0$ and $G=G_0$.

In particular take $L=2\cdot3^{r-1}$ for any $r\ge1$.
Agreement of $F$ with $F_0$ modulo $3^r$ everywhere implies exact
agreement whenever $\min(a,b)<3^r$. This follows since the order of
$2$ modulo $3^r$ is $2\cdot3^{r-1}$. Indeed $4-1=3$, and cubing
$1+3^m u$ with $m\ge1$, $3\nmid u$ increases the valuation of its
difference from one by exactly one.

## Proof when $\min(a,b)<3L/2$

Exchange the factors and $A,B$ if necessary to assume $a\le b$.
The new exponent difference is the negative of the old one.
Write $h=i+Lz$ with integer $z$. Since $0\le h\le i+j$,
a positive $z$ requires $j\ge L$ and a negative one requires $i\ge L$.
If $a<L$, every set of size at most $a$ therefore has $z=0$.
These values determine $F$ by its degree cap.

Assume $a=L+s$ with $0\le s<L/2$, and put $q=2^L$. Then
$z\ge-1$ everywhere since $a<2L$. We first show that $z=0$
whenever $i<L$.

Suppose this fails. Fix an $I$ with $i<L$ on whose $B$-cube
$F-F_0$ does not vanish identically. Its degree is at most $a$,
so there is such a discrepancy with $j\le a$ by inclusion–exclusion.
Choose $J$ of minimum cardinality among discrepancies on all rows
$i<L$. Thus $L\le j\le a<2L$. At this $J$ the only possibilities
on those rows are $z=0,1$.

As a function of $I$, the coefficient of the $B$-monomial indexed
by $J$ in $(F-F_0)/(q-1)$ is

$$
 P(I)=\sum_{K\subseteq J}(-1)^{j-|K|}
             \frac{F(I,K)-2^i}{q-1}.
$$

It has degree at most $a-j\le s$. For $i<L$ all proper subsets
in the sum contribute zero, so $P(I)$ equals zero or $2^i$.
The polynomial is nonzero and hence $P(R)\ne0$ for some $R\subseteq A$
with $|R|\le s$. Keep $R$ present and vary $s+1$ further coordinates
in $A$, fixing all others absent. There are enough coordinates
because $2s+1<L\le a$, using that $L$ is even.
Since $|R|+s+1<L$, all values on this face divided by $2^{|R|}$
are integers. The empty free subset gives one and all nonempty
free subsets give even values. The top alternating sum is odd,
contradicting degree at most $s$.

We now have $F=F_0$ whenever $i<L$. Every monomial of $F-F_0$
therefore contains at least $L$ variables in $A$, by inclusion–exclusion.
The same holds for $G-G_0$ by the product identity. For fixed $I$
the $B$-degrees of $F$ and $G-G_0$ are consequently at most
$s$ and $b-L$ respectively.

No positive $z$ can remain. Otherwise fix $I$ and take $J$
inclusion-minimal with $z>0$. It has at least $L$ elements.
Keep all but $s+1$ elements of $J$ present, vary the others and fix
the elements of $B\setminus J$ absent. The top alternating sum of
$F$ on this face vanishes. The value at the full set is bounded by
the sum of the $2^s$ opposite-parity values, each at most $2^i$ by
minimality. This contradicts $F(I,J)\ge2^{i+L}$.

Finally suppose some row $I$ has a negative discrepancy, so $i\ge L$.
Only $z=0,-1$ remain. On that row

$$
 E(J)=\frac{2^i-F(I,J)}{2^i-2^{i-L}}
$$

is a nonzero Boolean function of degree at most $s$. Choose
$J_0\subseteq B$ with $|J_0|\le s$ and $E(J_0)=1$.
The product gives

$$
 G(I,J)-2^j=(q-1)2^j E(J).
$$

Keep $J_0$ present and vary the other $b-|J_0|$ coordinates in $B$.
After dividing the last display by $(q-1)2^{|J_0|}$, the empty free
subset gives one while all other values are even. Its top
alternating sum is odd, contradicting the degree bound $b-L$
since $|J_0|<L$. This completes the first case.

## Proof when $\max(a,b)<2L$

Again put $q=2^L$ and $z=(h-i)/L$. Now $z$ can take only the
values $-1,0,1$. The two tables

$$
 U=(F-F_0)/(q-1),\qquad V=(G-G_0)/(q-1)
$$

have integer entries, since $q-1$ divides each difference of two
powers of two whose exponents agree modulo $L$. As $q\equiv1\pmod3$,
the three possibilities for $z$ give

$$
 U(S)\equiv(-1)^i z(S),\qquad
 V(S)\equiv-(-1)^j z(S)\pmod3.
$$

Thus $U\equiv-\chi_X V\pmod3$ with $\chi_T(S)=(-1)^{|T\cap S|}$.
These characters form a basis modulo three, since distinct
characters are orthogonal and each squared norm is $2^{|X|}$.
As $x_i=(1-\chi_{\{i\}})/2$, the expansion of $U$ involves only
characters of size at most $a$. The expansion of $\chi_X V$ uses
only characters of size at least $n-b=a$, where $n=|X|$, because
multiplication by $\chi_X$ complements the index. Hence
$U(X\setminus S)\equiv(-1)^a U(S)$, so
$z(X\setminus S)\equiv z(S)$ modulo three. This is exact equality
since the three possible values are distinct modulo three.
If $z(S)=1$, both $S$ and its complement contain at least $L$
members of $B$. If $z(S)=-1$, both contain at least $L$ members of
$A$. Either alternative contradicts $\max(a,b)<2L$.

## Extension of the first case to odd $L\ge5$

The proof for $\min(a,b)<3L/2$ uses evenness only to ensure that
$2s+1<L$. For odd $L$ the extra case is $L=2s+1$ with $s\ge2$.
The odd alternating sum argument for $P$ still applies whenever
$|R|<s$. Hence suppose $P$ vanishes through size $s-1$. It has only
degree-$s$ monomials with coefficients zero or $2^s$. Call the
$s$-sets with nonzero coefficients active.

Fix an active $R$. Since $s+2<L$, each $(s+1)$-set containing $R$
contains exactly two active sets, and each $(s+2)$-set containing
$R$ contains exactly four. These counts follow by evaluating $P$
and dividing by $2^s$. More generally each $(s+1)$-set contains
either zero or two active sets.

Each $x\in A\setminus R$ therefore has a unique $f(x)\in R$ such
that replacing $f(x)$ by $x$ gives another active set. Suppose
$x,y$ are distinct and $f(x)=f(y)=w$. Among the four active sets in
$R\cup\{x,y\}$, the fourth besides $R$ and these two replacements
must contain both $x,y$ and omit two members of $R$. Delete one of
the omitted members different from $w$. The resulting $(s+1)$-set
contains only that fourth active set, a contradiction. Thus $f$ is
injective, impossible since $|A\setminus R|=L>s$. This closes the
extra case.
