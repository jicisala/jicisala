# Additional constraints at thirteen reds

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and manuscript. The results are unreviewed and have not been verified in Lean.

Use the [degree-29 setting](cap29.md). If a nonsplit table exists, the first flip occurs at thirteen reds and $b\ge42$. We show three further restrictions.

1. On each red thirteen-set $I$, the normalized value $f_I(Y)=2^{h(I\cup Y)-13}$ belongs to
   $$
    \{1/512,1/64,1/8,1,8\}\qquad (Y\subseteq B).
   $$
2. When $b=42$, every exceptional such row has **some blue sixteen-set with value $1/512$**.
3. On each blue sixteen-set admitting a hypothetical block (defined below), each block belongs to one of just eleven numerical profiles of red extensions.

These restrictions leave the thirteen-red branch open.

## 1. Removing the bottom exponent

The [odd-cap argument](odd.md) and [three-zero proof](zeros.md) show that on a thirteen-red row $P=f_I-1$ is homogeneous of degree 16 on the blue cube and $f_I$ takes powers of eight no larger than eight. The smallest possible value from $h\ge0$ is $1/4096$.

For a fixed blue sixteen-set $J$, let $N(I)$ be the indicator of $f_I(J)=1/4096$ on red thirteen-sets. In the homogeneous polynomial $D=F-2^r$ of degree 29 we have
$$
 \tfrac12 d_{I\cup J}=\tfrac12(2^{h(I\cup J)}-2^{13})\equiv N(I)\pmod2.
$$
On red ranks $14,15,17,21,29$ the exponent $h$ is always at least two. Indeed at ranks fourteen and fifteen the possibilities modulo six are two and three. At ranks above sixteen all complementary rows have fewer than thirteen reds, so the residue of $h$ equals the red count modulo six. At ranks seventeen, twenty-one and twenty-nine these residues are five, three and five respectively.

It follows that on each of the five ranks the row of $D$ is divisible by four, as is its coefficient at $x_J$. By homogeneity the latter equals the sum of $d_{I\cup J}$ over all thirteen-sets in the red row. Therefore
$$
 U_tN=0\pmod2\qquad(t=1,2,4,8,16).
$$
If $N$ were nonzero, a greatest nonzero order $j$ of disjoint pair differences would leave a constant one on $d=13-j$ subsets of $2d+3$ remaining points, by exchange connectivity. Take $t$ to be the place value of the lowest zero bit of $d$. Then $t\le d+1$ and $t$ is in the list above. Applying the same differences to $U_t N$ gives $\binom{d+t}{t}$ modulo two, which is one since there is no carry in $d+t$. This follows by expanding $(1+x)^{d+t}$ as a product of factors $1+x^{2^v}$ modulo two. This contradicts the vanishing. Thus $N=0$.

All coefficients of $P$ now belong to $(1/512)\mathbb Z$ since they equal $f_I(J)-1$ on sixteen-sets. Positivity proves the asserted range on all inputs.

## 2. How the boundary value $b=42$ constrains each row

Take $b=42$ and an exceptional thirteen-red row, dropping its subscript. Put $V=1/f-1$. Write
$$
 R_j=\sum_{|Y|=j}P(Y)^2,\qquad W_j=\sum_{|Y|=j}\frac{P(Y)^2}{f(Y)}.
$$
The diagonal $P(p,\ldots,p)$ vanishes by homogeneity and $P(B)=0$, so the rank sums of $P$ vanish. The [three-zero proof](zeros.md) gives roots at zero, one and two of multiplicities at least $16,13,13$ for the diagonal of $V$. The degree is at most 42. Since $P^2/f=V+P$ on the cube and the diagonal averages use independent Bernoulli weights, there is an identity
$$
 \sum_j W_j p^j(1-p)^{42-j}=W_{16}\,p^{16}(1-p)^{13}(1-p/2)^{13}.
$$
The factor on the right follows by the coefficient at degree sixteen. Expanding $1-p/2=(1-p)+p/2$ gives
$$
 W_{24}=\frac{\binom{13}{8}}{2^8}W_{16}.
