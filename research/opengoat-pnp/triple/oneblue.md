# A single red and eleven blues

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked this argument. It has not been peer reviewed or verified in Lean.

Use the hypotheses and notation of [the sign note](sign.md), including
both identities (1) and the existence of the integer tables $F,G$.

**Claim.** If $b\ge11$ and there are no active all-blue four-sets,
then $e=0$.

We exclude active four-sets with just one red. The proposition in
the sign note then applies. The proof uses a small finite check
[oneblue.py](oneblue.py). Run it with Python 3.10 or later and
NumPy 2 or later.

~~~sh
python oneblue.py
~~~

## Local constraints

Suppose a four-set consisting of a single red $i$ and three blues
is active. Choose eleven blues containing these three. Keep $i$
present and all other coordinates outside the eleven absent.
Write $Y$ for the selected blues, $s=|Y|$, $S=\{i\}\cup Y$.

Let $H$ consist of those triples of the eleven which form an active
four-set with $i$. Put $p(Y)=|\{T\in H:T\subseteq Y\}|\bmod 3$.
The indicator of activity of $S$ equals $(4-s)p(Y)$ modulo three
by (1), since all contributing four-sets have reference sign $-1$.
Consequently

$$
 (4-s)p(Y)\ne 2\pmod3.
 \tag{2}
$$

Let $m$ count the blue deletions producing active inputs. Each
triple survives $s-3$ such deletions before testing activity, so
$m\equiv (5-s)(s-3)p(Y)$ modulo three. The red deletion always
gives a positive sign. If $S$ is ordinary, $d(S)=1+m$. If it is
active, $d(S)=s-m$. Substitution gives

$$
 \delta(Y)=d(S)-1\equiv
 \begin{cases}
 p(Y)&s\equiv1\pmod3,\\
 -p(Y)&s\equiv0,2\pmod3.
 \end{cases}
$$

The zero-red argument of the sign note gives blue degree at most
four for $F$ modulo seven. It uses only the absence of active
all-blue four-sets. Thus $D(Y)=F(S^c)-F(S)$ also has degree at most
four. The complement here is taken in the original ground set,
so any extra blues are fixed to one in the first term.
Reflection yields $D(Y)=(2^{\delta(Y)}-1)F(S)$ modulo seven.
With $U=\{1,2,4\}$ we have

$$
 D(Y)\in
 \begin{cases}
 \{0\}&\delta=0,\\
 U&\delta=1,\\
 -U&\delta=2.
 \end{cases}
 \tag{3}
$$

All these conditions persist upon restricting to fewer than eleven
blues by setting the other bits to zero.

## Enumeration and linear tests

The checker starts with a triple in $H$ on three vertices. To add
vertex $n$ to $0,\ldots,n-1$ it enumerates the graph of pairs
that form triples with $n$. Pairs are added in groups by larger
endpoint. When the endpoint is $j$, test (2) for every set
$Y=Z\cup\{n\}$ with $\max Z=j$. If $k=|Z|$ is a multiple of
three the left side is zero. Otherwise $(3-k)^{-1}=3-k$ modulo
three, giving the forbidden count used in the code. Sets of size
at most four always pass. The checker permutes vertex labels using
degree data and discards identical results. Each permutation is
valid regardless of ties. It need not merge every isomorphic pair.

Starting at eight vertices, use (3) over $\mathbf F_7$. Since $D$
vanishes below size three, degree at most four implies

$$
 D(Y)=(4-s)\sum_{T\subseteq Y,\ |T|=3}D(T)
       +\sum_{Q\subseteq Y,\ |Q|=4}D(Q).
$$

Indeed, the coefficient at $Q$ is $D(Q)$ minus the sum of the four
triple values inside $Q$. This formula uses actual values on the
two layers. Discard columns where $p=0$, as those values must be
zero. Impose zero on every row with $p=0$ and find a basis of the
resulting nullspace by modular elimination.

The remaining rows are linear forms in the basis parameters.
Reject any forced zero. Negate rows with $\delta=2$ so all forms
must take values in $U$. Divide each row by its leading nonzero
entry, recording whether that entry belongs to $U$. Identical
normalized rows with different records are impossible since $U$
is a multiplicative subgroup. The checker uses integer arithmetic.
Graph masks of added pairs use at most 45 bits. The matrix product
has at most $\binom{11}3+\binom{11}4=495$ summands per entry,
each of absolute value at most $36$, well within 32-bit range.

| Vertices | After relabeling | After linear test |
|---:|---:|---:|
| 4 | 4 | 4 |
| 5 | 28 | 28 |
| 6 | 357 | 357 |
| 7 | 882 | 882 |
| 8 | 384 | 230 |
| 9 | 119 | 17 |
| 10 | 48 | 4 |
| 11 | 17 | 1 |

The checker verifies the last survivor directly. The vertices
split into $C,P,Q$ of sizes $3,4,4$. Each edge consists of one
vertex in $C$ and two vertices in the same block $P$ or $Q$,
and all such triples are present.

## Excluding the last survivor

Fix one selected vertex of $C$ and set the other two bits of $C$
to zero. With all three bits zero, $p=0$ identically, so every
monomial of $D$ contains a bit from $C$. The remaining polynomial
on $P,Q$ therefore has degree at most three.
If $u,v$ bits are selected in $P,Q$, respectively, then
$p=\binom u2+\binom v2$ modulo three. Hence $D=0$ unless
$u=2$ or $v=2$. In particular, its coefficients using at most
one bit from each block vanish. Every monomial is thus in exactly
one of two parts, using at least two bits from $P$ or at least
two bits from $Q$.

For a selected pair $E$ in $P$, the first part evaluates to an
affine function $a_E+\ell_E\cdot y$ of the bits $y$ in $Q$.
For $v\ne2$ the second part vanishes. Indeed for fixed $y$ with
$v\ne2$, the whole polynomial vanishes on $u=0,1$, where the
first part is zero and the second part is affine in the $P$ bits.
Thus at $v=0,1,3,4$ the affine function must take values in
$-U,U,-U,U$ respectively, by (3) with $p=1$, $s=3+v$.
Enumerating $a_E\in -U$ and the four singleton values in $U$
gives 30 affine functions passing these tests, each with a
different slope vector.

On a triple in $P$ the polynomial vanishes at $v=0,1$.
Subtracting its value at $v=0$ from each singleton value shows
that the three edge slopes in each triangle sum to zero.
The pure cubic on that triple cancels. Adding two triangle
equations and subtracting the other two shows that twice the
difference of two opposite slopes is zero. Hence opposite
edges have equal slopes and equal constants.

Order pairs as $01,02,03,12,13,23$. The first three slopes
sum to zero and the last three are their reverse. The checker
enumerates the 60 ordered possibilities, evaluating the affine
functions on the six pairs in the other block to form a matrix
$M$. The second part has the same description with the blocks
interchanged, giving a matrix $N$. At $u=v=2$, $p=2$ and $s=5$,
so (3) requires every entry of $M+N^{\mathsf T}$ to belong to $U$.
None of the $60^2=3600$ choices passes. This proves the claim.
