# At most ten quintet errors determine the color count

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [integer hypotheses](colors.md) at degree bounds $5,b$,
$b\ge5$, without assuming a color count. Set $n=10+m$ with $m=b-5$,
and $p=|A|$ for the number of red vertices. Let $D$ count five-sets
on which $h$ and the number of reds have opposite parity.

**Theorem.** If $D\le10$, then $p=5$ and $D=0$.

The case $D=0$ follows from the [color argument](colors.md). With
$p=5$ the [distance calculation](distance.md), [eight](endpoint.md),
[nine](ninth.md) and [ten](tenth.md) already give the result.
Assume for contradiction that $1\le D\le10$ and $p\ne5$.

## Margins of the exceptional sets

Work over $\mathbf F_3$. Write $\epsilon_v=-1$ on red and $1$ on
blue vertices, $\chi(S)=\prod_{v\in S}\epsilon_v$, $t=(-1)^h$ and
$e=t-\chi$. Thus $e(S)\in\{0,\chi(S)\}$. The [Walsh calculation](colors.md)
gives pure level five for $t$ and $p\equiv5\pmod3$. Put
$$
 q=(p-5)/3\bmod3,\qquad c=\binom m3\bmod3,\qquad
 s(J)=\sum_{H\supseteq J,\ |H|=5}e(H).
$$
Use representatives $0,1,2$ for $q,c$. Then $c=\lfloor(m\bmod9)/3\rfloor$
by expanding $(1+z)^m$ in characteristic three.

For a pair $P$, triple $T$ and quartet $Q$,
$$
\begin{aligned}
 s(\varnothing)&=-q(\tbinom m2-5),&
 s(\{v\})&=q(1-m\epsilon_v),\\
 s(P)&=c\,e(P)-q\chi(P),\\
 s(T)&=(\tbinom m2-2)e(T)-m\sum_{P\subset T} e(P),\\
 s(Q)&=m e(Q)-\sum_{T\subset Q} e(T).
