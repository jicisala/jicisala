# Bounding the red count with a shorter initial test

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and its arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $|X|=a+b$ and suppose $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have integer multilinear degrees at most $a,b$, with integral $0\le h(S)\le|S|$. Let $A$ be the points with singleton exponent one, $p=|A|$ and $r(S)=|A\cap S|$.

**Theorem.** Let $m\ge1$ and $a\ge19m$. The following two tests imply $p\le a$.

* $h(S)=|S|$ on subsets of $A$ of size at most $a-m$.
* $h(S)\equiv r(S)\pmod2$ on all inputs of size at most $9m-1$.

In particular for $a=b\ge38$, agreement on all inputs of size through $a-2$ gives $p=a$ by exchanging factors. More generally at equal caps one can take $m=\lfloor a/19\rfloor$ for $a\ge19$ and test pure red and pure blue inputs through $a-m$ together with the indicated initial parities. The conclusion here concerns the number of points in each class. See the [two-degree argument](edge.md) for a further test giving equality on all inputs.

## 1. A count modulo a power of three

By the [level condition](../general/README.md#1-proof-of-the-reflection-lemma), $(-1)^h$ is a linear combination modulo three of the characters $\chi_I(S)=(-1)^{|I\cap S|}$ with $|I|=a$. Their coefficients sum to one by evaluation at the empty set. Thus
$$
 \sum_{S\subseteq X}(-1)^{h(S)}z^{|S|}
       \equiv(1-z)^a(1+z)^b\pmod3.
$$
By the second test this agrees with $(1-z)^p(1+z)^{a+b-p}$ through degree $9m-1$. If $p>a$, put $q=p-a$. Then $((1-z)/(1+z))^q$ agrees with one through degree $9m-1$. Its first nonconstant term has degree $3^{v_3(q)}$, by writing $q=3^e u$ with $3\nmid u$ and using $(1\pm z)^{3^e}=1\pm z^{3^e}$ in characteristic three. Hence $p\ge a+9m$.

## 2. Pure red averages

Suppose $p\ge a+9m$. Average $F$ over the $s$-subsets of $A$, obtaining $f(s)$. This is a polynomial of degree at most $a$, since an indicator monomial on a red $j$-set has average $\binom sj/\binom pj$. Put
$$
 P(s)=\sum_{j=0}^a\binom sj-f(s),\qquad c=a-m+1.
$$
The first test gives zeros $0,\ldots,c-1$, hence $P(s)=\binom sc Q(s)$ for a polynomial $Q$ of degree at most $m-1$. For $s>a$, both terms in $P$ are in $[0,2^s]$, so $|P(s)|\le2^s$.

Every red $(a+1)$-set has some improper reading on a subset of size $c$ through $a$. Indeed if all its proper subsets agree then vanishing of the coefficient on the whole set forces the value $2^{a+1}-1$, impossible. On a red $j$-set any error reduces the reading by at least $2^{j-1}$. Counting the expected number of such errors in a uniform red $(a+1)$-set gives
$$
                  1\le 2\sum_{j=c}^a\binom{a+1}j P(j)/2^j .         \tag{1}
$$

Interpolate $Q$ at the $m$ points $a+i$ for $D\le i<D+m$, where $D=8m$. At $j=a-r$ with $0\le r<m$, the magnitude of the Lagrange weight of $a+i$ is
$$
 L_i(r)=\frac{\prod_{D\le l<D+m,\ l\ne i}(l+r)}
                   {(i-D)!(D+m-1-i)!}.
$$
The sum of these magnitudes is at most $2^{m-1}\binom{10m-2}{m-1}$, since each numerator is a product of $m-1$ distinct positive integers at most $10m-2$. Also
$$
 \binom{a+1}j\frac{\binom jc}{\binom{a+i}c}
   =\binom m{r+1}\rho_i,\qquad
 \rho_i=\prod_{u=1}^{i-1}\frac{m+u}{a+1+u}.
$$
The quantity $2^i\rho_i$ decreases on this interval since $2(m+i)<a+1+i$. By the arithmetic-geometric mean inequality,
$$
 \rho_D\le \left(\frac{m+D/2}{a}\right)^{D-1}
         \le(5/19)^{8m-1}.
$$
Now bound the right side of (1) by inserting the interpolation and $|P(a+i)|\le2^{a+i}$. Since $2\sum_{r=0}^{m-1}2^r\binom m{r+1}=3^m-1$, the resulting upper bound is
$$
 (3^m-1) 2^{8m}\rho_D\, 2^{m-1}\binom{10m-2}{m-1}.
$$
Finally $\binom{10m-2}{m-1}\le\binom{10m}m/10\le26^m/10$. The first inequality follows by taking the ratio of the binomials. For the second use the probability of exactly $m$ successes in $10m$ independent trials with probability $1/10$, and $10(10/9)^9<26$. Thus the bound is at most
$$
           \frac{19}{100}\left(39936(5/19)^8\right)^m<1,
$$
contradicting (1). This proves the theorem.

## Checks

The [checker](redgap.py) verifies the scalar bounds by exact integer arithmetic and repeats the interpolation estimates at small parameter values. The proof above applies to all $m$.
