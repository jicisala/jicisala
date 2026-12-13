# Cubic rigidity modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

**Theorem.** Let $|X|=3+b$ with $b\ge0$. For every $S\subseteq X$
let $h(S)$ be an integer with $0\le h(S)\le |S|$, and set

$$
F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)}.
$$

Suppose that over $\mathbb Z/63\mathbb Z$ the multilinear degrees of
$F$ and $G$ in the membership indicators $x_i$ are at most $3$ and $b$,
respectively. Then there is a three-element set $A\subseteq X$ such that

$$
F(S)\equiv 2^{|S\cap A|},\qquad G(S)\equiv 2^{|S\setminus A|}
\pmod{63}
$$

for every $S$. Equivalently $h(S)\equiv |S\cap A|\pmod6$.

The degree conditions mean that all coefficients above the indicated
degrees vanish modulo $63$. Coefficients are uniquely determined over
this ring by inclusion–exclusion. The powers of two modulo $63$ repeat
with exact period six, in the order $1,2,4,8,16,32$.

## 1. Reflection from the degree caps modulo nine

Write $n=|X|$, $\bar S=X\setminus S$, $k(S)=|S|$ and $t(S)=(-1)^{h(S)}$.
Let $d(S)$ count the coordinates whose flip changes $t(S)$ and $r(S)$
count those among the coordinates of $S$. We claim that

$$
d(S)\equiv0\pmod3,\qquad
h(\bar S)\equiv h(S)+3-2r(S)\pmod6.                         \tag{1}
$$

Use the characters $\chi_I(S)=(-1)^{|I\cap S|}$ and abbreviate
$\chi_{\{i\}}$ to $\chi_i$. These form an orthogonal basis modulo
nine and modulo three, since each squared norm is $2^n$, a unit.
The level of $\chi_I$ is $|I|$. By $x_i=(1-\chi_i)/2$ and
$\chi_i=1-2x_i$, the span of levels at most $j$ is the space of
functions of degree at most $j$.

Modulo nine, $F=t(-2)^h$ has levels at most three, while
$H=\chi_XG=t(-2)^{k-h}$ has levels at least three because
multiplication by $\chi_X$ complements the index. Both reduce to $t$
modulo three. Thus $t$ modulo three has only level three.
Complementation acts there by $-1$, so $t(\bar S)=-t(S)$ even as
integer signs. The sum over all neighbors multiplies each level-three
character by $n-6$. Consequently
$(n-2d(S))t(S)\equiv(n-6)t(S)\pmod3$, proving the first congruence.

Let $P$ project onto levels zero and two. We have $Pt=0$ from the
exact complement relation. Modulo nine,

$$
 F(S)+F(\bar S)\equiv 2P(F+H)(S).
$$

Using $(-2)^j=(1-3)^j\equiv1-3j\pmod9$ on both sides and dividing
the resulting congruence by $-3$ gives

$$
t(S)(h(S)-h(\bar S))\equiv2P(kt)(S)\pmod3.
$$

Since $2k=n-\sum_i\chi_i$, only the steps from level three down to
level two contribute modulo three. Multiplication by $\chi_i$ lowers
the level exactly on characters whose index contains $i$, and these
are selected by the half-difference with the flip at $i$. Thus

$$
2P(kt)(S)\equiv
-\sum_i\chi_i(S)\frac{t(S)-t(S\triangle\{i\})}{2}
= t(S)(2r(S)-d(S))\pmod3.
$$

This gives the second congruence of (1) modulo three. Its parity
follows from the exact complement relation, proving (1).

## 2. A quadratic function modulo 21

Set $A=\{i:h(\{i\})=1\}$, $B=X\setminus A$ and $p=|A|$.
Then $p=d(\varnothing)\equiv0\pmod3$. Equation (1) gives

$$
h(X)\equiv3,\qquad h(X\setminus\{i\})\equiv3-h(\{i\})\pmod6.
$$

The integer $R(S)=F(S)+F(\bar S)$ is divisible by three because
the two exponents have opposite parity. Its cubic terms cancel under
complementation modulo $63$. Since every coefficient of $R$ is a
multiple of three, the integer function $W=R/3$ has degree at most two
modulo $21$. Reduction of the empty and singleton values gives

$$
 W(S)\equiv3-|S\cap A|+\sum_{\{i,j\}\subseteq S}w_{ij}\pmod{21}.
                                                               \tag{2}
$$

Comparing linear coefficients in $W(S)=W(\bar S)$ yields

$$
\sum_{j\ne i}w_{ij}\equiv2\,\mathbf1_{i\in A}\pmod{21}.           \tag{3}
$$

For a pair $\{i,j\}$ write $s=|\{i,j\}\cap A|$ and $u=h(\{i,j\})$.
The number $r$ in (1) equals $s$ when $u$ is even and $2-s$ when
$u$ is odd. Taking $v$ to be the residue of $h(X\setminus\{i,j\})$
in $\{0,\ldots,5\}$, we obtain
$w_{ij}\equiv(2^u+2^v)/3-3+s\pmod{21}$. The table lists the chosen
integer representatives in the order $u=0,1,2$.

| Pair type | $v$ | $w_{ij}$ |
|---|---|---|
| $AA$ | $5,4,1$ | $10,5,1$ |
| $AB$ | $1,2,3$ | $-1,0,2$ |
| $BB$ | $3,0,5$ | $0,-2,9$ |

The even exponent in $R$ contributes one of $1,4,16$ modulo $63$,
and the odd exponent one of $2,8,32$. Dividing the nine possible
sums by three shows that

$$
 W(S)\bmod21\in\{1,2,3,4,6,8,11,12,16\}.                    \tag{4}
$$

For $|S|\le3$ the last residue is impossible. It would require
$16+32$ modulo $63$, while $F(S)$ is one of $1,2,4,8$.

