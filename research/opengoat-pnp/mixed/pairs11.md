# A two-point criterion for caps five and six on eleven coordinates

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed this proof and checked the integer certificates.
The result has not undergone peer review or formal verification.

Let $X$ have eleven elements and take integral $0\le h(S)\le|S|$.
Write $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$, with multilinear degrees
at most five and six respectively. Let $A=\{i:h(\{i\})=1\}$ and
$p=|A|$.

**Theorem.** Suppose $h(e)=|e\cap A|$ for every pair $e$. Then
$p=5$ and $h(S)=|S\cap A|$ for every subset $S$ of $X$. The hypothesis
places no restriction on the values on the complements of pairs.

## Complement states

Use $S^c=X\setminus S$ and $V^c(S)=V(S^c)$. Set
$i=|S\cap A|$, $j=|S\setminus A|$, $k=i+j$, $x=h(S)$ and
$y=h(S^c)$. The [reflection calculation](../general/README.md)
gives
$$
 p\equiv5\pmod3,\qquad y\equiv x+5-2r\pmod6,
$$
where $r$ counts the deletions that change exponent parity. Thus
$p\in\{2,5,8,11\}$ and $x+y$ is odd. Through $k=2$ we have
$x=i$. For $k\le3$ the number $o$ of odd exponents among the immediate
predecessors is zero for $k\le1$, $i$ for pairs, and $ij$ for triples,
since exactly the mixed pairs are odd. Therefore $r=o$ for even $x$
and $r=k-o$ for odd $x$ in these ranks.

Choose the member with $k\le5$ in each complementary pair. For a
current upper bound $H\ge8$ on all exponents, use the states
$(i,j,x,y)$ above with $0\le x\le k$, $0\le y\le\min(H,11-k)$.
Impose the odd sum, the given initial values through pairs, and the
reflection congruence through triples. The number of complementary
pairs in state $(i,j,x,y)$ is denoted by $z_{ijxy}$. At fixed $i,j$,
the sum over $x,y$ equals $\binom pi\binom{11-p}j$. The total mass
is 1024.

## Degree equations

Set $R=F+F^c$ and $T=G-G^c$. The top terms cancel, so the respective
degree caps are four and five. The checker uses

$$
\begin{array}{c|rrrrrrrr}
V & F & G & F^2 & R^2 & RF & RT & TF & RG\\
\hline
\text{degree cap} & 5 & 6 & 10 & 8 & 9 & 9 & 10 & 10
\end{array}
$$

For $0\le a\le p$, $0\le b\le11-p$ with $a+b$ plus the cap less
than eleven, include a row with right side zero and entry
$$
 (-1)^k\left[\binom ia\binom jb V(S)
 -\binom{p-i}a\binom{11-p-j}b V(S^c)\right].
$$
Indeed, the multiplier $\binom ia\binom jb$ is a polynomial of
degree at most $a+b$ on the cube. Its product with $V$ has no
full monomial, so the alternating sum is zero. The opposite signs
reflect the odd size of $X$. All entries are determined by the state.

## The twelve integer inequalities

Write the necessary equations, including the fixed totals, as $Mz=d$.
For any integer row weights $w$ and any indicator vector $c$,
nonnegativity and total mass give
$$
 10^{14}cz\le wd-1024\min_l\big((wM)_l-10^{14}c_l\big).
$$
The [checker](pairs11.py) evaluates the right side for the
[supplied weights](pairs11.json) in integers. Linear programming was
used to find candidate weights. No optimization claim is required.

Start with $H=11$. For each of the first three bound columns below,
the indicator counts states with $y=H$. An integer numerator below
$10^{14}$ implies that no such state occurs, and the bound on all
exponents decreases by one since $x\le5$. A dash means the test is
not needed. At the final $H$, the indicator counts states where
$x\ne i$ or $y\ne5-i$.

| $p$ | $H=11$ | $H=10$ | $H=9$ | Final $H$ | Final numerator |
|---:|---:|---:|---:|---:|---:|
| 2 | — | — | — | 11 | −354053364567457084 |
| 5 | 2395937716499 | 6535534977986 | — | 9 | 134563695 |
| 8 | 20859904855337 | 25507155877027 | 44431161562387 | 8 | −30582370379747399 |
| 11 | 80242388368695 | 99913772499763 | 44181406984112 | 8 | −145663964001271764 |

The negative final bounds exclude their cases. At $p=5$ the final
integer count lies in $[0,134563695/10^{14}]$, hence is zero.
The asserted formula follows on both members of every complementary
pair.

Run `python -B pairs11.py` with Python 3.10 or later in the directory
containing the checker and the JSON file. Only the standard library
is used.
