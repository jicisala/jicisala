# Excluding the blue triangle for eight red singletons

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $|X|=11$ and $F(S)=2^{h(S)}$, $G(S)=2^{|S|-h(S)}$ with
integers $0\le h(S)\le |S|$. Suppose the degree caps are five and
six respectively, $h(X)=5$, and eight singleton exponents are one.

**Theorem.** Every exponent of $F$ is at most eight.

By [the height reduction](../higher/flowproof.md) it suffices to exclude
one red singleton $c$ whose complement has exponent ten.
All pairs touching $c$ have complementary exponent nine.
Their first exponents are two with a red partner, zero with a blue one.
By [the preceding argument](hot8.md), on $Y=X\setminus\{c\}$ the
graph $Q$ joining pairs that extend with $c$ to an even triple must
be the triangle on the three blue vertices. There are seven red
vertices in $Y$.

## Equations and the three types of pairs

Use the block populations and inequalities of the preceding argument.
Separate $c$ and group the rest by color. When marking a pair in $Y$,
put its endpoints in separate blocks from the other vertices of their
colors, together in one block if of the same color. For any $T\subset Y$
of size two or three with $b$ blue vertices, its number of $Q$ edges
is $\binom b2$. In particular the odd-predecessor residue on
$T\cup\{c\}$ for $|T|=3$ is $(h(T)\bmod 2)-\binom b2$ modulo three.

Write the state of a set as its exponent and the exponent on its
complement, in that order. For a marked red-red, red-blue or blue-blue
pair the first three certificates give upper bounds below $0.646$,
$0.663$ and $0.770$ respectively on the indicator of a complementary
exponent of at least eight. Thus for every pair in $Y$ it is at most
seven. Use this as an equality setting the number of exceptions to zero.

For each pair count the state of the pair itself and also that of
its extension by $c$. In the table, $t$ counts blue ends. Concatenate
the six count vectors from top to bottom to obtain a profile of length
31. The entries in each row total 21 for $t=0,1$ and three for $t=2$.

| $t$ | Set | States in order | Upper bounds in order |
|---:|---|---|---|
| 0 | pair | $(0,1),(0,7),(1,0),(1,6),(2,3)$ | $5,7,2,19,13$ |
| 0 | extension | $(1,0),(1,2),(1,6),(1,8),(3,2),(3,4),(3,8)$ | $3,3,*,*,3,3,16$ |
| 1 | pair | $(0,3),(1,4),(2,5)$ | $8,*,16$ |
| 1 | extension | same list as for $t=0$ | $*,*,*,*,*,*,15$ |
| 2 | pair | $(0,5),(1,2),(2,1),(2,7)$ | $*,1,2,*$ |
| 2 | extension | $(0,3),(0,5),(2,1),(2,5),(2,7)$ | $*,*,*,*,*$ |

The lists follow by reflection. Both pairs with $c$ in any extension
are even. Thus the predecessor residue of the extension detects
precisely whether the underlying pair is odd. Let $h_t$ count odd
pairs of type $t$. Among extensions for $t=0,1$, exactly $h_t$ have
states $(1,2),(1,8),(3,4)$ combined. For $t=2$ the corresponding
states are $(0,3),(2,5)$. This explains the equalities between
counts in the two rows of each type.

For $t=0,1$ let $j_t$ count extensions whose complementary exponent
is below eight. In addition to the numerical upper bounds in the
table, the unmarked inequalities give
$$
 2\le h_0\le20,\qquad 18\le h_0+h_1+h_2\le41,\qquad
 1\le j_0\le4,\quad 0\le j_1\le2,\quad 3\le j_0+j_1\le4.
$$
Two or three extensions for $t=2$ have state $(2,7)$.
Stars in the table indicate positions without a separate upper bound.

On $Y$ use the graph joining odd pairs. Each red degree is divisible
by three and each blue degree is two modulo three. Summing by color
gives $2h_0+h_1\equiv h_1+2h_2\equiv0\pmod3$. Thus all three
$h_t$ have the same residue. If $h_2=0$, each blue degree is two
or five since it is at most seven, so $6\le h_1\le15$.
If $h_2=1$, each endpoint has degree between two and eight and the
third blue vertex has degree two or five. Subtracting the two
incidences of the blue edge gives $4\le h_1\le19$.

## A cubic sum

Define
$$
 R(S)=(F(S)+F(X\setminus S))/3,\qquad
 D(T)=R(T\cup\{c\})-R(T)\quad(T\subseteq Y).
$$
Complementation cancels the top odd degree of $F$, so $R$ has
degree at most four. Then $D$ has degree at most three and changes sign
on complementing in $Y$. We have $D(\varnothing)=331$ and
singleton values 166 at red and 160 at blue vertices. The means at
ranks $0,1,9,10$ on $Y$ are therefore $331,1642/10,-1642/10,-331$.
A monomial of size $s$ has mean $\binom{k}{s}/\binom{10}{s}$ on
rank $k$. Cubic interpolation at rank two now gives
$$
 \sum_{T\subset Y,\ |T|=2} D(T)=2901.
$$
Each type contributes the sum of $(2^x+2^y)/3$ over its extension
states minus the analogous sum over its pair states.

The checker enumerates the allowed $h_t,j_t$. For each type it
generates the two count vectors with the indicated totals, shared
odd-pair count and bounds. In the extension rows for types zero
and one there are five entries counted by $j_t$. Choose four
freely from zero through $j_t$ and compute the fifth by subtraction.
The odd-pair count and total determine the two entries remaining.
For type two the two or three occurrences of $(2,7)$ and the value
of $h_2$ leave at most three possible extension rows.

## Integer verification

There are 3,824,292 profiles meeting all these restrictions, including
the cubic sum. Append the 31 counts as right sides of new equality rows.
The [integer certificate file](triangle8.json) uses the same bound as
before. For population vector $z$ of total mass 1024, equality rows
and upper inequalities $Mz\le b$, and weights $w$ nonnegative on
upper inequalities, the objective $g$ satisfies
$$
 10^{15}gz\le wb-1024\min_i\big((wM)_i-10^{15}g_i\big).
$$
All checks use integers. The weights were found by numerical linear
programming.

* With $g=0$, 136 unmarked weight vectors exclude all but 43 profiles.
  The profile changes only the right side, so one vector can exclude
  many profiles. The checker groups the red-red rows by cubic sum,
  selects the group required by the other two types, and uses a
  binary search in that group for the first inequality.
* For a positive count one can mark a pair realizing that state of
  the pair or its extension. Its marked indicator must be one.
  Eleven more vectors, marking either a red-red or a red-blue pair,
  give strict bounds below one that together exclude all 43 profiles.

This rules out the triangle and completes the proof.
Run `python -B triangle8.py` in this directory, keeping [hot8.py](hot8.py), the data and the shared [flowproof.py](../higher/flowproof.py) in their repository locations.

~~~text
candidate profiles 3824292 unmarked survivors 43
marked survivors 0
~~~
