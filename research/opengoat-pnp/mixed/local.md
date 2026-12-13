# A two-point criterion for every quartic integer case

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ have $n=4+b$ elements. Suppose $h(S)$ is an integer in
$[0,|S|]$ and
$$
 F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)},\qquad
 \deg F\le4,\quad \deg G\le b
$$
in the multilinear membership variables over the integers. Put
$A=\{i:h(\{i\})=1\}$, $B=X\setminus A$, $p=|A|$. Call these
coordinates red and blue. Say an input is standard if $h(S)=|S\cap A|$.

**Theorem.** If all pairs are standard, then $p=4$ and every input is
standard. If $p\ge2$, it suffices to check pairs meeting $A$.
In particular the second assertion does not assume anything about
blue pairs or about complementary exponents. There is no bound on $b$.

The [height bound](eight.md) supplies $h\le8$. The
[reflection identity](../unpaired/nine.md#1-one-face-determines-all-residues)
in dimension $n$ gives
$$
 p\equiv4\pmod3,\qquad y\equiv x+4-2r\pmod6,
$$
where $x=h(S)$, $y=h(X\setminus S)$, and $r$ counts parity-changing
deletions. The same proof uses the level-four adjacency eigenvalue
$n-8$ and $2|S|=n-\sum_i\chi_{\{i\}}$. If $j$ predecessors have odd
exponent, $r=j$ for $x$ even and $r=|S|-j$ for $x$ odd.

## 1. How many red coordinates?

As in the [ten-variable calculation](../deviations/quartic.md),
write $R=(F-F^c)/3$ where $F^c(S)=F(X\setminus S)$. It is an
integral antisymmetric cubic, with monomial coefficients $\rho$.
For each pair $e$ we have
$$
 \sum_{U\supset e,\ |U|=3}\rho_U=-2\rho_e.                 \tag{1}
$$
This follows by comparing quadratic terms in $R^c=-R$.
The values of $R$ at the origin, red singletons, blue singletons
and mixed pairs are respectively $-5,-2,-5,-2$. For a standard
red pair the options are $0,-84$, according as $y=2,8$. Call
the latter pairs high and denote their set by $H$.

If all pairs are standard, blue pairs have $R=-5$. Summing (1)
and using $R(X)=5$ gives
$$
 5=-5+3p+\tfrac13\sum_{|e|=2}\rho_e
  =-5+3p-\tfrac13\left(\binom p2+84|H|\right).
$$
Thus $84|H|=(p-4)(15-p)/2$. The right side is at most $121/8$.
So $H$ is empty and $p=4$ by the congruence on $p$.
This proves the required reduction in the first assertion.

Now allow arbitrary blue pairs and assume $p\ge2$, so $p=4$ or
$p\ge7$. For any red triple $D$, let $u_D$ be its number of high
pairs. For $e$ red and $v$ blue, coefficient subtraction gives
$$
 \rho_D=R(D)-1+84u_D,\qquad \rho_{e\cup\{v\}}=R(e\cup\{v\})-R(e).
$$
Reflection gives $R(D)\ge-40$ and $R(e\cup\{v\})\ge-84$
as detailed in [the high-pair calculation](red8.md). For a high
$e$ the red terms in (1) are each at least $43$ and the other
terms nonnegative. Hence $43(p-2)\le170$, impossible for $p\ge7$.

If $p\ge7$ and $H$ is empty, restrict to any five red coordinates.
The [finite check](local.py) finds no extension. It uses subsets in
increasing binary mask order, fixing $x=i$, $R=(2^i-2^{4-i})/3$
at ranks $i\le2$. For each later subset of size $i$ try every
$0\le x\le i$, $0\le y\le8$ satisfying reflection with the already
known predecessors. For $R$ and $F$ subtract all proper-subset
coefficients from the new value and require the resulting coefficient
to vanish above degree three and four, respectively. Complementation
still refers to all of $X$. These necessary conditions exhaust the
five-red search.

This leaves $p=4$. The [one-blue argument](red8.md) rules out $H$
in that case even with no hypotheses on the blue pairs. We now have
four red coordinates and $R(e)=0$ on their six pairs under either
hypothesis.

## 2. At most one blue coordinate

On a red pair $\rho_e=-1$. The two red triples through it have
$R(D)\le2$ and $\rho_D\le1$, while all other triples through it
have $R(e\cup\{v\})\le0$ by reflection. Equation (1) forces every
bound to be attained. Therefore on inputs with at most one blue bit
$$
 R(S)=V(i):=(2^i-2^{4-i})/3,\qquad i=|S\cap A|.
$$
Indeed the two sides have degree at most three and agree through
rank three there. The five values of $V$ are $-5,-2,0,2,5$.

A nonzero difference of two powers of two determines both powers
by its sign and its exact power of two divisor. Thus $F=2^i$ wherever
$i\ne2$ on these inputs. The red pairs were fixed already.
For a blue $v$, the function $F(S\cup\{v\})-F(S)$ on $S\subseteq A$
has degree at most three and vanishes off red rank two.
At rank two $R(S\cup\{v\})=0$ and reflection with two odd predecessors
allows only $x=0,2$ when $x=y$. Hence the function is nonpositive.
Its fourth alternating sum vanishes, and all possible nonzero entries
have the same sign there. They all vanish.

## 3. Two and three blue coordinates

Fix a blue pair $C$. On red subsets $S$, the two functions
$$
 R(S\cup C)-V(|S|),\qquad F(S\cup C)-2^{|S|}
$$
have respective degrees at most one and two. These are exactly the
second differences along the two blue bits by Section 2. The
[checker](local.py) enumerates the 16 entries by the same recurrence
as in Section 1, now at rank $k=|S|+2$. The two known predecessors
contribute $2(|S|\bmod 2)$ to the odd count. At each step subtract
the displayed baseline before extracting the monomial coefficient.
Four rows on this face survive. In every row the blue pair has
$x=0$ and its four extensions by one red coordinate have $x=1$.
At the pair reflection forces $y=4$. At its extensions two predecessors
are odd, so $y=3$. Thus $R$ is also standard on those inputs.

For a blue triple $C$ we therefore have
$R(S\cup C)=V(|S|)+d$ with a constant $d$ for all $S\subseteq A$.
Indeed all coefficients of the cubic difference $R-V$ through
rank three with a red coordinate vanish, as do those on blue
subsets of size at most two. For each $i=0,\ldots,4$ we must have
$$
 d\in\{(2^x-2^y)/3-V(i):0\le x\le i+3,\ 0\le y\le8,\
                            x+y\ \text{even}\}.
$$
The intersection is $\{0\}$ by direct enumeration in the same
checker. In particular $R(C)=-5$, forcing $h(C)=0$. The arguments
for blue pairs and triples are vacuous when there are too few blue bits.

## 4. Completion

Agreement holds on all inputs of size at most three. Apply the
[quartic triple theorem](../unpaired/triples.md) modulo 63, valid
since the original degree bounds hold over the integers. Thus
$h(S)\equiv |S\cap A|\pmod6$. In fact by cubic interpolation
$R(S)=V(|S\cap A|)$ everywhere. When $|S\cap A|\ne2$ this already
determines $F$ exactly. At red rank two the congruence allows
$h=2,8$. For any fixed subset of blue coordinates,
$F(S\cup C)-F(S)$ as a function of red $S$ has degree at most
three, because every remaining monomial used at least one blue
coordinate. It is supported on red rank two and is nonnegative.
Again the vanishing fourth alternating sum makes it identically
zero. This proves the integer assertion.

Run both checks with Python 3.10 or later. No external packages
or files of precomputed assignments are needed.

~~~text
python -B red8.py
python -B local.py
~~~
