# A height-eleven bound for quintic Boolean power tables

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the proof and the accompanying arithmetic check.
This research note has not been peer reviewed or verified in Lean.

Let $F(S)=2^{h(S)}$ on the subsets of a finite set, with
$h(S)$ an integer between zero and $|S|$. Assume $F$ has real
multilinear degree at most five in the membership bits.

**Theorem.** We have $h(S)\le11$ for every $S$, without any degree
condition on the quotient $2^{|S|}/F(S)$. By the
[active-coordinate bound](../general/degree-bound.md), $F$ depends on
at most $\lfloor 2^5\cdot5\cdot11^2/12\rfloor=1613$ coordinates.

## 1. Reduction to a twelve-element corner

Suppose $W$ is inclusion-minimal with $F(W)\ge4096$, and put $m=|W|$.
Then $m\ge12$ and $z=F-1$ lies in $[0,2047]$ on all proper subsets of
$W$, while $z(W)\ge4095$. The rank means of $z$ on any face of the
cube form a polynomial of degree at most five. Indeed a monomial on
$d$ free bits has mean $\binom{k}{d}/\binom{n}{d}$ at rank $k$
on a face with $n$ free bits. Write

$$
 L_j(n,J)=\prod_{i\in J\setminus\{j\}}\frac{n-i}{j-i}
$$

for the weights evaluating the last mean from six earlier ranks $J$.

If $m\ge33$, take 33 free bits and fix all other members of $W$
present. With $J=(0,3,11,21,29,32)$ the positive weights sum to
$363/182<2$. Thus $z(W)<4094$, impossible.

For $12\le m\le32$ take all bits of $W$ free and
$J=(0,1,2,4,\lfloor m/2\rfloor+1,m-1)$. The positive weights are
those at $1,4,m-1$. The upper bound
$$
 z(W)\le L_1+15L_4+2047L_{m-1}
$$
is at most $389961/100$ for the twenty integers $13\le m\le32$,
by direct substitution. At $m=12$ it is $28855/7$, with
$L_{11}=40/21$. If any eleven-set had $F\le1024$, this last bound
would decrease by at least $(40/21)(1024/12)$, leaving less than
4095. We have proved $m=12$, $F(W)=4096$, and $F=2048$ on every
eleven-subset.

## 2. Mark a pair

Choose any pair $e\subset W$. Let $Z_{ij}$ be the sum of $z(S)$
over $S\subseteq W$ with $|S\cap e|=i$ and $|S\setminus e|=j$.
Use the following integer coefficients, with omitted entries zero.

| $i$ | Nonzero entries $(j,c_{ij})$ |
|---:|---|
| 0 | $(0,-5670),(1,1820),(2,-378),(4,25),(7,-7),(10,70)$ |
| 1 | $(0,2268),(1,-630),(2,105),(5,-3),(10,63)$ |
| 2 | $(0,-252),(2,15),(5,-3),(9,90),(10,-567)$ |

Then
$$
 \sum_{i,j}c_{ij}Z_{ij}=0.
$$
To check the identity on a monomial using $u$ bits in $e$ and $v$
outside it, substitute
$Z_{ij}=\binom{2-u}{i-u}\binom{10-v}{j-v}$, with inadmissible
binomials zero. The table gives zero in each of the fifteen cases
$0\le u\le2$, $0\le v\le5-u$. The identity follows by linearity.

Use $0\le Z_{ij}\le\binom2i\binom{10}j(2^{i+j}-1)$ at ranks below
eleven, keeping $Z_{0,10}$ separate. The last two ranks were fixed
in Section 1. Dropping nonpositive contributions on the lower ranks
gives
$$
\begin{aligned}
0 &\le 18200+78750+4536+66150+10125+70 Z_{0,10}\\
  &\quad +63\cdot2\cdot2047+90\cdot10\cdot2047-567\cdot4095\\
  &=70 Z_{0,10}-43882 .
\end{aligned}
$$
Consequently $F(W\setminus e)=1+Z_{0,10}>512$. Since this is a
power of two at most 1024, it equals 1024. This holds for all pairs.

## 3. The last interpolation

Now take $J=(0,1,2,3,10,11)$. The six weights are
$-3,12,-33/2,55/7,-33/14,3$. The means of $z$ at ranks ten and
eleven are exactly 1023 and 2047. Hence
$$
 4095=z(W)\le12+55-\tfrac{33}{14}1023+3\cdot2047
 =\tfrac{53153}{14}<4095.
$$
This contradiction proves the theorem.

The [optional verifier](eleven.py) uses integer and rational arithmetic
from the Python standard library. It checks the interpolation bounds,
the fifteen monomial sums and the marked-pair inequality.
