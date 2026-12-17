# Sparse extensions and a weight polynomial at blue degrees 66 through 71

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and its arithmetic checks. The proof has not undergone peer review or Lean verification.

**Theorem.** In the [odd-cap setting](odd87.md) with $a=83,85,87$ and the small-input hypothesis $h(S)=r(S)$ for $|S|<a$, there is a fixed split if $b<a+18$. In particular the conclusion holds at $(83,100)$, $(85,102)$ and $(87,104)$.

The first three coefficients of a polynomial limit the number of sparse extensions of active sets. This gives a large connected component. On that component a zero of the same polynomial after restriction contradicts a density estimate.

## 1. Reduction to a row with three values

Suppose there is a discrepancy and let $k$ be its least red rank. By [the previous odd-cap bound](odd87.md) and [the degree-65 argument](majority65.md), we have $b\ge a+k$ and either $a-2k\in\{3,9\}$ or $16\le k\le a-66$. Thus $k=16,17$ and $m=a-k$ lies in $[66,71]$. We will handle
$$
       b=m+2k+e,\qquad k\in\{16,17\},\quad e\in\{0,1\}.
$$
The case $k=17,e=1$ is included in the row argument even though the stated theorem does not need it.

Fix an exceptional red set $I$ of size $k$ and on the blue subsets $Y\subseteq B$ put
$$
           f(Y)=2^{h(I\cup Y)-k},\qquad P=f-1,\qquad V=1/f-1.
