# A modular slope test for unequal caps with ten essential coordinates

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof and arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $|X|=5+b$ with $b\ge0$, and let $0\le h(S)\le |S|$ be integral.
Suppose $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear
membership degrees at most $5,b$ modulo 63. Assume that at most ten
coordinates are essential modulo seven, meaning that a flip there
changes $F$ modulo seven at some input.

**Theorem.** If
$$
        h(S)-h(J)\not\equiv2\pmod3
        \qquad(J\subset S,\ |S|=|J|+1\le3),
$$
then exactly five coordinates are red (singleton exponent one), and
$h(S)$ is congruent modulo six to the number $s(S)$ of reds in $S$.

This strengthens the [unequal-cap corollary](slopes.md#5-unequal-caps).
The increments can include jumps of three on triples. Their treatment
uses the degree of the difference in an inessential coordinate.

## 1. Projecting the low-rank tests

Pad by dummy blues if needed to reach ten points. Choose a ten-set
$Y$ containing all coordinates essential modulo seven, hence all reds.
Call the other coordinates outside. We can take $Y$ to contain every
point if $b\le5$. As in [the earlier projection](through3.md#2-restricting-to-ten-coordinates),
the restriction $G_Y$ has degree at most five modulo seven by extracting
the product of all outside bits. Use the two quartics
$$
 P(S)=F(S)+F(X\setminus S)\pmod{63},\qquad
 Q(S)=G_Y(S)+G_Y(Y\setminus S)\pmod7 .
$$
The first is on $X$ and the second on $Y$. On $S\subseteq Y$ of
size $m$, with $x=h(S)$ and $o$ odd immediate predecessors, put
$$
 r=\begin{cases}o&x\text{ even},\\m-o&x\text{ odd},\end{cases}
 \qquad y=(x+5-2r)\bmod6 .
$$
By [reflection](../frontier/balanced.md#reflection), $y$ is the
full complementary exponent modulo six. Since deleting outside
coordinates leaves an exponent unchanged modulo three, we have
$$
 P=2^x+2^y\pmod{63},\qquad
 Q=2^{m-x}+2^{10-m-y}\pmod7 .
$$
The exponents may be reduced modulo six. In particular the
restriction of $P$ to $Y$ is symmetric under complement in $Y$
**modulo seven**. No such assertion modulo 63 is needed here.

All pairs containing outside points are unchanged on deleting those
points since their exponents are below three. At a mixed pair, an
outside extension is also unchanged, since the pair has exponent one
by the slope test. Thus the neighbor law holds within $Y$ at the
empty input, singletons and mixed pairs. After projection the two
factors may still be exchanged in calculations modulo seven, since
the complementary exponent becomes $10-m-y$ and the count $r$
becomes $m-r$. The number of parity changes in $Y$ then becomes
ten minus its previous value, still five modulo three.

Apply the [odd-pair argument](slopes.md#2-the-odd-pure-pairs)
modulo seven. It only uses the neighbor law at these positions.
Specifically the possible red counts are $2,5,8$. At two reds,
after exchange if needed, $7\mid E$ and $3\mid E$ by the blue
degrees, with $E$ as in that argument. Both alternatives $0,21$
are excluded there modulo seven. At five reds apply the four-clique
exclusion in both orientations. Thus every pair is exact in $Y$,
hence everywhere. Mixed triples are exact by the slope test.

In $Y$, the sum of the two components in the singleton incidence
identity (1) of [the slope proof](slopes.md) now gives $-36n_i=0$
modulo seven, counting through each vertex $i$ its monochromatic
triples of exponent one or two. Thus $n_i=0$ by the bound six.
A triple with an outside point has exponent congruent to the
remaining pair's exponent modulo three. We have proved that all
monochromatic triples in $X$ have exponent zero or three. Call a
monochromatic triple *reversed* if it is wrong. All red triples
have the same status since the three red extensions of each red
pair have common parity by the full neighbor law.

## 2. Local tests on quartets

Write $H(i)=2^i+2^{5-i}$. Subtract $H(s)$ from $P$ and $H(m-s)$
from $Q$. These baselines are symmetric quartics on their respective
ground sets since each counts only five coordinates. The resulting
differences vanish through pairs. Their cubic coefficients at a triple
are its raw discrepancies and their fourth coefficients at a quartet
are its raw discrepancies minus the four cubic coefficients there.
A reversed RRR contributes $(21,-21)$ and a reversed BBB contributes
$(-21,21)$, with the second entry always taken modulo seven.

For a triple $T$ in $Y$ we will use the following two conditions when
each extension outside $Y$ has the same exponent as $T$ and its
fourth coefficient for $P$ is zero.

* The sum of fourth coefficients through $T$ in $Y$ equals minus
  twice the cubic coefficient at $T$, in both components. This is
  the cubic coefficient identity for a complement-symmetric quartic
  on its own ground set.
* The number of parity-changing flips at $T$ within $Y$ is five
  modulo three.

These conditions apply immediately at RRR and RRB. At RRB an
outside extension has exponent two, and every triple inside it
is correct. At RRR, write $z=3$ or $0$ for the common red exponent.
An outside extension has exponent $0$ or $3$. The other three
deletions have exponent two, so a change from $z$ changes $r$ from
three to one or from zero to four. Either violates the required
equality of complementary exponents modulo three by reflection.
Hence the exponent is $z$. In both cases the raw $P$ discrepancy
on the quartet equals the cubic discrepancy on its RRR triple.

Here are the necessary local lists when all triples of a color are
reversed. They are used first for red. We use the blue lists later,
after justifying the two conditions for blue triples. At a reversed
triple the two conditions on the seven extensions give only the
following sorted strings of quartet exponents, in either color,
$$
                      0000011,\quad 3344444 .
$$
Hence all quartets in $Y$ with at least three points of that color
have digits in the same palette $\{0,1\}$ or $\{3,4\}$. Indeed
any two pure triples meeting in a pair share an extension, and
these triples are connected under one-point exchanges.

At a five-set with four or five points of this color, interpolate
both quartics, adding to the baselines all the cubic and fourth
coefficients inside the set. Check against the reflected values
for its exponent $0,\ldots,5$, taking $o$ from the five quartet
digits. Within a single palette, the lists below give the strings
of those digits and the possible exponents on the five-set.

| Reversed color | Its count | Quartet string and allowed exponent |
|---|---:|---|
| Red | 5 | $00001\ (0,3)$ or $11111\ (2,3)$ |
| Red | 4 | $00001\ (1,4)$ or $33344\ (1,2)$ |
| Blue | 5 | $33333\ (2,3)$ or $34444\ (2,5)$ |
| Blue | 4 | $00111\ (3,4)$ or $34444\ (1,4)$ |

For red the pure five-set forces the first palette. Count quartet
digits one. For blue the pure five-set forces the second palette and
we count digits three. In both cases let $k,N$ count these digits
on pure and mixed quartets respectively. Summing over pure triples
gives $4k+N=20$. Summing over the 25 five-sets with four points of
this color gives $5k+2N=25$. Thus $k=5,N=0$.

Consequently if red is reversed, the RRRR and RRRB exponents in $Y$
are respectively one and zero. If red is correct, they are four and
three by the [pure-color argument](through3.md#4-forcing-all-four-set-exponents)
for five reds. That argument on the red side uses only the two
conditions at RRR and interpolation on five-sets with four or five
reds, so no information on pure blue triples is required. Finally at
RRB, the three red extensions all have exponent $z$. The two
conditions above force the four blue extensions to have exponent
two in either case. Run **python -B slopes7.py** with Python 3.10
or later to verify the local lists and this last test.

## 3. The derivative in an outside bit

Suppose some reversed blue triple consists of an outside point $d$
and two other blues $a,b'$. Fix any three reds $i,j,k$. Consider
$$
              Z(U)=F(U\cup\{d\})-F(U),
              \qquad U\subseteq\{i,j,k,a,b'\}.
$$
It has degree at most four modulo 63. We compute its boundary values.

The preceding descriptions of RRRB and RRBB hold for any choice
of blues, since a quartet of either type meeting the outside has
already been evaluated in Section 2. A quartet with one red and the
three blues $a,b',d$ has exponent one or four by reduction modulo
three. Its four triple exponents are odd. The complementary exponent
must be four modulo three, by deleting $d$ and using reflection at
RBB. Only exponent four satisfies this. Its raw $P$ discrepancy is
zero, so its fourth coefficient for the discrepancy is $21$.

On $U$ containing at most one of $a,b'$, the derivative is zero.
For $|U|\le3$ this follows from the triples and quartets already
determined. If $|U|=4$ then $U$ is RRRB. Adding $d$ changes no
$P$ value, since the discrepancy coefficients containing $d$ inside
the new set vanish. Here $P(U)=12$ in the correct red case and $33$
in the reversed case. Sums of two powers from $1,2,4,8,16,32$ are
distinct for distinct unordered pairs modulo 63 by binary expansion
and the range $[2,64]$. Hence the only possibilities for the new
exponent are $2,3$ or $0,5$ respectively. It must equal $z$ by
reduction modulo three.

On $U$ containing both $a,b'$, with zero or one red, $Z$ equals
$7$ or $14$ respectively. For two reds, $P(U)=12$ since RRBB is
correct. Adding $d$ contributes the reversed blue cubic coefficient
$-21$ and two fourth coefficients $21$, giving $P(U\cup\{d\})=33$.
Reduction modulo three now forces exponent five there. Thus $Z=28$.

The vanishing fifth coefficient of $Z$ forces
$$
          Z(\{i,j,k,a,b'\})=3\cdot28-3\cdot14+7=49\pmod{63}.
$$
A change of $49$ between powers with the same exponent modulo three
can only be $2^1-2^4$. But on this RRRBB set before adding $d$ the
value of $P$ is $12$ or $33$. Indeed the only possible nonzero
discrepancy coefficient there is the reversed red cubic $21$. Neither
sum permits exponent four. This contradiction excludes every reversed
blue triple meeting the outside.

## 4. Finishing inside the ten-set

By the neighbor law at a blue pair in $Y$, all three blue extensions
in $Y$ now have common parity. Hence the pure blue triples of $Y$
are all correct or all reversed. At a BBB triple an outside extension
has the same exponent by the reflection calculation of Section 2,
since the other three triples in the quartet have exponent zero.
Its fourth discrepancy coefficient for $P$ therefore vanishes.
This justifies both local conditions at BBB.

Suppose blue in $Y$ is reversed. By Section 2, pure blue quartets
have exponent three and RBBB quartets exponent four. On the five
blues and one red, the sums of $F$ in ranks zero through four are
respectively $1,7,20,100,200$. At rank five the pure set contributes
$4$ or $8$ and the five others contribute $10+14t$ with $0\le t\le5$,
by the five-set lists. Thus the vanishing sixth coefficient requires
a power of two congruent modulo 63 to
$$
                   26+14t\qquad\text{or}\qquad30+14t .
$$
None of these twelve residues is such a power.

All blue triples are therefore correct. The same
[pure-color argument](through3.md#4-forcing-all-four-set-exponents)
now gives exact pure blue quartets in $Y$. On the five blues of $Y$
we have $P=33$ by interpolation, so on the five reds we also have
$P=33$ modulo seven. Reversed red would yield pure red quartets
all of exponent one and a pure red five-set of exponent two or
three, giving $P=12$ by reflection. Since $33$ and $12$ **agree**
modulo seven, we must use the full modulus for this comparison.
Every discrepancy coefficient of $P$ meeting the outside vanishes
through degree four. For quartets containing outside bits, Sections
2 and 4 cover RRRB, RRBB and BBBB. For RBBB the other three-point
inputs are now correct, so the same reflection calculation as in
Section 3, with three odd predecessors, forces exponent one.
Thus $P$ is independent of the outside bits modulo 63. Its
complement symmetry gives $P=33$ modulo 63 on the five reds,
excluding the reversed case.

All triples are exact, and the [triple test](through3.md) gives
the result on the entire ground set.
