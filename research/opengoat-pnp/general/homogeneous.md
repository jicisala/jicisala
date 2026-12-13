# Homogeneity and the first possible defect

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed the proof. This note has not undergone peer review or formal verification.

Let $X$ have $n=a+b$ elements. Suppose $F,G$ are positive integer tables with
$F(S)G(S)=2^{|S|}$, of multilinear degrees at most $a,b$ in the membership
indicators $x_i$. Write $z_i=1+x_i$ and $z_I=\prod_{i\in I}z_i$.

**Conclusion.** If both polynomials are homogeneous in the $z_i$, there is an
$a$-element set $A$ such that $F=z_A$ and $G=z_{X\setminus A}$. If only
$F$ is known to be homogeneous in the $z_i$, the same conclusion holds
whenever $a\le3$ or $b\le8$. More generally, in the latter setting a first discrepancy
on a set of size $k$ would require

$$
k\ge4,\qquad k\text{ even},\qquad a\ge k,\qquad b\ge2k+1.
$$

These are extra hypotheses and necessary conditions. The argument does not
establish homogeneity from the degree bounds.

## 1. Coefficients and complementary faces

On the Boolean cube the degree of $FG$ after multilinearization is $n$,
since $FG=z_X$. Hence both degree bounds are attained. Assume $F$ is
homogeneous in the shifted variables and write

$$
F=\sum_{|I|=a} c_I z_I,\qquad \sum_I c_I=F(\varnothing)=1.
$$

Define $A=\{i:F(\{i\})=2\}$ and $B=X\setminus A$. Singleton values are
either 1 or 2. The coefficient of $x_i$ in $F$ is $\sum_{I\ni i}c_I$,
so summing these coefficients gives $|A|=a$. In particular $F$ agrees
with $z_A$ on the empty set and singletons.

Let $d_R$ be the coefficient of $x_R=\prod_{i\in R}x_i$ in $F-z_A$.
By counting how many one-element extensions fit into an $a$-set,

$$
\sum_{i\notin R}d_{R\cup\{i\}}=(a-|R|)d_R. \tag{1}
$$

Suppose there is a discrepancy and let $k$ be the smallest size of a set
where $F(S)\ne z_A(S)$. Then $2\le k\le a$, all $d_R$ with $|R|<k$
vanish, and for $|S|=k$ we have $d_S=F(S)-2^{|S\cap A|}$. Summing (1)
over all $(k-1)$-sets gives $\sum_{|S|=k}d_S=0$.

On the complement of $S$, each $z_I$ has value
$2^a\prod_{i\in I}(1-\mathbf 1_{i\in S}/2)$. Consequently

$$
(F-z_A)(X\setminus S)=2^a\sum_{R\subseteq S}(-1/2)^{|R|}d_R. \tag{2}
$$

For $|S|<k$ the right side vanishes. If $|S|=k$, put
$r=|A\cap S|$, $s=k-r$. Then

$$
F(S)=2^r+d_S,\qquad
F(X\setminus S)=2^{a-k}\big(2^s+(-1)^k d_S\big). \tag{3}
$$


## 2. Every first discrepancy is balanced

Both $2^r+d_S$ and $2^s+(-1)^k d_S$ are positive integer powers of two,
say $2^t$ and $2^u$, by (3) and the product identity. A sum of two powers
of two determines the unordered pair of exponents, including the case of
equal exponents, by binary expansion.

For even $k$ the equation $2^t+2^s=2^u+2^r$ shows that $d_S\ne0$ forces
$r=s$ and $t=u$. For odd $k$ the equation $2^t+2^u=2^r+2^s$ shows that
each nonzero discrepancy is $d_S=2^s-2^r$.

Odd $k$ is impossible. Choose a discrepant set and delete an element from
the smaller of its two parts if that part is nonempty, and any element
otherwise. The resulting $(k-1)$-set $R$ has a difference in part sizes
of at least two, since $k\ge3$ is odd. All one-element extensions have
the same majority part. Their nonzero discrepancies therefore have the
same sign, with at least one nonzero, contradicting (1).

## 3. The other factor

Write $Q=G-z_B$. Then $Q$ vanishes on all sets with fewer than $k$
elements or fewer than $k$ missing elements by (2) and the product
identity. For a $k$-set, either $d_S=Q(S)=0$ or $r=s=k/2$. In that case

$$
d_S+Q(S)=F(S)+G(S)-2\cdot2^{k/2}
        =\frac{(F(S)-2^{k/2})^2}{F(S)}>0.
$$

Since $\sum_{|S|=k}d_S=0$, this proves

$$
C:=\sum_{|S|=k}Q(S)>0. \tag{4}
$$

If $G$ is also homogeneous in the shifted variables, equation (1)
applied to $G-z_B$ instead gives $C=0$, a contradiction. This proves
the two-factor assertion.

With only the degree cap on $G$, (3) and balance imply
$F(X\setminus S)=2^{a-k}F(S)$ on discrepant $k$-sets. Therefore on
**all** $k$-sets

$$
Q(X\setminus S)=2^{b-k}Q(S). \tag{5}
$$

Indeed both sides vanish on nondiscrepant sets. Consider

$$
P(p)=\sum_{S\subseteq X} Q(S)p^{|S|}(1-p)^{n-|S|}.
$$

This is the multilinear polynomial of $Q$ evaluated with each $x_i=p$,
so its degree is at most $b$. By (4) and (5), its first nonzero term at
$p=0$ is $Cp^k$, and its first nonzero term at $p=1$ in the variable
$1-p$ is $2^{b-k}C(1-p)^k$. Thus $p^k(1-p)^k$ divides a nonzero
polynomial of degree at most $b$, implying $b\ge2k$. In case $b=2k$
the quotient would be constant, forcing $C=2^kC$, impossible. Hence
$b\ge2k+1$, as claimed. Exchanging the roles gives the symmetric result.

## 4. Excluding first discrepancies on pairs

Suppose $k=2$. By balance, every discrepant pair joins $A$ to $B$.
Its baseline value is 2, so its coefficient in $F-z_A$ is $-1$ or 2.
Take an endpoint of any discrepant pair. The coefficients of its incident
pairs sum to zero by (1), so at least two incident coefficients equal $-1$.
Let $S$ consist of this endpoint and the other endpoints of two such pairs.
The latter lie in the same part, so the third pair has coefficient zero.
Thus $D=\sum_{R\subset S,\,|R|=2} d_R=-2$.

Put $r=|S\cap A|$, $s=|S\cap B|$ and $e=d_S$. Direct evaluation and (2) give

$$
F(S)=2^r+D+e,\qquad
2^{3-a}F(X\setminus S)=2^s+2D-e.
$$

Since $\{r,s\}=\{1,2\}$, these two positive quantities sum to
$6+3D=0$, a contradiction. Thus $k\ge4$, and the bounds above imply
$a\ge4$ and $b\ge9$ for any counterexample with $F$ homogeneous.
