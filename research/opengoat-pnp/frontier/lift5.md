# Lifting at residual cap five from fifteen local checks per pair

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the proof and checker. This note has not
undergone peer review or formal verification.

Use either row family of the [matching argument](../uniform/matching.md),
with matched pairs and constant columns removed from the residual
coordinates. Suppose the residual caps are $5,s$, and with all pairs
absent the tables split modulo 63 on $Y=A\sqcup B$, $|A|=5$, $|B|=s$,
as $z_A,z_B$. Here $z_I(y)=2^{|I\cap y|}$. For each pair let $i$ be
the member with $F(\{i\})=2$. All inputs in the following test have
the constant columns absent.

**Theorem.** The proposed split extends modulo 63 through every
matched pair if and only if, for every such $i$,
$$
 F(\{i\}\cup S)=2^{1+|S|}\qquad(S\subseteq A,\ 1\le |S|\le2).
 \tag{1}
$$
There are five two-element and ten three-element inputs per pair.
Neither the number of pairs nor the size of $B$ is bounded. For
the full common family $\mathcal C$ the extended split also holds
over the integers.

The residual split is assumed. This theorem does not establish it
from the degree conditions. Condition (1) also remains a hypothesis
for the lifting direction.

## 1. Reflection on the first failing collection

Necessity follows immediately since the powers on these small sets
are less than 63. Suppose (1) holds and choose a first failure with a
minimum number $l$ of pairs represented by a single chosen member.
Whole pairs and constant columns can be removed as in Section 1
of the matching argument. By the [ratio bounds](liftrows.md),
$l=1$ or $2$.

