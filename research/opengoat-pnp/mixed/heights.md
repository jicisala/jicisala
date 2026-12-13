# Height bounds from rank means

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed this proof and the exact arithmetic checker.
The results have not undergone peer review or formal verification.

Let $a\ge1$ and suppose $F(S)=2^{h(S)}$ has multilinear degree at
most $a$ on the subsets of a finite set. The exponents are integers
in $[0,|S|]$. Write $h=\max_S h(S)$ and $N$ for the number of
coordinates on which $F$ depends. There is no assumption on the quotient
$2^{|S|}/F(S)$.

**Theorem.** For every $a$,
$$
 2^h\le320\max_{0\le s\le a}
 \frac{(10a(a-s+3/2))^s}{s!}
 \le320\exp\big((a+3/2)W(10a)\big),                       \tag{1}
$$
where the maximum is over integers and $W(x)>0$ solves
$W(x)e^{W(x)}=x$. In particular,
$$
 h\le a\log_2\!\left(\frac{10a}{\ln a}\right)+o(a).
$$
This gives an explicit linear term in the earlier
[degree bound](../general/degree-bound.md).

The following finite bounds use a separate choice of nodes. They
include a sharpness statement for a real polynomial relaxation,
described in Section 3.

| Degree cap | Height cap | Active-coordinate cap | Dimensions checked | Witness dimension for the relaxation |
|---:|---:|---:|---:|---:|
| 6 | 14 | 5,017 | 58 | 14 |
| 7 | 17 | 14,385 | 81 | 17 |
| 8 | 21 | 41,053 | 107 | 43 |
| 9 | 25 | 110,769 | 137 | 49 |
| 10 | 29 | 287,061 | 171 | 55 |
| 11 | 34 | 744,067 | 208 | 67 |
| 12 | 38 | 1,819,884 | 250 | 71 |

## 1. Interpolation near both ends

Write $M=2^h$. Choose an inclusion-minimal set $Y$ attaining $M$,
and put $m=|Y|$. The earlier degree bound gives $m\le 2a^2$ and
$N\le2^a a h^2/(h+1)$. On subsets of $Y$, let $P(k)$ be the mean
of $F$ on rank $k$. It has degree at most $a$ in $k$, since a monomial
on $j$ bits has mean $\binom{k}{j}/\binom{m}{j}$. We have
$$
 P(m)=M,\qquad 1\le P(k)\le\min(2^k,M/2)\quad(0\le k<m).
$$

If $m\le5a$, the coefficient bound $3^j$ from the earlier note gives
$$
 M\le\sum_{j=0}^a\binom mj3^j
 \le\sum_{j=0}^a(15a)^j/j!\le(15/14)(15a)^a/a!.
$$
The last inequality sums a geometric majorant backwards from the
last term. This proves (1)'s first inequality with $s=a$.

For $m>5a$ put
$$
 r=\max\left(0,\left\lfloor\frac{m-2a-1}{4a}\right\rfloor-1\right),
 \qquad d=a-r,\qquad s=d-1.
$$
Interpolate at $a+1$ integer nodes in two groups,
$$
 2j\quad (0\le j\le s),\qquad m-g_i\quad (0\le i\le r),
 \qquad g_i=1+4i^2.
$$
Here $r<a/2$ and $m\le4a(r+2)+2a$. If $r\ge1$, then
$m\ge4a(r+1)+2a+1$, so
$$
 m-g_i-2s\ge4d(r+1)\ge g_i.
$$
If $r=0$, we still have $m-1-2s\ge3a$. Thus the nodes are distinct,
and each factor $g_i/(m-g_i-2j)$ is at most one.

The contribution of the first group at $m$, bounded in absolute
value using $P(2j)\le4^j$, is at most
$$
 \sum_{j=0}^s\frac{4^j(m/2)^s}{j!(s-j)!}
 =\frac{(5m/2)^s}{s!}
 \le\frac{(10a(a-s+3/2))^s}{s!}.                              \tag{2}
$$

## 2. Weights of the last nodes

We show that the sum of positive weights in the second group is
less than $319/160$. Since $P$ is nonnegative and is at most $M/2$
on these nodes, (2) then bounds at least $M/320$.

If $r=0$ the only weight in this group is at most
$\exp(d/(m-1-2s))\le e^{1/3}<319/160$. Assume $r\ge1$. The weight
of $m-g_i$ has sign $(-1)^i$. The part of its absolute value coming
from the first group of nodes satisfies
$$
 \prod_{j=0}^s\frac{m-2j}{m-g_i-2j}
 \le \exp\left(\frac{d g_i}{m-g_i-2s}\right)
 \le \exp\left(\frac{1}{4(r+1)}+\frac{i^2}{r+1}\right).