$$
Use multilinear extensions as in [the row identities](zeros.md#polynomial-identities-on-one-row). Here $P$ is homogeneous of degree $m$, $f$ takes powers of 64, $V$ vanishes to order at least $k$ at the all-twos point, and $f(B\setminus W)=1$ whenever $|W|<k$ by [integer recovery](odd87.md#2-earlier-integer-discrepancies). Thus $P$ vanishes to order at least $k$ at the all-ones point and by homogeneity at the all-twos point as well.

The maximum of $f$ is at most 64. Indeed, for a maximum $M\ge4096$ an inclusion-minimal maximizer $T$ has size at most $\lfloor64m/63\rfloor=m+1$ by the [deletion estimate](zeros.md#three-zeros). Inductively each strict superset $Y$ with $u=|Y|-|T|$ satisfies
$$
 f(Y)\ge\frac{uM-m}{u+|T|-m}\ge (M-71)/2>M/64
$$
and therefore still attains $M$, contradicting $f(B)=1$.

The lower bound $f\ge1/64$ also holds. The three passes in [the binary check](odd87.py) give $Z_{16}=10$ and $Z_{17}=11$, as checked again below. Hence the degree-$m$ coefficients of $P$ are multiples of $1/64$. Positivity gives the same lower bound on all values of $f$. Thus $f$ takes values in $\{1/64,1,64\}$.

## 2. The active-set polynomial

Call a blue set active if $f\ne1$ there. Its indicator is
$$
          E=\frac{64}{63^2}(V+P)
$$
since $V+P=(f-1)^2/f$ on the cube. Consequently $E$ vanishes to order at least $k$ at the all-twos point. It vanishes on inputs of size below $m$ and above $b-k$. For $H\subseteq B$ let $N_t(H)$ count active $(m+t)$-sets in $H$ and write $N_t=N_t(B)$.

If $H$ has codimension $c=b-|H|<k$, the polynomial
$$
               A_H(x)=\sum_{t=0}^{k+e}N_t(H)x^t
$$
has a zero of order at least $k-c$ at $-2$. To see this, set the $c$ outside bits to zero in $E$, losing at most $c$ orders at two by multilinearity. The diagonal on $H$ is $z^m(1-z)^{|H|-m}A_H(z/(1-z))$. The substitution sends two to $-2$ with nonzero derivative.

In particular $N_0>0$ by homogeneity and exceptionality. At $H=B$ the polynomial has the form $(1+x/2)^k(N_0+\lambda x)$ with $\lambda=0$ for $e=0$. Comparing its first three coefficients gives
$$
               N_2=\frac{k}{2}N_1-\frac{k(k+1)}8N_0.       \tag{1}
$$

## 3. High sets and exchange components

Call an active $m$-set a block. For every blue set the number of contained blocks is zero or one modulo 65, and the residue is precisely $E$. Indeed $-P/2\equiv E$ modulo 65 since $64\equiv-1$, and $P$ is homogeneous.

Set $d=m-64\le7$. Label $m$-sets high if they are blocks, low otherwise. Recursively label larger sets by the majority of their one-point deletions. A low set has at most one high deletion, while a high set has at most $d$ low deletions. At size $m+1$ this follows since the block count is $0,1,65$ or $66$. For size $s\ge m+2$ draw a graph on the set, joining $x,y$ if deleting both leaves a high set. If $h$ vertices correspond to high one-point deletions and $l$ to low ones, the former have degree at least $s-1-d$ and the latter at most one. Counting across the two classes gives $h(l-d)\le l$. If $h\ge2$ then $l\le2d$, so $h\ge s-2d>d+1$ and $l\le d+d/(h-1)<d+1$. This proves the claim by induction.

In particular any high $H$ has
$$
                      N_0(H)\ge\binom{|H|-d}{64}.           \tag{2}
$$
Indeed there are at least $\prod_{s=m+1}^{|H|}(s-d)$ chains of high deletions to blocks, and each block is reached by at most $(|H|-m)!$ chains.

Join blocks differing by one exchange. We claim that the union $H$ of every connected component is high.

Starting from one block $J$, follow a walk through all blocks in the component. Maintain a high chain from the current block to the union so far. For a new adjacent block $J'$ put $x\in J'\setminus J$. The set $J\cup\{x\}$ is high by its two high deletions. For each successive member $C$ of the old chain up to the first containing $x$, the set $C\cup\{x\}$ is high. Before that first occurrence this follows from its two high deletions, namely $C$ and the previous enlarged member. From the first occurrence onward use the old chain unchanged. If $x$ never occurs this argument enlarges the union itself. Starting the resulting chain at $J'$ proves the induction.

Call an extension $J\cup\{x\}$ of a block sparse if $J$ is its only block, and let $s_J$ count such extensions. Every point outside the union of the component gives a sparse extension, since any other block there would be adjacent to $J$.

## 4. A block with few sparse extensions

Write $D=b-m$, $S=\sum_J s_J$ and $y=S/N_0$. Each active $(m+1)$-set contains one or 66 blocks. The first kind contributes one to $S$ and the second costs 66 of the remaining $DN_0-S$ incidences. Thus
$$
                    N_1/N_0\le(65y+D)/66.                  \tag{3}
$$

For a blue $(m+2)$-set the graph in Section 3 has one edge for each block, joining its omitted pair. A pair of distinct sparse extensions of the same block gives an isolated edge, meaning an edge whose ends both have degree one. If there are no high vertices, the edges form a matching and there is at most one edge by the block-count congruence. If there is one high vertex, the other edges form a matching disjoint from the star at that vertex. Its degree is 65 or 66, so the congruence allows an isolated edge only when the total is 66, with just one isolated edge. In both cases a graph with an isolated edge contributes one to $N_2$.

If there are at least two high vertices then there are at least $m+2-d=66$ of them, each of degree at least 65. Thus this graph has at least $\binom{66}{2}$ edges and at most $\lfloor d/2\rfloor$ isolated edges. Counting block incidences bounds the number of these graphs by $\binom D2N_0/\binom{66}{2}$. Consequently
$$
 \frac{y(y-1)}2\le\frac1{N_0}\sum_J\binom{s_J}2
 \le\frac{N_2}{N_0}+\frac{\lfloor d/2\rfloor\binom D2}{\binom{66}2}.
$$
The first inequality follows from the nonnegative variance. By (1) and (3) this requires
$$
 \frac{y(y-1)}2-\frac{k(65y+D)}{132}+\frac{k(k+1)}8
                -\frac{\lfloor d/2\rfloor\binom D2}{\binom{66}2}\le0.
$$
The left side is positive at $y=k-4$ and increasing thereafter for both $k=16,17$, using $D\le2k+1$ and $d\le7$. Thus some block has $s_J\le k-5$. Its component union $H$ is high with codimension $0\le c\le k-5$.

## 5. The contradiction on this component

Use the order $k-c$ zero of $A_H$ at $-2$. For any polynomial $R$ of degree at most $k-c-1$ this gives
$$
                \sum_{t=0}^{k+e}(-2)^t R(t)N_t(H)=0,
$$
by applying $R(x\,d/dx)$ and evaluating there. If $R(0)>0$, then by (2)
$$
 R(0)\binom{b-c-d}{64}
 \le\sum_{t=1}^{k+e}\max\{0,-(-2)^tR(t)\}\binom{b-c}{m+t}.     \tag{4}
$$
For each of the finite parameter choices the [integer checker](sparse71.py) supplies a polynomial contradicting (4). It tests products $R(t)=\prod_{r\in L}(r-t)$ over $(k-c-1)$-subsets of $\{1,\ldots,k+e\}$ and stops on strict reversal. The parameters are $a=83,85,87$, $k=16,17$, $m=a-k$, $e=0,1$ and $0\le c\le k-5$. This exhausts the possible components and proves the theorem.

## Reproduction

Run **python -B sparse71.py** beside [odd87.py](odd87.py). The checker uses only the standard library and exact integers or rational numbers. It verifies the valuation bounds, the numerical inequality in Section 4 and the polynomials in Section 5. The structural arguments are given in the text.
