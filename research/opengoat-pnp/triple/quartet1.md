# Quartet parity when the degree bounds differ modulo three

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note
has not been peer reviewed or verified in Lean.

Let $|X|=5+b$, $b\ge5$. Suppose $0\le h(S)\le |S|$ is integral,
$F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear degrees
at most $5,b$, and $A=\{i:h(\{i\})=1\}$. Its $p$ vertices are
red and the others blue. Put $r=|S\cap A|$, $k=|S|$ and $m=b-5$.

**Theorem.** Suppose $3\nmid m$. If $h(S)\equiv r\pmod2$ on all
four-sets, then $p=5$ and $h(S)=r$ on every input.

## From quartets to the pair graph

By the [Walsh and reflection identities](../general/README.md#1-proof-of-the-reflection-lemma),
$t=(-1)^h$ has Walsh support on level five over $\mathbf F_3$,
and $p=5+3q$ for an integer $q$. As in the
[singleton calculation](colors.md#a-singleton-identity), the generating
polynomial for $t$ on sets containing $v$, counting size outside $v$,
is $(1-z)^4(1+z)^{b-1}((-1)^{[v\in A]}-z)$. The corresponding
polynomial for $\chi_A=(-1)^r$ has the extra factor
$1+qz^3+O(z^6)$ modulo three. Equality at $z^3$ gives $3\mid q$,
so $p=5$ or $p\ge14$.

Use the [level-five replacement](colors.md#a-level-five-replacement-for-the-reference-sign)
$$
 C(S)=\sum_{R\subseteq A,\ |R|=5}\chi_R(S)=\sum_{j=0}^5\binom rj
 \quad\text{in }\mathbf F_3.
$$
Thus $C=\chi_A$ through size five, and $e=t-C$ has pure level five,
vanishing at sizes zero, one and four. Draw an edge on each pair
$P$ with $e(P)\ne0$. Its weight $e(P)$ is one for equal colors and
minus one for different colors. Let $E(S)$ be the sum of the edge
weights in $S$. Comparing the quartet coefficient in the
[generating identity](quintets.md#recovering-lower-ranks) through a
pair $P$ and a triple $T$ respectively gives
$$
 (\tbinom m2-3)e(P)=0,\qquad me(T)=E(T).
$$
For $m\equiv2\pmod3$ this forces ordinary pairs and triples. Apply
the [triple and quartet theorem](lifting.md). In what follows
$m\equiv1\pmod3$ and $e(T)=E(T)$.

At a singleton the neighbor equation for $e$ requires the two
degrees to vertices of its own and the other color to be congruent
modulo three. On a triple, dividing $E(T)$ by $\chi_A(T)$ gives
the sum over its edges of the sign of the omitted vertex. The sum
must be zero or one in the field. The following facts from the
[pair graph argument](quintets.md#graph-of-exceptional-pairs)
will be used.

* The red graph is complete multipartite. Indeed one edge opposite
  a red is impossible, making red nonadjacency transitive.
* If there are no blues, every part has size $2$ modulo three,
  by the degree congruence.
* With $p=5$, a nonempty graph has one of two forms. With two red
  parts, the sizes are $1,4$. Two different blues are each joined
  to one whole part, one blue per part. These blues are adjacent
  to each other. With just one red part, a clique of $c>0$ blues,
  $3\mid c$, is joined to every red. In both descriptions there are
  no further edges.

For clarity, a blue vertex with red neighbors sees a whole part
by the single-edge prohibition, and cannot see two parts because
a triangle with two reds is forbidden. The ends of a blue edge
must together see all reds. Two blues attached to the same part
must be adjacent, since a two-edge path with blue leaves is
forbidden. With at least three red parts, each attachment would
be unique on its part and have no blue neighbors, forcing the part
size divisible by three. Its red vertices would have degrees two
and one modulo three, impossible. With no attachments, at least
three parts would require at least six reds. With two parts the
opposite part sizes must be congruent to the attachment counts,
each at most one. Both must be one modulo three, and the blue
degree condition then forces the edge between the attachments.
With one part the attached clique has size divisible by three.
Any outside blue touching it must see the entire clique by the
path prohibition, and at most one can do so since outside blues
are independent. The clique vertices already have the required
degree modulo three, excluding even one such outside blue.

## Reflection without knowing the sign

Define over $\mathbf F_3$
$$
 H(S)=\sum_{v\in S} t(S\setminus\{v\})-(k-5)t(S)
      =(5-2r)C(S)-[k\equiv1\pmod3]E(S).                    \tag{1}
$$
To prove the second expression, each monomial of degree $j$ in $t$
contributes $5-j$ times its value. For $C$, the result follows from
$r(C(r-1)+C(r))=0$, writing $C$ as a function of the red count.
Indeed the values repeat modulo nine by $(1+z)^9=1+z^9$, with
alternating signs through residue five and zeros at six through
eight. For $e$, the monomial coefficients at sizes two, three and
four are respectively $e(P),0,-E(Q)$ by interpolation. The pair
multiplier is zero and each pair in $S$ lies in $\binom{k-2}2$
quartets, giving (1). Below size two the edge sum vanishes.

Let $d$ count the sign-changing deletions. Then $Ht=5-2d$ in the
field. Write $F^c(S)=F(X\setminus S)$ and switch to $\mathbf F_7$.
By reflection, since $2$ has order three,
$$
 F^c/F=2^{Ht},\qquad P=F^c-F=0\quad\text{whenever }H=0.       \tag{2}
$$
The polynomial $P$ has degree at most five.

## At least fourteen reds

If there is a blue vertex $v$, fix it present and choose seven of
thirteen reds, fixing all other bits absent. Here $C=0$ and $k=8$,
so $P=0$. Sum over these choices. Each monomial in the thirteen
varying bits of size $j\le5$ occurs $\binom{13-j}{7-j}$ times,
one modulo seven for $j=0$ and zero otherwise. This forces
$P(\{v\})=0$, contrary to (2), which gives three.

If all vertices are red and there is only one part, apply the same
argument to seven reds alone, since $E=0$, to contradict
$P(\varnothing)=3$. Otherwise the number of parts is one modulo
three since each size is two modulo three. With at least seven
parts, choose two vertices from each of seven. With four parts,
choose eight from one and two from each other if possible.
Otherwise at least two parts must have size five to reach fourteen,
so take five, five, two and two.

On the chosen fourteen vertices, impose $P=0$ everywhere (1) is
zero, and $P(\varnothing)=3$. Across distinct parts every pair has
$h=1$, $H=1$ and $t=-1$, giving $P=6$. For seven parts of size
two, a within-part pair has $P=F\in\{1,4\}$. Order the parts with
the $a$ values one first. For $a=5$ use one more test. The four
triples inside the last two parts each have $E=2$, $t=1$, $H=1$,
so $P=F\in\{1,4\}$. Their sum must be $4+3j$ for $0\le j\le4$.

These degree-five conditions are inconsistent by elementary
elimination modulo seven in the [checker](quartet1.py). Here are
the matrix details. For block sizes $N$ group inputs by the vector
$s$ of their block counts. With seven equal parts additionally
identify vectors under permutations within the first $a$ and
last $7-a$ blocks. For $a=0,7$ keep the first block separate and
permute the remaining six. Use the same classes for monomials
of size at most five, taking one unknown for the sum of their
coefficients in each class. If $u$ represents a monomial class,
its entry in the equation summing $P$ over input class $L$ is
$$
 \sum_{s\in L}\prod_i \binom{N_i-u_i}{s_i-u_i},
$$
with impossible choices giving zero. This counts supersets of
any fixed monomial in that class. It requires no symmetry assumption
on $P$. The two four-part systems have 81 and 96 unknowns.
The twelve seven-part systems have at most 45 unknowns each.
All give an inconsistent row.

## Five reds

Fix one red and vary the blue set $Y$ of size $s$. By (1) and (2),
$P$ vanishes unless $3\mid s$, and also at $s=0$. On a blue triple,
in the clique case $H=u-\binom u2$ where $u$ counts selected clique
vertices. It is one for $u=1,2$ and zero otherwise. In the two-part
case, $H$ is one precisely when the blue attached to the fixed red
is present and the other attached blue is absent. Otherwise it is
zero. At $H=1$ the quartet sign is negative, so $P=3F\in\{3,6\}$.

Suppose $b\ge9$. Fix any nine blues. On their seven-sets the
degree-five interpolation of $P$ from sizes through five gives
$$
 0=P(Y)=3\sum_{T\subseteq Y,\ |T|=3} P(T),
$$
where the fixed red is implicit. The multiplier is $1-4+6$.
Let $W$ be the sum of the triple values on these nine blues, and
$W_i,W_{ij}$ the incident sums. Thus $W-W_i-W_j+W_{ij}=0$.
Summing over $j\ne i$ gives $5(W-W_i)=0$. Now $9W=3W$ by summing
over $i$, forcing all three kinds of sums to vanish.

For two red parts, include both attachments among the nine and
take a pair avoiding them. Exactly one triple through it contributes,
impossible. For a proper nonempty clique choose six from the larger
blue class and three from the other, possible since both sizes are
positive multiples of three. A pair from the six has three nonzero
contributions. Three values in $\{3,6\}$ cannot sum to zero modulo
seven.

The case $c=b$ is impossible even for $b=6$. With one red fixed,
$H=0$ identically since $s-\binom s2=0$ modulo three when $3\mid s$.
Hence $P=0$ on this face. A degree-five blue monomial in $F$ has
constant coefficient $u$ in the red bits, and coefficient $-u$ in
$F^c$. Therefore $-2u=0$ modulo seven and the blue degree drops to
four. With no reds, $H=5$ everywhere because $\binom s2=0$ modulo
three when $s\equiv1$. Thus $D=F^c-4F$ equals zero or $-2F$,
so takes values only in $\{0,3,5,6\}$. Through size four only
blue pairs have nonzero $D$, with value $-2\cdot2=3$ because all
pairs are edges and all triples have weight sum three. Interpolation
on any five blues gives $D=3\binom52(1-3+3)=2$ in the field, a
contradiction.

## The last two cases with six blues

Use block sizes $(5,3,3)$ for reds, the clique and the remaining
blues, or $(1,4,1,1,4)$ for the two red parts, their respective
attachments and the remaining blues.

In the two-part case, on fixing any red as above, $H=0$ at the
full blue set. Degree-five interpolation gives zero sum modulo
seven on the blue triples since $1-3+3=1$. Exactly six contribute,
those using that red's attachment and two of the four unattached
blues. Their $P$ values lie in $\{3,6\}$, so exactly one equals
six. This value means $h=1$ on the quartet, while three means
$h=3$. Thus on the two respective block compositions
$(1,0,1,0,2)$ and $(0,1,0,1,2)$ the numbers with $h=1$ are one
and four.

Use ordinary integer arithmetic. For each composition $s$ with
$k\le5$ count the states $x=h(S),y=h(S^c)$, where
$0\le x\le k$, $0\le y\le11-k$. Require the known sign on sizes
through four. The signs at all immediate predecessors are then
known even for $k=5$, so reflection gives
$y\equiv x+5-2d\pmod6$. Impose the population $\prod_i\binom{N_i}{s_i}$
at each composition and the two extra counts just derived when
there are two red parts.

For $V=F,G$ of degree bounded by $d_V=5,6$ impose
$$
 \sum_{S\subseteq X}(-1)^{|S|}V(S)\prod_i\binom{s_i}{j_i}=0
 \qquad (|j|+d_V<11),
$$
counting both members of each complementary pair. The multiplier
has degree at most $|j|$, proving the identity. In the two-part
case let $R=(F+F^c)/3$, $T=(G-G^c)/3$. These are integral by
complement parity and have degrees at most four and five by
top-degree cancellation. Add the same equations for $RT,RF$ with
$j=0$ and for $R^2$ with $|j|=1$.

The resulting system $Mz=v$ would have nonnegative populations.
The [two integer vectors](quartet1.json) certify the contrary.

| Red parts | Rows | Columns | $\min(wM)$ | $wv$ |
|---:|---:|---:|---:|---:|
| 1 | 129 | 203 | 0 | −2,883,222 |
| 2 | 275 | 432 | 0 | −235,664 |

This exhausts the nonempty graphs. The empty graph gives correct
triple parities, so the [triple and quartet theorem](lifting.md)
finishes the proof. To verify the calculations in this note, run
the [checker](quartet1.py) with standard Python 3.10 or later.

~~~sh
python -B quartet1.py
~~~
