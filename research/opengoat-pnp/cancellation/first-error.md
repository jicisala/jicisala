# The first error forces many nonzero products

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this argument. It has not undergone peer review or formal verification.

Use the notation of [the main note](README.md). Suppose the pair is nonstandard. Let $A_0$ consist of the doubled singletons of $F$, put $p(S)=|A_0\cap S|$, and let $k$ be the smallest size of a set on which $h(S)\ne p(S)$. Such a set exists, since $h=p$ would force $|A_0|=a$ by the two degree caps.

**Theorem.** In every dimension the following alternatives hold.

* If $t=(-1)^h$ is not a character, then $|\mathcal C|\ge 2^k-1$ and $M\ge\lceil 2(2^k-2)/3\rceil$.
* If $t$ is a character, let $j$ be the minimum $3$-adic valuation among nonzero values of $F-2^p$. Then $|\mathcal C|\ge2^k$ and

$$
 M\ \ge\ \min_{0\le x\le 2^k-1,\ x\in\mathbb Z}
 \max\left(3^{2j}x,\ 2\cdot3^{2j}(2^k-1-x)-1\right).
$$

In particular, if all members of the binary affine hull of $\mathcal C$ have weight $a$, then **$M\ge20$**. Under that same hypothesis and character parity, **$M\ge189$**.

## Proof

For a nonzero function $u$ on the $n$-cube over $\mathbb F_3$ that vanishes on sets smaller than $k$, at least $2^k$ Walsh coefficients are nonzero. Indeed view the Walsh transform as a function of its frequency variable and multiply by the full parity character. The resulting polynomial has degree at most $n-k$, because a summand from $S$ now has character indexed by $X\setminus S$. It is nonzero by invertibility. A nonzero multilinear polynomial of degree $d$ is nonzero on at least $2^{n-d}$ points. Fix the variables outside any maximal-degree monomial arbitrarily. Its coefficient survives, so at least one assignment inside it works.

If $t$ is not a character, use $u=t-\chi_{A_0}$ modulo three. Its transform is supported on $\mathcal S\cup\{A_0\}$ with $\mathcal S\subseteq\mathcal C$. Thus $|\mathcal C|\ge2^k-1$. As each negative product has magnitude at least two, the number of nonzero products is at most $M+1+\lfloor M/2\rfloor$. This proves the first assertion.

Otherwise $t=\chi_{A_0}$ by the singleton values and $|A_0|=a$ by reduction modulo three. Use $u=(F-2^p)/3^j$ modulo three. Its Walsh support is contained in $\mathcal C$ by the [first nonzero residue argument](rank.md). Select any $2^k-1$ nonzero frequencies other than $A_0$ in this support. At each such $I$, the Walsh coefficients of $F$ and $H$ have valuation exactly $j$ and sum to zero modulo $3^{j+1}$ by the same argument. Since $(-1/2)^a$ and $(-1/2)^b$ are both one modulo three,

$$
 c_I d_I/3^{2j}\equiv-1\pmod3.
$$

If $x$ selected products are negative, they contribute at least $3^{2j}x$ to $M$. Each other selected product contributes at least $2\cdot 3^{2j}$ to the positive total $M+1$. This proves the second assertion, with $j\ge1$.

Finally, in the constant-weight affine hull case, [Section 1 of the paired-coordinate proof](low-rank.md) shows that any subset of size at most four has $h=p$. It consists of at most four singles alone or at most two singles together with whole pairs, after deleting constant positions. Thus $k\ge5$. In the first case the numerical bound is twenty. In the second, choose just 31 nonzero frequencies other than $A_0$. For $x\ge21$ the negative bound gives $M\ge189$. For $x\le20$ the positive bound gives $M\ge197$. This proves both stated corollaries.
