# A parity pattern on the fifth layer and its obstruction modulo seven

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

Let $X=A\sqcup B$, $|A|=5$, $|B|=b\ge8$, $b\equiv2\pmod3$.
For a set $S$ write $r=|S\cap A|$, $s=|S\cap B|$ and $k=r+s$.
Use $\chi_I(S)=(-1)^{|S\cap I|}$. A sign function $t$ has error
$e=t-\chi_A$ over $\mathbf F_3$. At an input where the sign changes,
$e=\chi_A$, since $-2=1$ in this field. Otherwise $e=0$.
Call an input active when its sign changes.

We consider the following two conditions over $\mathbf F_3$.

$$
 e(S)=(5-k)\sum_{Q\subseteq S,\ |Q|=4}e(Q),\qquad
 \sum_{Q\supseteq T,\ |Q|=4}e(Q)=0\quad (|T|=3).
 \tag{1}
$$

The first implies agreement on all sets of size five and all sets
of size at most three. The two conditions permit nonzero errors even
when $t$ has Walsh support only at level five modulo three.
We give an example, then show that the integer problem excludes
every nonzero error satisfying (1) when $b\ge26$. The argument
also covers smaller $b$ if each active four-set has at least two reds.

## A nonzero sign example

Distinguish one red and one blue, with membership bits $u,v$.
Let $i=r-u$ and $j=s-v$. Define

$$
 e(S)=(1-u-v)\binom i2\binom j2\quad\text{in }\mathbf F_3.
$$

The factors $\binom m2$ are one when $m\equiv2\pmod3$ and zero
otherwise. Thus $e$ is nonzero exactly for $i=2$, $j\equiv2\pmod3$
and $u=v$. There it equals $(-1)^u=\chi_A(S)$. This defines a genuine
sign function $t$.

The active four-sets consist of two other reds and two
other blues. Their errors are all one. Their count inside
$S$ is $\binom i2\binom j2$. Whenever this count is nonzero modulo
three we have $5-k\equiv1-u-v$, proving the first identity of (1).
Every triple lies in zero, three, or $b-2$ such four-sets, proving
the second identity.

For a block of $m\equiv1\pmod3$ coordinates, the binomial coefficient
of its number of selected members is a sum of pair products of bits.
Substituting each bit as $(1-\chi_{\{a\}})/2$ gives a constant term
$\binom m2/4$ and singleton coefficients $-(m-1)/4$. They vanish
modulo three, leaving only level two. Our blocks have sizes $4,b-1$.
The factor $1-u-v$ is half the sum of the two distinguished singleton
characters. The three factors depend on disjoint blocks, so $e$ and
$t=\chi_A+e$ are supported on Walsh level five.

## Obstruction to lifting

**Proposition.** Suppose (1) holds and $t(S)=(-1)^{h(S)}$ for an integer table
$F(S)=2^{h(S)}$, $G(S)=2^{k-h(S)}$ of multilinear degrees at most
$5,b$, respectively. Then $e=0$ in either of the following cases.

* $b\ge26$.
* Every active four-set contains at least two reds.

In particular the nonzero example above cannot arise this way.