$$
Put $C_r=\prod_{j=1}^r(1+1/(4j^2))$. The contribution from the
other nodes in the second group is $C_r$ at $i=0$. For $i>0$
it equals
$$
 \prod_{0\le j\le r,\,j\ne i}\frac{g_j}{|g_j-g_i|}
 =\frac{2C_r}{1+4i^2}\frac{(r!)^2}{(r-i)!(r+i)!}.
$$
This uses $|j^2-i^2|=|j-i|(j+i)$. The factorial ratio is at most
$e^{-i^2/(r+1)}$. Indeed it is the product of
$(r-j+1)/(r+j)$ for $1\le j\le i$. Apply
$\ln((1-t)/(1+t))\le-2t$ at $t=(2j-1)/(2r+1)$ and sum.

For $r=1$ only $i=0$ contributes positively, giving at most
$(5/4)e^{1/8}<319/160$. For $r\ge2$, since
$\sum_{j\ge1}j^{-2}<5/3$ (sum the first six and bound the rest by
$1/6$), the positive weights sum to at most
$$
 e^{1/12} C_r\left(1+\sum_{j\ge1}\frac{2}{1+16j^2}\right)
 <e^{1/12+5/12}(1+5/24)
 <\frac{33}{20}\cdot\frac{29}{24}=\frac{319}{160}.
$$
The elementary bound $e^{1/2}<33/20$ follows by summing the first
four Taylor terms and majorizing the tail by $(1/384)/(1-1/10)$.
This finishes the first inequality of (1).

For the second inequality use $s!\ge(s/e)^s$ when $s>0$ and
put $u=s/(a+3/2)$. The logarithm of the term being maximized,
divided by $a+3/2$, is at most
$$
 u\ln\left(10ea\,\frac{1-u}{u}\right).
$$
Its derivative is $\ln(10a/w)-w$ where $w=u/(1-u)$. This is
strictly decreasing, and the maximum value of the function is
$W(10a)$ by substitution. The $s=0$ term also satisfies the
bound. Finally $W(x)+\ln W(x)=\ln x$ gives
$W(x)=\ln x-\ln\ln x+o(1)$, proving the stated asymptotic.

## 3. Exact finite bounds and the relaxation

Fix a proposed height cap $H$ in the table. If $h>H$, then
$H+1\le m\le2a^2$. On proper ranks consider the polynomial
$$
 B(k)=2\frac{2^{H+1}-1}{2^h-1}(P(k)-1).
$$
It has $B(m)=2(2^{H+1}-1)$ and
$$
 0\le B(k)\le b_k=\min(2^{k+1}-2,2^{H+1}-1)\quad(0\le k<m).
$$
Indeed $(2^{H+1}-1)/(2^h-1)\le1$ gives the first upper bound, and
$(P(k)-1)/(2^h-1)\le(2^{h-1}-1)/(2^h-1)\le1/2$ gives the second.

For each required $m$ the checker finds $a+1$ distinct integers
$J\subseteq\{0,\ldots,m-1\}$ such that
$$
 \sum_{j\in J}\max(0,L_j(m))b_j<2(2^{H+1}-1),
 \qquad L_j(k)=\prod_{i\in J\setminus\{j\}}\frac{k-i}{j-i}.
$$
By interpolation this is impossible. The search proposes nodes by
fitting values $b_j$ at positive weights and zero at negative ones,
then exchanging a violated rank for an adjacent node of the
corresponding sign. Only the final rational inequality is needed
for each dimension.

For the sharpness statement, relax the restriction to $Y$ to a
real polynomial of degree at most $a$ in the rank alone. Retain the
endpoint $2^h$ with $h$ integral and $h\le m\le2a^2$. At proper
ranks retain the lower bound one and the upper bounds $2^k$ and
half the maximum. For each table row the checker
also verifies a list of nodes at the stated witness dimension.
The polynomial $D(k)=\sum_{L_j(m)>0}L_j(k)(2^{\min(j,H-1)}-1)$
satisfies $0\le D(k)\le2^{\min(k,H-1)}-1$ at every proper rank
and $D(m)\ge2^H-1$. Hence
$1+(2^H-1)D(k)/D(m)$ meets all the relaxed constraints at height
$H$. Whether such a height can occur for a genuine power table
is a separate question.

Run [heights.py](heights.py) with Python 3.10 or later. The search
and all checks use integer and rational arithmetic from the standard
library.
