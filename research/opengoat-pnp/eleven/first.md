# The first rank with a parity difference

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

**Setting.** Let $n=a+b$. Compare two exponent tables $h,h'$ on $X$, $|X|=n$. For each table require $0\le h(S)\le |S|$ integral, and $F=2^h$, $G=2^{|S|-h}$ of multilinear degrees at most $a,b$ respectively. In this note the identity and its support bounds need the degrees only modulo three. The final application to five reds uses the full integer hypotheses.

Write $e(S)=(-1)^{h(S)}-(-1)^{h'(S)}$ in $\mathbb F_3$. Suppose that $D$ is a smallest set with $e(D)\ne0$, and put $d=|D|$. Then $d\le\min(a,b)$ and for every $T\subseteq D$ we have
$$
 \sum_{U\subseteq X\setminus D} e(T\cup U) z^{|U|}
 = e(D)(-z)^{d-|T|}(1-z)^{a-d}(1+z)^{b-d}. \tag{1}
$$

Consequently at least $2^d$ sets of size $d$ differ in parity. This is a bound on the number of discrepancies on the **first** such rank. At any rank $d+j$, the same bound holds when the coefficient of $z^j$ in $(1-z)^{a-d}(1+z)^{b-d}$ is nonzero modulo three.

## Proof

Write $\chi_I(S)=(-1)^{|I\cap S|}$. The sign function of each table equals $F$ modulo three and also equals $\chi_X G$ there. Its Walsh expansion therefore uses only level $a$, since these two expressions have levels at most $a$ and at least $n-b$ respectively. The same is true of their difference $e=\sum_{|R|=a}c_R\chi_R$.

For $I\subseteq D$ put $C_I=\sum_{R\cap D=I} c_R$. Restricting to subsets of $D$ leaves only the nonzero value at $D$. Walsh inversion on $D$ gives
$$
 C_I=2^{-d}e(D)(-1)^{|I|}.
$$
Every one of these coefficients is nonzero. The cases $I=D$ and $I=\varnothing$ imply $d\le a,b$.

For a character with $R\cap D=I$, summing over the outside vertices gives
$$
 \chi_I(T)(1-z)^{a-|I|}(1+z)^{b-d+|I|}.
$$
Multiply by $C_I$, sum over $I$, and factor out $2^{-d}e(D)(1-z)^{a-d}(1+z)^{b-d}$. Each vertex in $T$ contributes $(1-z)+(1+z)=2$. Each vertex of $D\setminus T$ contributes $(1-z)-(1+z)=-2z$. This is (1). Taking the coefficient at degree $d+j-|T|$ gives the rank bound, since the $2^d$ possible intersections with $D$ are disjoint classes.

## Equality on the first rank

If equality holds, the sets of size $d$ with a parity difference are precisely the transversals of $d$ disjoint pairs. In other words each such set chooses one endpoint from every pair. When $h'(S)=|S\cap A|$ for a fixed $a$-set $A$, each pair has one endpoint in $A$ and one outside.

To prove this, write $C_J^*$ for the unique discrepant set with $C_J^*\cap D=D\setminus J$. Its value of $e$ is $(-1)^{|J|}e(D)$. For every $(d-1)$-set $L\subseteq X$, the sum of $e(S)$ over $d$-sets $S\supset L$ is zero. This follows by summing (1) for any smallest discrepant set containing $L$, using the two possible intersections that contain $L$. If none contains $L$ the result is immediate.

Write $C_{\{i\}}^*=(D\setminus\{i\})\cup\{v_i\}$. If $v_i=v_j$ for two distinct indices, the $(d-1)$-set $(D\setminus\{i,j\})\cup\{v_i\}$ has two extensions contributing $-e(D)$ each. Its only other possible nonzero contribution is $+e(D)$ from $C_{\{i,j\}}^*$. Neither sum vanishes modulo three. Thus the $v_i$ are distinct.

Induct on $|J|$ to prove $C_J^*=(D\setminus J)\cup\{v_i:i\in J\}$. For $\ell\in J$, take $L=(D\setminus J)\cup\{v_i:i\in J\setminus\{\ell\}\}$. Among the known sets with fewer than $|J|$ replacements only $C_{J\setminus\{\ell\}}^*$ contains $L$. The only other possible extension with nonzero value is $C_J^*$. It must therefore contain $L$. Varying $\ell$ proves the claim. Against a fixed split, $e(S)=(-1)^{|S\cap A|}$ wherever nonzero, so replacing $i$ by $v_i$ reverses that sign and exchanges colors.

There is a related minimum-volume theorem for ordinary combinatorial trades in [Hwang's work on trades](https://www.sciencedirect.com/science/article/pii/037837588690131X). Here the cancellation equations are over $\mathbb F_3$, and (1) also controls the higher ranks. The argument above is self-contained.

## A test with any number of blue vertices

Suppose $a=5$, $b\ge5$, and exactly five singleton exponents are one. Let $A$ be those five vertices. Count the sets of size $j$ on which $h(S)$ and $|S\cap A|$ have opposite parity. If the counts for $j=2,3,4,5$ are at most $3,7,15,31$ respectively, **the integer split follows**.

Indeed the reference table $h'(S)=|S\cap A|$ satisfies both caps. Formula (1) rules out a first parity difference at any rank up to five, and $d\le5$ rules out a later one. By the [five-active-coordinate exclusion](../frontier/active5.md), character parity with a side of size five implies $h(S)\equiv |S\cap A|\bmod6$. On inputs of size at most five the two exponents must therefore coincide. The multilinear polynomial $F$ has degree at most five, so these inputs determine every coefficient by inclusion-exclusion. This proves the split.

The identity needs two tables at the **same caps**. When the number of red singleton exponents is different from $a$, the proposed red split need not have these caps, and the last comparison does not apply.