Let $d(S)$ count the deletions from $S$ that change $t$. By
[reflection](../general/README.md#1-proof-of-the-reflection-lemma),
$h(S^c)\equiv h(S)+5-2d(S)\pmod6$. Since 2 has order three
modulo seven, work now over $\mathbf F_7$ and put

$$
 F^c(S)=F(S^c),\qquad D(S)=F^c(S)-2^{5-2r}F(S)
     =\big(2^{5-2d(S)}-2^{5-2r}\big)F(S).
$$

Here $F(S)$ is nonzero, so $D(S)=0$ exactly when
$d(S)\equiv r\pmod3$.

### Vanishing on a residue class of layers

Let $P$ be a multilinear polynomial of degree at most $m$ on $b$
bits over $\mathbf F_7$. If $b\ge3m+2$ and $P$ vanishes whenever
the number of selected bits is $c$ modulo three, then $P=0$.

Indeed, take $0\le c\le2$ and induct on $m$. The constant case
is immediate. For two distinct bits $i,j$, the difference
$P(Y\cup\{i\})-P(Y\cup\{j\})$ on the other $b-2$ bits has degree
at most $m-1$ and vanishes when $|Y|\equiv c-1\pmod3$.
Since $b-2\ge3(m-1)+2$, induction gives zero. This proves symmetry.
By uniqueness of the multilinear expansion, $P$ is a linear
combination of $\binom{s}{a}$ for $0\le a\le m$ on inputs of
size $s$. The evaluation matrix at $s=c+3j$, $0\le j\le m$,
has integer determinant $3^{m(m+1)/2}$. To see this, compute
over the rationals using the Vandermonde determinant and the
leading coefficients $1/a!$ of the binomial polynomials. Reducing
the integer matrix modulo seven gives an invertible matrix, as
required.

### Zero reds

For $b\ge17$ there are no active all-blue four-sets.
To see this, write $Y\subseteq B$, $s=|Y|$, and consider
$s\equiv0\pmod3$. Every blue deletion leaves a set of size
$s-1\equiv 5\pmod3$, hence an ordinary input by (1). Thus
$d=0$ or $s$, and $D(Y)=0$. On this face $D$ has degree at most
five. The vanishing lemma gives $D(Y)=0$ everywhere.
At an active all-blue four-set every deletion changes sign,
giving $d=4$ and a contradiction.

In either case of the proposition there are now no active all-blue
four-sets. By (1), all inputs and predecessors on this face agree
with the reference sign, so $D=0$ there.

Expand $F$ in the blue bits, with coefficients that are polynomials
in the five red bits. The coefficient of a blue monomial of size five
is a constant $c$, and its coefficient in $F(S^c)$ is $-c$.
At zero reds the corresponding coefficient of $D$ is
$-(1+2^5)c$. This forces $c=0$ modulo seven. Thus $F$ has blue
degree at most four.

### One red

For $b\ge26$ fix one red $i$ and consider $S=\{i\}\cup Y$ with
$s=|Y|\equiv2\pmod3$. Deleting any blue gives size $s\equiv5$
modulo three and thus the ordinary negative sign. Deleting the red
gives the ordinary positive sign. Consequently $d=1$ or $s$, and
$F^c/F=2^{5-2d}$ equals $1$ or $2$ modulo seven. Hence

$$
 P(Y)=(F^c(S)-F(S))(F^c(S)-2F(S))
$$

vanishes on these layers. Its degree in the blue bits is at most
eight after multilinearization. The vanishing lemma forces $P=0$.
At an active four-set with this single red, exactly its three blue
deletions change sign. This gives $d=3$ and $F^c/F=4$, impossible.

In both cases of the proposition, all inputs with at most one red
now have the ordinary sign by (1), and $D$ vanishes there.

### The blue degree drops to three

For any blue monomial of size four the coefficient in $F$ has form
$L(x)=a+\sum_{i=1}^5 b_i x_i$ in the red bits. There are no higher
blue terms, so its coefficient in $F(S^c)$ is $L(1-x)$.
Writing $B_0=\sum_i b_i$, the vanishing of $D$ at zero reds gives
$a+B_0=2^5a=4a$. At each red singleton it gives
$a+B_0-b_i=2^3(a+b_i)=a+b_i$. Therefore
$B_0=3a$ and $2b_i=B_0$ for every $i$.
Summing yields $2B_0=5B_0$, so $B_0=a=b_i=0$ in $\mathbf F_7$.
For every fixed red subset, $D$ now has blue degree at most three.

### Two reds

Fix a pair of reds. For a pair $ij$ of blues let $a_{ij}$ be the
indicator that adjoining it makes an active four-set. With these
two reds fixed, write $Y$ for the selected blues. The sign-change
indicator on this input is congruent modulo three to

$$
 (3-|Y|)\sum_{ij\subseteq Y}a_{ij}.
$$

Indeed, only the two-red four-sets contribute to (1), and their
reference signs are positive. At $|Y|=0,1$ the input is ordinary
and $D=0$. At $|Y|=2$, all predecessors are ordinary, with two
positive signs and two negative signs. Hence $d=2$ regardless of
the sign at the input, and $D=0$.

At $|Y|=5$ both deletions of a red give a negative sign. Among
the five blue deletions, let $m$ be the number giving a negative
sign. Applying the preceding indicator formula to their four
remaining blues gives
$m\equiv -3\sum_{ij\subseteq Y}a_{ij}=0\pmod3$, since each blue
pair survives three deletions. Thus $d$ is either $2+m$ or $5-m$,
both congruent to two. Again $D=0$.

For this fixed red pair, $D$ is a homogeneous cubic in the blue bits
because it has degree at most three and vanishes through size two.
All its five-set values vanish. This implies $D=0$ by the following
elementary inclusion argument over $\mathbf F_7$.

Suppose the coefficients on $j$-sets sum to zero inside every
$(j+2)$-set, with $0\le j\le3$ and at least $2j+2$ coordinates.
For $j=0$ the claim is immediate. For $j>0$ compare sets obtained
by adding either of two distinct coordinates to a common
$(j+1)$-set avoiding them. The differences of the coefficients
obtained by adjoining either coordinate to a $(j-1)$-set have
zero sum on every such $(j+1)$-set. Induction applies on the
remaining coordinates. Hence coefficients are unchanged by replacing
one member, so all are equal. Since $\binom{j+2}{j}$ is one of
$1,3,6,10$, it is invertible modulo seven, forcing them all to vanish.

At $|Y|=3$ the sign at the input is positive by (1). The two red
deletions have negative sign. Therefore $d=2+\sum_{ij\subseteq Y}a_{ij}$.
Since $D=0$, every triangle contains either zero or three active
blue pairs. Thus all $a_{ij}$ agree for each fixed red pair.

### The remaining four-set patterns

Draw a graph on the five reds, joining a pair if its $a_{ij}$ are
all one. At a triple with one red and two blues, (1) says that
the degree of that red vertex is a multiple of three. Hence all
degrees are zero or three. If the graph is nonempty, the number
of degree-three vertices is at least four and even. The graph
must be a complete graph on four vertices with an isolated vertex $z$.

Suppose this happens. For a fixed blue $v$, collect the red triples
whose union with $v$ is active. For any red pair, apply (1) to the
pair and $v$. An edge has $b-1$ active extensions by another blue,
all with positive sign. For a nonedge this number is zero. Extensions
by a red have negative sign. As $b-1\equiv1\pmod3$, every edge is
in exactly one of the collected triples and every nonedge in zero
or three. Some collected triple must contain $z$, since two triangles
cannot partition the edges of a complete graph on four vertices.
If $z,i,j$ is collected, the nonedge $zi$ must occur three times.
This makes every pair $zk$ occur at least once and hence three times.
Thus all six triples containing $z$ are collected, covering all
edges exactly once. No other red triple is collected.

This holds for each blue $v$. A red triple containing $z$ has $b$
active blue extensions of negative sign, so (1) requires both of
its red extensions to be active since $b\equiv2\pmod3$.
Every all-red four-set containing $z$ is therefore active. Yet
a triple of the other four reds has no active blue extension,
so neither of its two red extensions may be active. This is a
contradiction. The graph is empty.

It follows from (1) that every input with at most two reds agrees
with the reference sign. Reflection gives $t(S^c)=-t(S)$, and
$\chi_A$ obeys the same relation. Complementing all inputs with
at least three reds now proves $e=0$.