$$

For the ordinary squares write $P=\sum_{|J|=16}d_Jx_J$. For independent Bernoulli bits of bias $p$, expand $x_v=p+(x_v-p)$. Distinct products of centered bits are orthogonal since some centered bit occurs only once. Squaring and averaging gives
$$
 \sum_j R_jp^j(1-p)^{42-j}
  =\sum_{l=0}^{16} p^{32-l}(1-p)^l
    \sum_{|T|=l} \left(\sum_{J\supseteq T}d_J\right)^2.
$$
Multiply each term by $((1-p)+p)^{10}=1$. All coefficients in the basis $p^j(1-p)^{42-j}$ are now nonnegative. Comparison is valid since this basis is independent, by its distinct lowest powers. The contribution of $l=16$ alone gives
$$
 R_{24}\ge\binom{10}{8}R_{16}.
$$

On any rank $j$ let $n_t$ count inputs with $f=8^{-t}$ for $t=1,2,3$, and put $M_t=n_t(1-8^{-t})(8-8^{-t})$. Since the rank sum of $P$ is zero, seven times the number with $f=8$ equals $\sum_t n_t(1-8^{-t})$. Substituting this count gives
$$
 R_j=M_1+M_2+M_3,\qquad W_j=M_1+8M_2+64M_3.
$$
In particular $W_{24}\ge R_{24}$. The row is exceptional so $R_{16}>0$ by homogeneity. We obtain
$$
 \frac{W_{16}}{R_{16}}\ge
 \frac{2^8\binom{10}8}{\binom{13}8}
 =\frac{1280}{143}>8 .
$$
Thus $M_3>0$ at rank sixteen, as required.

## 3. Red extension counts for any $b$

Fix a blue sixteen-set $J$. Call a red thirteen-set $I$ a block if $I\cup J$ is flipped. A red twelve-set lies in zero or nine blocks. Indeed the same inclusion-exclusion as for the [eleven-red incidence argument](eleven25.md) gives divisibility by nine, since $\gcd(c_{13},63)=7$ and lower rows vanish. There are just seventeen extensions. For a red fourteen-set $R$ write $u$ for its number of blocks, $v$ for the number of blue deletions from $R\cup J$ giving a flip, and $w$ for the indicator of a flip on $R\cup J$. By homogeneity
$$
 7u+2(v-w)=0\pmod{63}.
$$
Indeed $c_{13}=7\cdot2^{13}$ and $c_{14}=2\cdot 2^{13}$. With $u>0$ the only possible pairs $(u,v-w)$ are $(5,14),(7,7),(9,0),(14,14)$.

At a fixed block let $s,t,r,e$ count its sixteen red extensions with $u=5,7,9,14$ respectively. Counting exchanges gives
$$
 4s+6t+8r+13e=13\cdot8,\qquad 4s+2t=24+5e.
$$
In particular $e=0,2,4$ since $4s+2t\le4(16-e)$.

For $e=0$ one also has $s\le2$. In fact, for each of the sixteen blue deletions the number of red extensions giving a flip with the remaining fifteen blues is divisible by seven, using the vanishing of $D$ modulo seven below red rank fourteen and $c_{14}$ a unit there. The coefficient on that blue fifteen-set in each complementary row gives this divisibility by inclusion-exclusion. If $s>0$ at least fourteen columns are nonempty, so $\sum v\ge98$. But $\sum v=84+\sum w$ is divisible by seven. As $\sum w\le16$ this forces $\sum w=14$, and every positive column must have count seven. Thus exactly fourteen columns occur. Each extension counted in $s$ has $v=14$ and $w=0$, proving $s\le2$.

The possible profiles are therefore contained in the following list, with $r=16-s-t-e$.

| $e$ | $s$ | $t$ |
| ---: | --- | --- |
| 0 | 0, 1, 2 | $12-2s$ |
| 2 | 3 through 8 | $17-2s$ |
| 4 | 10, 11 | $22-2s$ |