\end{aligned}
$$
To see this, use [identity (1)](quintets.md#recovering-lower-ranks)
with $t$ on a fixed $J$ of size $j\le4$. For $\chi$ the right side
has the extra factor $((1-z)/(1+z))^{p-5}=1+qz^3+O(z^6)$,
also for negative $p-5$. Indeed the common factors for a character
of weight $p$ are $(1-z)^{p-j}(1+z)^{n-p-j}$.
Subtract and take the coefficient of $z^{5-j}$. Through size one
the difference $e$ vanishes. The correction comes from coefficients
of order $2,1,0$ in the reference series without the extra factor.

If $c\ne0$ we know $e(P)=c(s(P)+q\chi(P))$. For $m\ne0$ in the field,
$$
 e(T)=m s(T)+\sum_{P\subset T} e(P),\qquad
 e(Q)=m s(Q)+\sum_{T\subset Q}s(T)-m\sum_{P\subset Q}e(P).
$$
For $m=0$ we have $e(T)=s(T)$ and $s(Q)=-\sum_{T\subset Q}s(T)$.

## Unused vertices and the search limits

Call a vertex used if it belongs to an exceptional quintet.
When $q=0$, we have $p\ge14$. Here we can use the
[replacement](colors.md#a-level-five-replacement-for-the-reference-sign)
$\tau(r)=\sum_{j=0}^5\binom rj$ with $r=|A\cap S|$ in place of
$\chi$. The function $t-\tau$ has degree at most five and agrees
with $e$ through size five.

Suppose first all pair sums vanish and $q=0$. Each used vertex
occurs in at least four exceptional quintets, by the
[support bound](distance.md#sums-through-a-fixed-set) applied to
its incident family after deleting it. Thus at most twelve
vertices are used. At most eleven of them are red, since twelve
used vertices require $D=10$ and ten all-red quintets violate the
zero total. For $m=0$ in the field, an unused vertex gives zero
triple sums on triples through it and then on every triple by the
quartet identity. The support bound requires at least sixteen
quintets.

For $m\ne0$ choose six reds containing no triple from an exceptional
quintet. With at least four unused reds this is immediate. With
only three, we have eleven used reds, and
$\binom{11}3>10\binom53$ gives an uncovered triple. On this
six-set all triple, quartet and quintet sums vanish. Writing $E_j$
for the sum of $e$ on its $j$-subsets, interpolation gives
$t-\tau=-E_2+E_3-E_4+E_5=(-1+4+6m)E_2=0$. But $\tau(6)=0$,
contradicting $t\ne0$.

Hence when $q=0$ we may require $c\ne0$ and use the following
limits from a nonzero pair sum.

* For $m\ne0$ the [unused vertex argument](distance.md#unused-vertices)
  applies. It uses $t-\tau$ on the face of the pair and unused
  vertices. Each unused vertex must first be blue by the triple
  equation, so the replacement coincides with the reference
  throughout this face. There is at most one unused blue for
  $m=1$ in the field and at most five for $m=-1$.
* For $m=0$ no unused vertex is possible. Otherwise zero triple
  and quartet sums give at least seven exceptional quintets through
  the pair and at least two through each endpoint without the other
  by the [eleven-term bound](ninth.md#a-nonzero-pair-sum).

For $q\ne0$ the singleton equation allows unused vertices of at
most one color and none when $m=0$ in the field. If also $q\ne c$,
every pair sum is nonzero. Every vertex then occurs in at least
$\lceil(n-1)/4\rceil\ge3$ quintets to cover all its pairs.

For the necessary tests below it suffices to use
$10\le n\le5D+18$, $n\equiv10+m\pmod9$ and
$p\equiv5+3q\pmod9$, $p\ne5$. Indeed at most $5D$ vertices are
used. Above this bound on $n$, remove nine unused vertices of the
same color repeatedly until within range. Each removal preserves
the residues and leaves at least three unused vertices. When
$q\ne0$ the red count cannot become five, and when $q=0$ none are
removed from the reds. The argument concerns necessary conditions
on incidence data only. It does not assume that removing vertices
preserves solutions of the original problem.

## Incidence enumeration

The [C++20 checker](incidence.cpp) uses one column per exceptional
quintet. Put $u$ positive columns first and $D-u$ negative columns
last, requiring $2u-D=s(\varnothing)$ modulo three. A used vertex
is a row with sign $\epsilon_v$ and a nonempty bit mask selecting
its incident columns. Precompute the signed sum $W$ on each mask.
The sum $s(J)$ is $W$ on the intersection of the rows of $J$.

Order rows by the index of their least set bit, then by numerical
mask, then blue before red. Repetitions are allowed. Fill the
first incomplete column, only trying rows beginning there. Enforce
the singleton equation and the minimum row weight above. Each
column must end with five vertices and their sign product must be
the prescribed column sign. Reject any violation of the pair
condition. If $m=0$ in the field, test triples and the quartet
identity. Otherwise, if $c\ne0$, test whether the determined triple
and quartet errors are zero or their reference signs. All tests
are made when adding the last required vertex.

Within either column sign, adjacent columns with the same prefix
of already chosen rows may not receive bits $0,1$ in this order.
Indeed choose the lexicographically least sorted row sequence under
permutations within each column sign. Swapping such tied columns
would keep all earlier rows unchanged and lower the new mask,
possibly also lowering its first bit index. Sorting the rows again
could only lower the sequence further. This proves completeness of
the rule. It also orders the columns lexicographically within each
sign, so it suffices to reject identical adjacent columns. Opposite
signs cannot have identical columns by the product check.

Bound the final used count from above by the current count plus
the remaining slots divided by the minimum row weight, rounded
down. This weight is three if $q\ne0$ and $q\ne c$, two if $q=0$,
and one otherwise. Require room for at least fourteen used vertices
if $q=0$, and at least $10+(m\bmod9)$ when no unused vertices
are allowed. At a completion, test possible total and red counts
within the bounds above, with the unused color restrictions.
Check the margins on adding up to three unused representatives of
each color. Omitting additional tests can only enlarge the set of
survivors.

The program reports search calls, completions before total-count
checks, and exceptional patterns requiring separate treatment. An
unexpected survivor stops the program with a nonzero exit code.

| $D$ | Calls | Completions | Patterns |
|---:|---:|---:|---:|
| 1 | 25 | 1 | 0 |
| 2 | 36 | 0 | 0 |
| 3 | 85 | 0 | 0 |
| 4 | 319 | 0 | 0 |
| 5 | 810 | 0 | 0 |
| 6 | 4589 | 2 | 0 |
| 7 | 28137 | 2 | 0 |
| 8 | 181158 | 0 | 0 |
| 9 | 1195321 | 9 | 0 |
| 10 | 8443135 | 23 | 2 |

In both patterns $m=1$ in the field and $q\ne0$. Thus the singleton
equation forces every unused vertex to be blue for every compatible
size. The used red count is the actual $p$. It suffices to record
the first compatible size since both arguments below apply uniformly.
Distinct columns force all ten choices of the indicated pair or triple.

## Eliminating the two patterns

For any input of size $k>5$ with $r$ reds, use
$$
 t=\tau(r)-\binom{k-3}3 E_2+\binom{k-4}2 E_3-(k-5)E_4+E_5.
$$
Here $\tau$ is the degree-five truncation defined above even if
$q\ne0$. Indeed $t-\tau$ still has degree at most five and agrees
with $e$ through size five. By multilinear inversion each value on
a $j$-subset contributes with coefficient
$\sum_{i=0}^{5-j}(-1)^i\binom{k-j}i=(-1)^{5-j}\binom{k-j-1}{5-j}$.

**Two red vertices.** Here $m\equiv7\pmod9$, $q=c=2$. All ten
columns consist of both reds and a triple from five used blues.
Take one red, all five used blues and two unused blues. At size
eight the formula gives $t=\tau(1)-E_2+E_5$. No column is contained
in the input. Since $e(P)=\chi(P)+2s(P)$, the pair sum is
$E_2=21-7+2\cdot10\binom42=2$ in the field. This gives $t=0$.

**Eight red vertices.** Here $m\equiv4\pmod9$, $q=c=1$. All ten
columns consist of a common red triple and a pair from the other
five reds. Keep those eight vertices and two unused blues, fixing
other inputs at zero. Write $(x,y,z)$ for counts in these blocks
of sizes $(3,5,2)$, $r=x+y$, $k=r+z$. The margins yield
$$
\begin{aligned}
 E_2&=\binom k2-2rz-10\binom x2-4xy-\binom y2,\\
 S_j&=\sum_{|J|=j,\ J\subseteq S}s(J)
 =-\sum_{\ell=0}^2\binom y\ell\binom{5-y}{2-\ell}\binom{x+\ell}j,\\
 E_3&=(k-2)E_2+S_3,\\
 E_4&=-\binom{k-2}2 E_2+(k-3)S_3+S_4,\qquad E_5=S_5.
\end{aligned}
$$
Use the formulas for $E_j$ when $k\ge j$. Indeed a pair from the
core occurs ten times, a mixed red pair four times and a pair of
other reds once, always with negative sign. The remaining expressions
sum the triple and quartet equations over contained subsets.
Use $t=\tau(r)+E_k$ for $k\le5$ with $E_0=E_1=0$, and the inversion
above otherwise.

For a composition $s$ let $d_s$ count deletions changing this sign.
By [reflection](../general/README.md#1-proof-of-the-reflection-lemma),
over $\mathbf F_7$ we have
$$
 R(S)=F(S)+F(X\setminus S)=(1+2^{5-2d_s})F(S).
$$
The complement is taken in the full cube. Its top degree terms
cancel those of $F$ in the sum, so $R$ has degree at most four.
Average over permutations within the three blocks. The group
order $3!5!2!$ is invertible modulo seven. All multipliers are
constant on these orbits. Write $F_s,R_s$ for the averages.

For $H=F,R$ and degree bounds $a=5,4$ respectively, impose on
each composition $w$ with $|w|>a$
$$
 \sum_{s\le w}(-1)^{|s|}\prod_i\binom{w_i}{s_i}H_s=0.
$$
These are vanishing higher multilinear coefficients. Fix $F_s$
at the empty input and singletons, also at pairs with $t=-1$
where $h=1$ is forced. Substitution for $R_s$ gives 77 equations on
72 unknowns. The [integer checker](incidence.py) gives rank 70 and
augmented rank 71 over $\mathbf F_7$. This rules out the last
pattern and proves the theorem.

The theorem implies the [quintet criterion](README.md) with up to
ten parity errors allowed. At $b=8$ the additional test on blue
quartets in that criterion still applies.
