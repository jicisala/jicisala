# Triple errors with eleven blues and ordinary quartets

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

Assume the [quartet hypotheses](quartets0.md) with $b=11$.
Thus there are five reds and eleven blues, and no pair is active.
Assume additionally that every triple with one red and two blues
is ordinary.

**Result.** Unless the table splits exactly, there must be at least
72 active all-blue triples. More precisely their family $\mathcal H$
must have one of two forms.

* On nine of the blues, $\mathcal H$ contains every triple except
  the blocks of a Steiner triple system. The other two blues occur
  in no member of $\mathcal H$. There are 72 members.
* All eleven blues occur. Exactly four blue pairs occur in no
  member, and these pairs form a four-cycle. At each of its vertices
  the link in $\mathcal H$ is a complete graph on eight vertices
  minus a perfect matching. There are at least 102 members.

In particular, additionally checking any 94 of the 165 blue triples
suffices. These restrictions do not claim the existence of either
type of exceptional table.

## A polynomial on eleven bits

Use the notation $D_i$ and formula (2) in [the quartet argument](quartets0.md).
Fix a red $i$ and put $P(Y)=D_i(Y)$ modulo seven, $Y\subseteq B$.
Write $m(Y)$ for the number of members of $\mathcal H$ inside $Y$.
The signed triple count $H$ in that formula is $-m(Y)$ on this
face. Thus $P$ vanishes on layers $s=|Y|\equiv1\pmod3$, and on
other layers it vanishes exactly when $m(Y)\equiv0\pmod3$.
It vanishes through size two. On a blue triple $T$ we have

$$
 P(T)=0 \quad(T\notin\mathcal H),\qquad
 P(T)=3F(\{i\}\cup T)\in\{3,6\}\quad(T\in\mathcal H).
$$

Indeed the four-set is ordinary, and in the second case $d-r=-1$
modulo three. Its exponent is one or three.

Let $P_j(Y)$ denote the sum of the values on the $j$-subsets of $Y$.
By degree at most five and vanishing at size four,

$$
 P(Y)=\binom{s-4}{2}P_3(Y)+P_5(Y)\qquad(s\ge5).
$$

This follows by interpolation since the multiplier on $P_3$
is one at three and zero at four and five. In particular
$P_5=-3P_3$ on seven-sets. Summing this over the seven-sets
of an $s$-set gives
$$
 \binom{s-5}{2}P_5=-3\binom{s-3}{4}P_3.                 \tag{1}
$$
At $s=10$ the left multiplier is ten and the right one is
zero modulo seven. Hence $P_5=0$, and $P=0$ forces $P_3=0$
as well since $\binom62=15$. Summing over the ten-sets gives
$P_3(B)=P_5(B)=0$, each triple and quintet counted eight and
six times respectively. Thus $P(B)=0$ and $m(B)\equiv0\pmod3$.

At every blue pair the neighbor equation of [the quartet argument](quartets0.md)
makes the number of triples of $\mathcal H$ through it a multiple of
three, since all its red extensions are ordinary. Summing this
over pairs containing a given vertex counts each incident triple
twice. Hence vertex degrees too are multiples of three.
By inclusion-exclusion this gives $m(Y)\equiv0\pmod3$ on every
nine-set. Therefore $P(Y)=0$ there. At $s=9$, (1) gives
$P_5=3P_3$ and interpolation gives $P=-P_3$ modulo seven,
so $P_3=0$ on each nine-set. Taking the alternating sum over
$B$, the two ten-sets and the nine-set obtained by deleting
one or both members of a pair, we conclude
$$
 \sum_{T\supseteq E,\ |T|=3}P(T)=0\pmod7
 \qquad\text{for every blue pair }E.
$$

## Counting incidences

Label each member $T$ by $P(T)/3\in\{1,2\}$ modulo seven.
At a blue pair, the number $d$ of incident members is a multiple
of three between zero and nine. If $w$ of them have label two,
$d+w$ is divisible by seven. The only possibilities are
$(d,w)=(0,0),(6,1),(9,5)$. Call a pair covered when $d>0$.
Write $y,z$ for the numbers of pairs with $d=6,9$ respectively.
Then $|\mathcal H|=2y+3z$ is divisible by three, so $3\mid y$.
Also $y+5z$ counts label-two triples three times, giving $3\mid z$.

At a vertex with $a$ covered neighbors and $c$ pairs of degree nine,
the counts $6a+3c$ and $a+4c$ are both even, by counting incident
triples and incident label-two triples twice. Thus $a,c$ are even.
Whenever $a>0$, an incident covered pair has at least six extensions,
so $a\ge7$ and hence $a=8$ or $10$. A pair of degree nine requires
both endpoints to have ten neighbors.

If fewer than eleven vertices occur and $\mathcal H$ is nonempty,
every occurring vertex has eight covered neighbors. Ten occurring
vertices would give 40 covered pairs, impossible since $3$ divides
$y+z$. Thus there are nine. Each pair on these nine occurs six
times out of seven possibilities, so the omitted triples form a
Steiner triple system, meaning each pair occurs exactly once in
the omitted family.

Otherwise suppose all eleven occur. The uncovered pairs form
disjoint cycles, since each vertex has zero or two uncovered
neighbors. For two nonadjacent vertices in this graph with two
uncovered neighbors each, the two neighbor sets must intersect.
Otherwise four of the nine possible extensions of their covered
pair are impossible. Consequently there is at most one cycle,
of length at most five. The number of uncovered pairs is
$55-y-z\equiv1\pmod3$, forcing exactly a four-cycle.
At each cycle vertex the eight covered neighbors form a link
graph of degree six, as each of its covered pairs has degree six.
This is the asserted graph. Finally $|\mathcal H|=102+z$.

## When there are no active blue triples

If $\mathcal H$ is empty then each $D_i=0$. As in [the last step
of the quartet argument](quartets0.md#the-other-triples), the
blue degree of $F$ drops to three modulo seven. Fix two reds
and mark the blue coordinates forming active triples with them.
The same five-mark argument gives at most four marks. By (4)
there, the polynomial
$$
 W=(F^c-2F)(F^c-4F)
$$
has degree at most six and is nonzero exactly when the number
of selected marks is nonzero modulo three and the number of
selected unmarked coordinates is a multiple of three.

With no marks selected $W$ vanishes, so every monomial has a
marked bit. If there are one to three marks, select just one
and vary eight unmarked bits, leaving the rest zero. The
restriction has degree at most five. With four marks, every
monomial of unmarked degree five has a coefficient linear in
the marked bits with no constant term. These coefficients vanish
on every selection of three marks. The four triple sums of their
linear coefficients are zero, forcing all coefficients equal
and then zero modulo seven. Select one mark and vary the seven
unmarked bits. Now the degree is at most four.

In the eight-variable case, writing $W_j$ for the restricted
layer sums, we have
$$
 W_0+W_1+W_2+3W_4+4W_5+6W_7+6W_8=0\pmod7.
$$
In the seven-variable case the same identity holds with $W_8$
omitted. For a degree-$t$ monomial substitute
$W_j=\binom{n-t}{j-t}$ for $0\le t\le n-3$, $n=8,7$, using
zero when $j<t$. The coefficient sums are multiples of seven
in both cases. Thus the empty value must vanish after selecting
a single mark, contrary to the support of $W$.

There are therefore no marks. The [red-triple argument](quartets0.md#the-other-triples)
now excludes all remaining triple errors, so the [triple and
quartet criterion](lifting.md) gives an exact split.
