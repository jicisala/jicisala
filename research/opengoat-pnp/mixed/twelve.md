# A three-point criterion on twelve coordinates

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed this proof and checked the integer certificates.
The result has not undergone peer review or formal verification.

Let $X$ have twelve elements. Take integers $0\le h(S)\le |S|$ for
$S\subseteq X$ and put $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$. Suppose
their multilinear degrees are at most $a,b$ respectively, with
$(a,b)=(5,7)$ or $(6,6)$. Let $A=\{u:h(\{u\})=1\}$, $p=|A|$ and
write $i=|S\cap A|$, $j=|S\setminus A|$, $k=i+j$.

**Theorem.** Suppose $h(S)=i$ for every $S$ of size at most three.
Then $p=a$ and $h(S)=i$ for every $S\subseteq X$.

**Additional reduction.** Suppose $a=b=p=6$ and $h(S)=i$ through
size two. Then $h(S^c)=6-i$ through size two. Every triple satisfies
$$
 (h(S),h(S^c))\in\{(i,6-i),(j,6-j)\}.
$$
Here $S^c=X\setminus S$. Neither statement assumes values on complements
of small sets. The [group-size theorem](counts.md) shows separately that $p=6$ follows from pair agreement when $a=b=6$.

## Counting complementary pairs

Use $L=3$ for the theorem and $L=2$ for the additional reduction. Write
$x=h(S)$ and $y=h(S^c)$. By the [reflection calculation](../general/README.md),
$$
p\equiv a\pmod3,\qquad y\equiv x+a-2r\pmod6,
$$
where $r$ counts deletions from $S$ changing the parity of the exponent.
In particular $x+y\equiv a\pmod2$. For $k\le L+1$ all immediate
predecessors have standard exponents. Among them $o$ have odd exponent,
where $o=i$ for even $i$ and $o=k-i$ for odd $i$. Hence $r=o$ for even
$x$ and $r=k-o$ for odd $x$. The checker uses the full congruence
through $L+1$, parity in every rank and $x=i$ through $L$.

Some checks distinguish a set of $u$ marked elements of $A$ and $v$
marked elements of its complement. Usually $u=v=0$. Record the counts
$s$ of elements of $S$ in the four groups of sizes
$P=(u,v,p-u,12-p-v)$, ordered as marked elements of each kind followed
by unmarked elements of each kind. Put $t=P-s$. Orient a complementary
pair by choosing $(k,s)\le (12-k,t)$ lexicographically, breaking ties
by $x\le y$. Each state $(s,x,y)$ has $0\le x\le k$ and
$0\le y\le 12-k$. Let $z$ be the vector of state multiplicities.
Its entries are nonnegative integers of total mass $2048$. For each
admissible $s$ the sum over $x,y$ is $\binom Ps=\prod_\ell\binom{P_\ell}{s_\ell}$,
divided by two if $s=t$. The divisor accounts for both orientations
having the same counts in that case.

## Integer certificates

Write $V^c(S)=V(S^c)$. Set $R=F-(-1)^aF^c$ and $T=G-(-1)^bG^c$.
Their top terms cancel, leaving degree caps $a-1$ and $b-1$. Use
$$
 V=F^\alpha R^\beta G^\gamma T^\delta,\qquad
 d=a\alpha+(a-1)\beta+b\gamma+(b-1)\delta
$$
for exponents from $\{0,1,2\}$ and $0<d<12$. For any group index
$0\le J\le P$ with $|J|+d<12$, the row
$$
 (-1)^k\left[\binom{s}{J}V(S)+\binom{t}{J}V(S^c)\right]
$$
has dot product zero with $z$. Indeed $\binom{s}{J}$ is polynomial
of degree at most $|J|$ in the indicator variables, so its product
with $V$ has no full monomial. The alternating sum over the cube
therefore vanishes. The two signs agree because $|X|$ is even.
Every entry is determined by the state.

Write these equations together with the fixed totals as $Mz=D$.
For a row of integer weights $w$, an indicator $c$ and $Q=10^{13}$,
$$
 Qcz\ \le\ wD-2048\min_l\big((wM)_l-Qc_l\big).
$$
The [checker](twelve.py) computes this right side with the
[integer weights](twelve.json). Linear programming was used to
find the weights. Verification uses only integer arithmetic.
If the bound is below $Q$, the indicated count is zero. For
infeasibility we take $c=0$ and verify a strictly negative bound.

## Applying the certificates

First use $L=3$. In the balanced degree case we can exchange $F,G$
and $A,X\setminus A$ to arrange $p\le6$. Together with $p\equiv a$
modulo three this gives exactly the cases in the table. An ordinary
preliminary check at rank $k$ counts states with $y\ne a-i$ in
that rank, assuming equality at lower ranks. Each such bound is
below $Q$. The subsequent final check assumes all preliminary
equalities. For $p=a$ it counts all pairs with $x\ne i$ or $y\ne a-i$,
and for $p\ne a$ it tests infeasibility.

| $a$ | $p$ | Preliminary ranks | Final right side |
|---:|---:|:---|---:|
|5|2| — | −30096997751767379 |
|5|5| 0 | 13614948850 |
|5|8| 0, 1 | −105086734408820 |
|5|11| — | −275439044277362299 |
|6|0| 0, 1 by the argument below | −463343681747242 |
|6|3| 0 | −100260129490499 |
|6|6| 0, 1, 2 | 836963816 |

At $(a,p)=(6,0)$ the empty set allows $y=0,6,12$. Separate bounds
$9952577623498$ and $138298916514$ exclude $0$ and $12$ respectively.
Given $y=6$ there, the number of singletons with $y\ne6$ has bound
$18846234393647/Q<2$. Each such singleton must have $y=0$ by
reflection. If there is exactly one, mark it with $(u,v)=(0,1)$
and require $y=0$ there and $y=6$ on the other singletons. This
has infeasibility bound $-78183235722237$. Thus all singletons
have $y=6$ as required.

The final bounds rule out every $p\ne a$. For $p=a$ every state
agrees on both members of the complementary pair, proving the theorem.

For the additional reduction set $L=2$ and $a=p=6$. The ordinary
preliminary checks at ranks zero and one yield $4557961527057$
and $7324201511827$, both below $Q$. On pairs the only remaining
exceptions to $y=6-i$ are $(i,y)=(2,10)$ and $(0,0)$ by reflection.
Exchange of the two factors interchanges these cases. Mark two
elements of $A$ and require $(x,y)=(2,10)$ on that pair. The bound
$-88008057305581$ excludes this case. Finally, given $y=6-i$
through rank two, count triples with $(x,y)$ outside the two
displayed possibilities. The bound is $2809868<Q$, completing
the reduction.

Run `python -B twelve.py` with Python 3.10 or later in the directory
containing the checker and the JSON file to verify all 22 inequalities.
Only the standard library is used.