## 3. Restricting the number of doubled singletons

Substitution in (2) and (4), with residue $16$ excluded on triples,
gives the following unordered triangle weights.

| Vertices | Possible triples of weights |
|---|---|
| $AAA$ | $(1,1,1), (1,1,10), (1,5,5), (5,10,10)$ |
| $BBB$ | $(0,0,0), (0,0,9), (-2,0,0), (-2,-2,9)$ |

For instance the ten possible sums of three $AA$ weights with
repetition are $3,7,12,11,16,21,15,20,25,30$. Their residues must
satisfy (4) without $16$. For $BBB$ the sums before adding the
constant three are $-6,-4,5,-2,7,16,0,9,18,27$.

Consider four vertices in $A$. If some edge has weight five, each
remaining vertex sees its two endpoints in one of the patterns
$(1,5),(5,1),(10,10)$ by the triangle list. A pattern $(10,10)$
cannot occur with either of the first two, since the edge between
the remaining vertices would be forced to have both weights one
and ten. The other cases give the following possibilities.

| Two patterns | Weight between remaining vertices | $W$ on all four modulo 21 |
|---|---:|---:|
| Both $(10,10)$ | 5 | 7 |
| Identical among $(1,5),(5,1)$ | 1 | 17 |
| Opposite among $(1,5),(5,1)$ | 5 | 0 |

None satisfies (4). Hence all edges of a four-set in $A$ have
weight one or ten. The edges of weight ten form a matching by the
triangle list. If there are $m$ of them, then $W\equiv5+9m$ on the
four-set. Of $m=0,1,2$ only $m=2$ satisfies (4). Consequently every
four-set in $A$ must have a perfect matching of tens.

This is impossible on five vertices. The edges of weight ten are
still a matching, so some vertex on the five is uncovered. Any
four-set containing that vertex fails the requirement. Thus $p\le4$
and $p\equiv0\pmod3$ leave only $p=0$ and $p=3$.

## 4. Determining all pair weights

In $B$ the edges of weight nine form a matching. Also each vertex has
at most two neighbors of weight $-2$, since every two such neighbors
must be joined by a nine. Hence the integer row sum at a vertex of
$B$ lies between $-4-3=-7$ and $9+6=15$, including the at most three
entries toward $A$. Equation (3) makes this sum exactly zero. A nine
in the row would force a sum at least $9-4-3>0$, so there are no nines.
The edges of weight $-2$ now form a matching.

At an endpoint of such an edge the entries toward $A$ must sum to two.
This requires $p=3$ and the three entries must be $0,0,2$ in some
order. The two endpoints have a common zero neighbor in $A$. Their
triple with that neighbor has $W\equiv2-2=0$, contradicting (4).
All $BB$ entries are therefore zero.

If $p=3$, the entries from each vertex of $B$ toward $A$ are now
$0,0,0$ or $-1,-1,2$ by the zero row sum. Each vertex of $A$ has at
most one incident $-1$, since two would give $W\equiv2-1-1=0$ on
an $ABB$ triple. As any two pairs of a three-set intersect, at most
one vertex of $B$ can have a nonzero entry toward $A$.

The row sums at vertices of $A$ therefore lie between $1+1-1=1$
and $10+10+2=22$. By (3) each is exactly two. A weight five or ten
would already give at least $5+1-1>2$. Thus all $AA$ weights are
one and all $AB$ weights zero. These statements are vacuous for
$p=0$.

## 5. Eliminating the cubic terms

Write $s=|S\cap A|$ and put $F_0(S)=2^s$. Equation (2) gives

$$
 R(S)\equiv9-3s+3\binom s2=2^s+2^{3-s}\pmod{63},
 \qquad 0\le s\le3 .
$$

The nine sums used in (4) are distinct modulo $63$. Hence
$F(S)$ is congruent to either $2^s$ or $2^{3-s}$.
The pair table shows that $F$ agrees with $F_0$ through size two.
Since $p\le3$, the difference $D=F-F_0$ modulo $63$ consists only
of cubic monomials, with coefficients $d_T=D(T)$ for triples $T$.
Choose representatives according to the two possible values of $F$.

| Type of $T$ | $BBB$ | $ABB$ | $AAB$ | $AAA$ |
|---|---|---|---|---|
| $d_T$ | $0,7$ | $0,2$ | $0,-2$ | $0,-7$ |

The sum $D(S)+D(\bar S)$ is constant modulo $63$, equal to zero
for $p=3$ and seven for $p=0$. Comparing quadratic coefficients gives

$$
 \sum_{\substack{|T|=3\\ T\supseteq\{i,j\}}}d_T\equiv0\pmod{63}
 \qquad(i\ne j).                                               \tag{5}
$$

On four vertices of $B$, the sum of the four cubic coefficients
must be congruent to zero or seven. Each coefficient is zero or
seven, so at most one is nonzero. In particular any fixed $BB$ pair
belongs to at most one nonzero $BBB$ triple. At most three $ABB$
triples contain this pair. Its sum in (5) is therefore between zero
and $7+3\cdot2=13$. It must be zero, which eliminates all $BBB$ and
$ABB$ coefficients.

On two vertices of $A$ and two of $B$ only two $AAB$ coefficients
can remain. Their sum must be zero or $-2$ modulo $63$, so they cannot
both be $-2$. Thus each $AA$ pair lies in at most one nonzero $AAB$
triple and at most one $AAA$ triple. Its sum in (5) is between $-9$
and zero and must vanish. This eliminates every remaining coefficient.

We have $F\equiv F_0$ everywhere. Since $F(X)\equiv8$ by (1),
$p=3$ follows. The product identity determines $G$ modulo $63$
because powers of two are units. This proves the theorem.
