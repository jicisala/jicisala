# Triple parity changes with three complementary exponents equal to one

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

Take caps $(5,6)$ on eleven coordinates with five red singletons.
Suppose there are exactly three incorrect pairs, each with complementary
exponent one. Say that a triple changes parity if its first exponent has
parity different from its number of red vertices.

**Necessary conditions.** At most one all-red triple changes parity, and
exactly three or four all-blue triples change parity. The unique triple
in state $(1,6)$ is blue. The number of triples changing parity belongs
to the set

$$
 \{24,26,30,32,36,38,42,48,54\}.
$$

These restrictions do not prove existence for any of the listed counts.

## Triple inventories

By [the three-error reduction](three.md), the incorrect pairs are two red
pairs and one blue pair $E$. The number of odd mixed triples is
$80-7j$ for $0\le j\le4$. It is divisible by three, since the two
mixed color classes separately have that property by
[red and blue pair incidences](parity.md#red-incidences).
Thus $j=2$. The monochromatic inventories in order $(0,5),(1,0),(1,6),(3,2)$
are $17,3,1,9$. The mixed inventories in order $(0,1),(1,4),(2,3)$ are
$25,66,44$. All other states have count zero.

The same [division and population checks](parity.md) apply to these
counts. There are 49 divisions by color composition meeting the
red-incidence sum and the two congruences. Seven integer certificates
leave 29. Mark the two endpoints of $E$ as one block, with the five reds
and the other four blues as two further blocks. Impose the state of
$E$ and the division counts. Three more certificates leave 25.

Let $n$ count all-red triples of state $(0,5)$. Let $W,U$ count triples
with two reds in states $(1,4),(0,1)$ respectively. A red pair has odd
extension count zero modulo three. If it lies in $j$ even all-red triples,
it has $3-j$ odd all-red extensions, so its number of odd mixed extensions
is $j$ modulo three. In our list $n\le 2$, hence $j\le 2$. Summing the
lower bound $j$ yields $W\ge3n$. After this test the remaining rows have
$n\le1$, $W\ge3$, and the triple of state $(1,6)$ is blue.

There are $3+n$ odd all-blue triples since $17-n$ of the 20 are even.
Among the triples with one red there are $66-W$ odd and $9+W$ even.
The total parity changes are therefore

$$
 n+(3+n)+W+(9+W)=12+2(n+W).
$$

## Excluding three odd mixed triples with two reds

Suppose $W=3$. Label the six blues from 0 through 5 so that the
$(1,6)$ triple is $H=\{0,1,2\}$. Enumerate disjoint lists $L,T$
of the remaining blue triples in states $(1,0),(3,2)$, keeping the
specified counts. Let $c_v$ be the number of odd all-blue triples
through blue vertex $v$, and $m_{vu}$ the number through the blue
pair $vu$. Write $[j]$ for the residue in $\{0,1,2\}$ modulo three.

For each blue $v$, define three counts on triples containing $v$.

* $a_v$ counts odd triples with two reds.
* $d_v$ counts even triples with one red.
* $z_v$ counts triples of state $(0,1)$ with two reds.

On pair $vu$ the odd extension count is two modulo three. Thus the
number of its five red extensions that are even is $[m_{vu}]$ modulo
three. It follows that

$$
 d_v\ge d_v^0=\sum_{u\ne v}[m_{vu}],\qquad
 d_v\equiv d_v^0\equiv 2c_v\pmod3.
$$

The five mixed pairs through $v$ each have five odd extensions modulo
three. Their sum gives $2a_v+25-d_v\equiv25\pmod3$, whence
$a_v\equiv c_v\pmod3$.

For each possibility for $E$, let $e_v$ indicate its endpoints. Put
$L_v,T_v$ equal to the numbers of triples through $v$ on the two
respective lists and let $h_v$ indicate membership in $H$.
Use $R=(F+F^c)/3$. The [triple-incidence formula](parity.md#red-incidences)
gives the sum of $R$ through $v$ as $285-45e_v$.
Indeed the pair total is 370, the pair sum through $v$ is $85-9e_v$
and $R(v)=11$. The ten all-blue triples contribute
$110-10L_v-7T_v+11h_v$. Among the 35 mixed triples, a triple of state
$(0,1)$ contributes one, an odd triple six, and the others four.
Consequently the total $b_v$ of mixed triples of state $(0,1)$ through
$v$ satisfies

$$
 3b_v=2a_v+50-2d_v-(35+10L_v+7T_v-11h_v)+45e_v.
$$

Require $0\le z_v\le10-a_v$. Of the even triples with one red through
$v$, exactly $b_v-z_v$ have state $(0,1)$. This count and its remainder
must be nonnegative and bounded by their global totals $25-U$ and
$9+W-(25-U)$ respectively.

The checker accumulates the possible sums of $(a_v,d_v,z_v)$ one
vertex at a time. It never reaches the required $(W,2(9+W),U)$.
Each individual count was allowed to vary independently subject to the
necessary conditions above, so this proves the exclusion.

Run `python -B ranges.py` for the [integer checker](ranges.py) and its
[weights](ranges.json). It calls the previous three-error check first.
Only standard Python libraries are required.