Use the orientation identities of that note, fixing the $l$ pairs.
For a residual input $y=S\cup T$, $S\subseteq A$, $T\subseteq B$,
put $p=|S|$, $b=|T|$ and $k=p+b$. Let $u$ count doubled members
among the chosen singles. For $d(y)\in\{0,1\}$ write
$u'=u$ when $d=0$ and $u'=l-u$ when $d=1$. Put $J=2^q$ with
$0\le q\le5$. Thus
$$
 F\equiv J2^{u'}\pmod{63},\qquad
 h\equiv p+u+d\pmod2,\qquad
 q\equiv p+(l-1)d\pmod2.
 \tag{2}
$$
All values of $u$ between zero and $l$ occur. If $k+l\le4$, the
consecutive exponent residues $q,\ldots,q+l$ all have representatives
in $[0,k+l]$, so they cannot wrap around the period six and $q\le k$.
For $l=1$, (1) gives $q=p,d=0$ on the initial row $T=\varnothing$
through $p=2$. Indeed the orientation $u=1$ must have $h=p+1$,
which first forces $d=0$ by parity and then $q=p$. At $p=0$ this
holds by the singleton designation.

Write $\bar y=Y\setminus y$ and put $\sigma=(-1)^d$.
We have $d(\bar y)=d(y)$ by the balanced Walsh support of $\sigma$
modulo three, as in Section 2 of the ratio bounds. Let $R(y)$
count the deletions in $y$ that change the sign $(-1)^{p+d(y)}$.
Then
$$
 q(\bar y)\equiv q(y)+5-2R(y)\pmod6.                       \tag{3}
$$

Here are details of the reflection. On the original cube of size
$n=a+b_{\rm orig}$, let $t=(-1)^h$. Its Walsh support modulo three
is at level $a$. Thus complementation multiplies $t$ by $(-1)^a$
exactly, and the number of sign-changing flips is $a$ modulo three,
by the adjacency eigenvalue $n-2a$. Write $r_0$ for the number among
deletions. The full flip belongs to the label kernel, so $h-r_0$
is unchanged by it modulo three. The complementary deletion count
is the original count of sign-changing additions. Consequently the
complementary exponent is $h+a-2r_0$ modulo three, and parity gives
the same formula modulo six. At our input the deletion count equals
$u'+R(y)$ because deleting a chosen pair member gives a standard
predecessor. At its complement the single choices contribute $l-u'$
to the exponent in (2). Each other pair, now whole, and every
constant all-one column adds one to the exponent modulo six.
Subtracting these contributions, using that $a$ equals five plus
the number of pairs and the number of constant all-one columns,
gives (3).

## 2. Four degree constraints

Write $\bar J(y)=J(\bar y)$, $z=2^p$ and $\bar z=2^{5-p}$. The
following four functions vanish on the standard row $q=p,d=0$
with standard reflection. Their degree caps are in all residual
variables.

| Function | $l=1$ | $l=2$ | Cap | Modulus |
|---|---|---|---:|---|
| $f$ | $J-z$ | $J-z$ | $5-l$ | $7$ |
| $g$ | $\sigma J-z$ | $dJ$ | $6-l$ | $63$ for $l=1$, $7$ for $l=2$ |
| $u_0$ | $f-\bar J+\bar z$ | $f+\bar J-\bar z$ | $4-l$ | $7$ |
| $v_0$ | $\sigma(J+\bar J)-z-\bar z$ | $d(J-\bar J)$ | $5-l$ | $63$ for $l=1$, $7$ for $l=2$ |

The bound on $f$ follows from extracting both bits of every
designated pair in the difference from the proposed split.
For $l=1$, subtract the two orientations of that difference.
The result is $g$ modulo 63 and has degree at most five since at
least one paired bit was used. For $l=2$, extract one doubled bit
in the first pair and both bits in the second. Only the two single
choices of the second pair contribute. Their sum with the extraction
sign is
$$
 -3\big((2-d)J-2z\big)=-3(2f-dJ).
$$
This has degree at most four. Since $f$ has degree at most three
modulo seven, the claimed bound on $g=dJ$ follows. Finally
complementation multiplies each top monomial by $(-1)$ raised to
the degree of that monomial. The displayed combinations of $f,g$
with their reflections cancel the top degrees, giving the last
two bounds.

## 3. Induction on the second part

Fix $T\subseteq B$. Call the 32 pairs $(q,d)$ indexed by $S\subseteq A$
the row at $T$. We show that every row equals the initial row at
$\varnothing$. That initial row may be unknown. For $l=1$ we impose
(1) there, and for $l=2$ we make no additional assumption.

Suppose $b=|T|\ge1$ and all proper subsets of $T$ have the initial
row. Formula (3) gives the same reflection data on each of those
rows as at the initial row, since deletions of second-part inputs
preserve the sign there. On the current row, once the states on
the proper subsets of $S$ are known, the number of sign-changing
residual deletions for $d=0$ is
$$
 R_0=b\,d(S,\varnothing)
      +\sum_{i\in S}\big(1-d(S\setminus\{i\},T)\big).
$$
For $d=1$ it is $k-R_0$. This computes $\bar J$ by (3) without
requiring any unassigned entry of the current row. At $b=0$ the
same rule applies with the first term omitted.

For each function in Section 2 the coefficient of the monomial on
$T$ in the $B$ variables is the current function minus its initial
value as a function of $S$, by the induction hypothesis. For $b=0$
use the initial function itself. If the original cap is $c$, the
result has $A$-degree at most $c-b$. Therefore at each $S$ with
$p+b>c$ the coefficient computed by alternating differences on $S$
must vanish. These are the only degree tests needed.

For $b>6-l$ the constraints for $f,g$ force equality with their
initial functions everywhere. For $l=1$, $f$ fixes $q$ modulo
three and (2) fixes its parity. The unit $J$ then lets $g$ recover
$d$. For $l=2$, $f$ fixes $J$ modulo seven and $g$ fixes $d$, after
which (2) again fixes $q$ modulo six. Thus only $0\le b\le6-l$
need be checked.

## 4. Finite verification

The self-contained [C++17 checker](lift5.cpp) visits $A$ masks in
increasing integer order, so all proper submasks are already known.
For each mask it tries both $d$ and all allowed $q$ from (2), the
small-input bound and the initial tests. Section 3 gives the
reflected powers. For every required zero coefficient the program
computes the unique permitted value modulo the indicated modulus
from the proper-submask coefficients by inclusion–exclusion.
It retains exactly the choices meeting these tests.

For each initial row it is enough to use one representative under
permutations of the five $A$ bits. All restrictions and degree
conditions are invariant under these permutations. The checker
explicitly applies all 120 permutations and verifies the resulting
orbit coverage. At every $b>0$ it requires exactly one surviving
row per representative and verifies equality with that initial
row. It also checks that the two-pair initial row is standard.

Compile and run, for example, with

~~~text
g++ -O2 -std=c++17 lift5.cpp -o lift5
./lift5
~~~

The counts include the root and complete assignments as nodes.
Entries with $b>0$ sum over the orbit representatives.

~~~text
l=1 orbits=70
b  nodes  leaves
0 1333092 4832
1 64236445 70
2 76413 70
3 4480 70
4 2310 70
5 2310 70
l=2 orbits=1
b  nodes  leaves
0 51457 1
1 231 1
2 43 1
3 34 1
4 33 1
~~~

Thus all rows are independent of $B$. In particular
$U=J/z_A$ and $V=1/U$ modulo seven depend only on $A$. The
second constraint in (2) of the [ratio bounds](liftrows.md)
requires $z_B(V-1)$ to have degree at most $s-l$. Its coefficient
on the full $B$ monomial is $V-1$, so $V=U=1$ modulo seven.
Section 2 of those bounds rules out the remaining sign discrepancy.
This contradicts the existence of a first failure.

For $\mathcal C$, apply the [covering-radius theorem](../uniform/cover.md) as
in Section 6 of the matching argument. A first integer discrepancy
after this modular split would have minimum 3-adic valuation at
least two and require radius at least six. Clearing the constant and
matched positions and complementing the five residual positions
together gives radius at most two on that side, a contradiction.
