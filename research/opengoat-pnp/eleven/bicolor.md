# One exceptional pair of each color

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

**Claim.** With caps $(5,6)$, five red coordinates and six blue coordinates,
there is no solution with all pairs ordinary except one red pair $D$ in
state $(0,7)$ and one blue pair $E$ in state $(2,1)$. A state on $S$ is
$(x,y)=(h(S),h(X\setminus S))$. The ordinary pair state is $(i,5-i)$ for
a pair containing $i$ red coordinates.

We use the [height bound and population equations](../higher/flowproof.md)
with height eight. Write $[a]$ for the least nonnegative residue modulo
three, and $w(S)$ for the residue of the number of odd immediate
predecessors. Here and below a set is odd when its first exponent is odd.
With $k=|S|$ and $r=(x+5-y)/2$, the formula for $w$ is $[r]$ for even $x$
and $[k-r]$ for odd $x$. Both exceptional pair exponents have ordinary
parity. Thus a triple with $i$ red members has $w=[i(3-i)]$. The allowed
states are the lists `PURE` for monochromatic triples and `MIX` for
the others in [ranks.py](ranks.py).

## Integer certificates

The [checker](bicolor.py) starts with `splits()` from [parity.py](parity.py).
Of its outputs, 5,852 have the specified pair counts $(1,0,0,1)$. They give
15 distinct inventories of the 13 triple states. Each output also specifies
the part of that inventory with at least two reds.

For each candidate record $q$, the counts $z$ of states in the lower
half of the cube obey $Kz=q$. These equations record the candidate
inventories and any individual states fixed along the way. Write
$Az\le b$ for the other population rows, with equality on the first
$m$ rows. For each integer vector $(v,u)$ in [bicolor.json](bicolor.json)
the checker requires $u_i\ge0$ after those equality rows. Therefore

$$
 v\cdot q+u\cdot b \ \ge\ (v^tK+u^tA)z
 \ \ge\ 1024\min_j (v^tK+u^tA)_j.
$$

The last inequality uses $z\ge0$ and $\sum z_j=1024$. A violation
discards the candidate. All checks use integer arithmetic. The search
for weights used numerical optimization, which is unnecessary to verify
them. No invariance of $h$ under permutations within a block is assumed.

## Counting through the exceptional pairs

The nine triples containing $D$ comprise three pure and six mixed triples.
Those containing $E$ comprise four pure and five mixed triples. Their
odd counts are respectively congruent to three and five modulo three
by the successor rule at the two pairs. Enumerate these two inventories
separately, bounded by the global inventory, and check them with the
marked pair as a block of size two and the two remaining colors as blocks.

Join two surviving inventories only if they have the same global counts
and some split can accommodate both. Indeed triples through $D$ belong
to the part with at least two reds and triples through $E$ to its
complement. The joint system uses the four blocks $D$, remaining reds,
$E$, remaining blues, of sizes $(2,3,2,4)$. Test the joint inventories,
then append every compatible split and test again.

One of the 24 surviving records has 16 pure triples of state $(0,5)$.
Of its three all-red triples through $D$, two have state $(0,5)$ and one
has state $(3,8)$. The seven other all-red triples
have state $(3,2)$. There are exactly five mixed triples of state $(0,1)$,
all through $E$, and none of state $(3,0)$.

Take the red vertex $v$ outside $D$ with $D\cup\{v\}$ in state $(3,8)$.
Put $R=(F+F^c)/3$ with $F=2^h$ and $F^c(S)=F(X\setminus S)$.
It has degree at most four and is invariant under complementation.
For the ten coordinates other than $v$ let
$s_j=\sum_{|U|=j}R(U\cup\{v\})$. The averages $s_j/\binom{10}{j}$
are polynomial in $j$ of degree at most four, by averaging each monomial.
The singleton and pair totals of $R$ are 96 and 415, and the pair
total at $v$ is 52. Interpolating at $0,1,8,9,10$ gives

$$
 s_2=-21\cdot6+6\cdot52+(415-52)-6(96-6)+21\cdot11=240.
$$

But the six all-red triples through $v$ give $88+5\cdot4$.
All 39 mixed triples through $v$ give at least four each except
$E\cup\{v\}$, which gives one. This yields at least 261, a contradiction.

## Four-element sets and exact predecessor counts

For all 23 other records every triple through $D$ is odd.
Select two mixed entries from each marked inventory for the four
triples inside $D\cup E$. Enumerate the state of $D\cup E$
with the corresponding predecessor residue.

For $S=D\cup\{i,j\}$ the two predecessors containing $D$ are odd.
The number of odd predecessors containing just one member of $D$
is in $\{0,1,2\}$, hence equals $[w(S)-2]$. Sum this identity
over each block type of the pair $\{i,j\}$. Each triple on the
other side occurs once. Add these six equalities to the population rows.

The 29 survivors each have both triples $E\cup\{v\}$ with $v\in D$
in state $(0,1)$. The parity of $E\cup\{v\}$ over the nine choices of
$v$ has just two possible distributions. In the groups $D$, remaining
reds, remaining blues, the counts of odd extensions are $(0,1,4)$ or
$(0,0,2)$. Also record whether the unique triple of remaining reds
is in state $(0,5)$, respecting the all-red inventory.

For $S=E\cup\{i,j\}$ let $l$ count its odd predecessors through
$E$, and $c$ the odd predecessors containing just one member of $E$.
Then $c=[w(S)-l]$. For each $t=0,1,2$ one has

$$
 [w(S)-t]-[l-t]\ \le c\ \le
 2-[2-w(S)+t]+[t-l].
$$

Both follow from $[a]-[b]\le[a-b]$, applied once to $c$ and once
to $2-c$. Sum over each block type of $\{i,j\}$. The distribution
of $l$ is exactly determined by the extension counts within the three
groups. In particular the calculation needs no assignment of odd
extensions to individual labels. The sum of $c$ counts the corresponding
odd triples with exactly one member of $E$. The first distribution
is eliminated and ten records remain for the second.

## The remaining faces

All three pure triples of state $(1,6)$ use $D$ and all other pure
triples have states $(0,5)$ or $(3,2)$. Among the four triples of the
four remaining blue coordinates, enumerate the number $j$ of triples
of state $(3,2)$ from zero through four, and the state of that blue
four-set with $w=[j]$. Two records remain. Both have three all-red
triples of state $(1,6)$ and seven of state $(3,2)$.
Thus each all-red four-set has $w=1$. Impose this condition, then
enumerate the state of the full set $A$ of five reds. Five records remain.

There are seven possible states of a red four-set with $w=1$.
Enumerate state counts for the two four-sets containing one member of
$D$ and for the three containing both. Keep the predecessor residue
required at $A$. The alternating fifth difference of $R$ on $A$ vanishes.
The sums of $R$ at levels zero through three there are $11,30,79,94$.
Consequently the five four-set values of $R$ sum to $R(A)+34$.
Only 138 records meet these tests. The final integer certificates
exclude all 138.

## Reproduction

Run `python -B bicolor.py` in this directory with Python 3.10 or later.
The stage counts following the input checks are

~~~text
red     10838  81
blue    11529  74
join      440  16
split     143  24
over      243  29
env0       27   0
env2       16  10
normal    340   2
red5       42   5
face      138   0
~~~
