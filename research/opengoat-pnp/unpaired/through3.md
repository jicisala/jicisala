# A triple test for the quintic problem modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the argument and arithmetic checks. This research note has not undergone peer review or Lean verification.

Suppose $|X|=5+b$, $b\ge0$, with integral $0\le h(S)\le|S|$ on all subsets.
The multilinear membership polynomials of $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$ have degrees at most $5,b$ respectively **modulo 63**.
Let $A$ be the red coordinates, those with $h(\{v\})=1$, and
$s(S)=|S\cap A|$. An essential coordinate modulo seven is one whose
flip changes $F$ modulo seven at some input.

**Theorem.** The conclusion $|A|=5$ and $h(S)\equiv s(S)\pmod6$ on
every input follows under either of the following hypotheses.

* The exponents agree with $s$ through size four.
* The exponents agree with $s$ through size three, and at most ten
  coordinates are essential modulo seven.

In particular the second condition on essential coordinates is automatic
for caps five and five. The result concerns residue tables and assumes
agreement on the indicated small inputs.

## 1. From four to all input sizes

By [quintic reflection](../frontier/quintic.md#1-sign-constraints) and
the [neighbor identity](../frontier/balanced.md#reflection),
$p=|A|\equiv5\pmod3$ and
$$
 y=h(X\setminus S)\equiv x+5-2r\pmod6,
 \qquad x=h(S)\bmod6,
$$
where $r$ counts deletions changing the exponent parity. Take $y$ in
$0,\ldots,5$ as well. The sign reversal under complement supplies the
parity in this formula. The count of all sign-changing flips at any
input is five modulo three, by the level-five adjacency eigenvalue
$|X|-10$ modulo three.

The symmetric sum $P=F+F^c$ has degree at most four modulo 63 by
cancellation of its quintic terms. Under agreement through size four
it has values $2^s+2^{5-s}$ on these inputs. Thus it is everywhere
given by the binomial polynomial
$$
             H(s)=33-15s+9\binom{s}{2}-3\binom{s}{3}+3\binom{s}{4}.
$$
Indeed this agrees for $0\le s\le4$ and has degree at most four on
membership bits. It also agrees at $s=5$. At six reds it gives 63,
impossible for the sum of two powers from $1,2,4,8,16,32$ modulo 63.
This leaves $p=2,5$. Since $P(X)=P(\varnothing)=33$ and $H(2)=12$,
we have $p=5$.

Sums of unordered pairs from these six powers are distinct modulo 63
by binary expansion and the range $[2,64]$. Hence either $h\equiv s$
or $h\equiv5-s$ modulo six. The discrepancy $D=F-2^s$ is homogeneous of
degree five modulo 63 and $D^c=-D$. Its value at red rank $i$ is zero
or $c_i=2^{5-i}-2^i$. A nonzero coefficient at a five-set is its value
there. Choose such a coefficient with least red rank $i$, if any. By
complementation the complementary input must also contain a nonzero
coefficient, so $i\le2$.

For $i=0$, fix the blue five-set of this coefficient and select a
single red bit. The row with that red bit present and all other reds
absent vanishes modulo seven since $c_1=14$. Its coefficient at the
blue five-set is still $c_0=31$ by homogeneity, a contradiction.
For $i=1,2$ fix the blue part $J$ of the witness. Write $z(I)$ for
the coefficient on $I\cup J$ at each red $i$-set $I$. For every red
set $W$ smaller than $i$ the complementary red row vanishes, by
minimality and $D^c=-D$. Its coefficient at $J$ is the sum of $z(I)$
over sets disjoint from $W$. By inclusion-exclusion on all subsets of
any red $(i-1)$-set $L$, the sum over $I\supseteq L$ is zero as well.
Choose $L$ inside the witness. This would give a positive multiple at
most five of $c_1=14$ or $c_2=4$ vanishing modulo 63, impossible.
This proves the first assertion.

## 2. Restricting to ten coordinates

Now assume agreement through size three and the essential-coordinate
bound. Adjoin dummy blue bits if needed to reach ten coordinates,
multiplying $G$ by the corresponding factors $1+x_v$. Choose a ten-set
$Y$ containing all essential coordinates modulo seven. In particular
all reds lie in $Y$.

Every four-set $S$ containing a bit outside $Y$ is already correct.
Deleting this bit gives $x\equiv s\pmod3$, since the value of $F$
modulo seven is unchanged. Likewise $y\equiv5-s\pmod3$ by using the
complement of the deletion and reflection there. An incorrect $x$
between zero and four must differ from $s$ by three and reverse parity.
Then $r=4-s$, so reflection forces $x+3s-8\equiv0\pmod3$. This gives
$s=2$, which has no such alternative exponent.

Consequently $P-H(s)$ vanishes through size three and on four-sets
meeting the outside bits. Its degree is at most four, so $P$ depends
only on $Y$ modulo 63. It is therefore symmetric under complementation
within $Y$. The restricted $G_Y$ has degree at most five **modulo seven**,
since $G\equiv G_Y\prod_{v\notin Y}(1+x_v)$ there, and one can extract
the product of all outside bits. Thus
$$
          Q(S)=G_Y(S)+G_Y(Y\setminus S)
$$
is symmetric of degree at most four modulo seven. Since
$h(Y\setminus S)\equiv y\pmod3$ on $S\subseteq Y$, where $y$ still
uses the full complement, this formula gives
$$
 P(S)\equiv2^x+2^y\pmod{63},\qquad
 Q(S)\equiv2^{|S|-x}+2^{10-|S|-y}\pmod7.
$$
The exponents in the last formula may be reduced modulo three.
Through size three the respective tables equal $H(s)$ and
$H(|S|-s)$. Thus on $Y$ the two differences from these polynomials
are homogeneous quartics in their respective rings.

## 3. Two local lists

At a four-set with $i$ reds and exponent $x$, let $e,d$ be the two
quartic discrepancy coefficients. With $r=i$ for correct parity and
$r=4-i$ otherwise, compute $y$ by reflection. Then
$$
 e=2^x+2^y-H(i),\qquad
 d=2^{4-x}+2^{6-y}-H(4-i).
$$
Call the four-set bad if its parity is wrong.

The [checker](through3.py) computes two lists of pairs of sorted
strings $u,v$ of four-set exponents. In each list the first string
corresponds to a red bit being added or removed, the second to a blue
bit. Separate sorting loses no information needed for these tests.

* For a triple with $i$ reds, `up(p,i)` uses all seven extensions
  in $Y$, with string lengths $p-i$ and $7-p+i$. Require
  $$
     \sum e\equiv(15-3p)[i=3]\pmod{63},\qquad
     \sum d\equiv(3p-15)[i=0]\pmod7.
  $$
  In a symmetric quartic the sum of fourth coefficients through a
  triple is minus twice its cubic coefficient, by comparing that
  coefficient under complement. The baseline $H$ has cubic coefficient
  $-3$ and fourth coefficient $3$ on pure red sets for $P$, and on
  pure blue sets for $Q$. Subtraction gives the formulas. Also the
  numbers of bad extensions of the two colors agree modulo three by
  the neighbor identity at the triple. Extensions outside $Y$ are
  already correct.
* For a five-set with $i$ reds, `down(i)` uses all five deletions,
  with string lengths $i$ and $5-i$. If $a,c$ count the bad red and
  blue deletions, try each exponent $x=0,\ldots,5$. Use $r=i-a+c$ if
  $x\equiv i\pmod2$, and $r=5-i+a-c$ otherwise. Compute $y$ by
  reflection. Require
  $$
        H(i)+\sum e\equiv2^x+2^y\pmod{63},\qquad
        H(i)+\sum d\equiv2^{5-x}+2^{5-y}\pmod7.
  $$
  This is quartic interpolation, using $H(5-i)=H(i)$.

The checker also verifies a symmetry of these **lists**. Exchange
the two strings and replace each exponent $x$ by $4-x$, sorting again.
This takes `up(p,i)` to `up(10-p,3-i)` and `down(i)` to `down(5-i)`.
We use this finite check because the two moduli differ. The resulting
local conditions on a labeled assignment are preserved by exchanging
colors and replacing each four-set exponent by $4-x$.

## 4. Forcing all four-set exponents

There are two cases up to this list symmetry, since $p=2,5,8$.

**Two reds.** The first strings in `up(2,1)` show that each four-set
with both reds has exponent $0,2$ or $4$. In `up(2,2)` the second
strings using just these digits are constant. Therefore every pair
of blues at the two reds gives the same exponent, by comparing
pairs sharing a blue.

* Exponent zero is impossible since `down(2)` has no second string
  `000`.
* For exponent four the second string `444` in `down(2)` forces first
  string `22`. Thus every four-set with one red has exponent two, in
  conflict with the required second string `111222` in `up(2,1)`
  when the first is `4`.
* For exponent two, `up(2,1)` requires second string `111111`, so
  every four-set with one red has exponent one. Then `up(2,0)`
  requires second string `22333`. Yet `down(1)` with second string
  `1111` requires first string `0`, forcing every all-blue four-set
  to have exponent zero.

**Five reds.** For each blue bit $v$ let $x_v$ be the exponent on
the four blues omitting $v$. Each pair of these five values occurs as
a second string in `up(5,0)`. Thus they are all in $\{0,1\}$ or all
in $\{3,4\}$. By `down(0)` the sorted string is `00000` or `01111`.
The same `up(5,0)` list now forces all one-red four-set exponents to
lie in $\{0,1\}$.

Count the one-red four-sets with exponent zero, writing $N$ for
their number. By `up(5,0)` the blue triple omitting $v,w$ has exactly
$x_v+x_w$ such red extensions. Thus $N=4\sum_v x_v$. By `down(1)`,
for each red bit and the four blues omitting $v$, exactly $x_v$ blue
deletions have exponent zero. Each one-red four-set is counted twice
this way, so $2N=5\sum_v x_v$. Hence all $x_v$ vanish and $N=0$.

By the verified list symmetry all four-red and three-red four-sets
are correct as well. Finally `up(5,1)` with second string `111`
forces first string `2222`. This settles the remaining four-sets.
Section 1 proves the desired split.

## Reproduction

Run **python -B through3.py** using Python 3.10 or later. The numbers
of string pairs, ordered by increasing red count, are
```text
up 2 [18, 5, 7]
up 5 [6, 17, 17, 6]
down [10, 12, 28, 28, 12, 10]
All local pattern checks passed.
```
