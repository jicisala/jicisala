# A first discrepancy of size four is impossible

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed the proof and
the finite check. The argument has not undergone peer review or formal
verification.

**Theorem.** Suppose $F,G$ are positive integer functions on subsets of an
$n=a+b$ element set $X$, of multilinear degrees at most $a,b$, and
$F(S)G(S)=2^{|S|}$. Write $z_i=1+x_i$ for membership indicators $x_i$.
Assume $F$ is homogeneous in the $z_i$. If the pair does not come from
a coordinate partition, its first discrepancy has even size $k\ge6$,
with $a\ge k$ and $b\ge2k+1$.

If $k/2$ is odd we also have $a\ge k+2$.
In particular the classification under this one homogeneity assumption
holds for **all** $a\le7$ or $b\le12$. The proof uses a check on a fixed
six-vertex graph independent of the dimension. A [direct argument](six-hand.md)
also proves the needed inequality without a program.

## 1. The two parts of a discrepancy

We use the notation and results of the [homogeneity argument](../general/homogeneous.md).
Let $A$ consist of the indices $i$ with $F(\{i\})=2$, and $B=X\setminus A$.
Then $|A|=a$, $|B|=b$. For $z_I=\prod_{i\in I}z_i$, put $P=F-z_A$ and
$Q=G-z_B$. Write $d_R$ for the coefficient of $\prod_{i\in R}x_i$ in $P$.
Two useful identities are

$$
\sum_{i\notin R}d_{R\cup\{i\}}=(a-|R|)d_R,\qquad
2^{|S|-a}F(X\setminus S)=2^{|S\cap B|}
 +\sum_{R\subseteq S}(-1)^{|R|}2^{|S|-|R|}d_R.
\tag{1}
$$

In particular the expression on the right in the second identity is
an **integer** power of two, even when $|S|<a$.

If there is a discrepancy, the previous argument gives a first size
$k=2l\ge4$, with $a\ge k$ and $b\ge2k+1$. We first prove that
**every** discrepant set contains at least $l$ elements of each part.
For the assertion about $A$, suppose otherwise and choose a smallest
discrepant $S$ with $|S\cap A|<l$. Delete an element of $A$ if possible,
and otherwise any element of $S$, producing $R$. Every one-element
extension $T$ of $R$ has fewer than $l$ elements of $A$, since $l\ge2$.
By minimality all proper subsets of $T$ have zero discrepancy, and in
particular $d_R=0$. Write $r=|T\cap A|$, $s=|T\cap B|$. Then $s>r$,
as $|T|\ge2l$. The two powers of two in (1) and in $F(T)$ are

$$
2^s+(-1)^{|T|}d_T,\qquad 2^r+d_T.
$$

Uniqueness of the unordered pair of powers of two with a given sum
implies $d_T=0$ for even $|T|$. For odd $|T|$ a nonzero $d_T$ must
equal $2^s-2^r>0$. This contradicts the zero extension sum in (1),
since $d_S\ne0$. The proof for too few elements of $B$ is identical
with $s<r$, so all nonzero terms would be negative.

Consequently $P,Q$ and their coefficients vanish on index sets with
fewer than $l$ elements in either part. For $U\subseteq A$, $|U|=l$,
the coefficient of $\prod_{i\in U}x_i$ in $Q$, viewed as a polynomial
in the $A$ variables, is therefore the function

$$
Q_U(T)=Q(U\cup T)\qquad(T\subseteq B).
$$

Its degree in the $B$ variables is at most $b-l$. Also, applying (1)
to $(l-1)$-sets in $A$ joined to a fixed $T\subseteq B$ and summing gives

$$
\sum_{\substack{U\subseteq A\\|U|=l}}d_{U\cup T}=0.
\tag{2}
$$

Indeed all extensions by an element of $B$ have zero coefficients,
and each surviving term is counted $l$ times.

## 2. The graph attached to two elements of $A$

Suppose $k=4$, so $l=2$. Fix $U\subseteq A$ of size two. On the vertices
of $B$ give a pair $\{i,j\}$ the weight $w_{ij}=d_{U\cup\{i,j\}}$.
These weights are in $\{-3,-2,0,4,12\}$ because $4+w_{ij}$ is a
positive divisor of $16$. They sum to zero at each vertex by (1) on
$U\cup\{i\}$, since extensions having only one element in $B$ vanish.

For $T\subseteq B$, let $D(T)$ be the sum of weights of the pairs in $T$.
When $|T|=3$, set $e_T=d_{U\cup T}$. The two powers
$F(U\cup T)$ and $2^{5-a}F(X\setminus(U\cup T))$ have the values

$$
4+D(T)+e_T,\qquad 8+2D(T)-e_T.
\tag{3}
$$

Their sum is positive, so $D(T)>-4$. Thus any two negative neighbors
of a vertex must have a positive weight between them.

Form a graph using just the negative pairs. Write $d(v),p(v)$ for the
numbers of negative and positive pairs at $v$. By the vertex sum,
$4p(v)\le3d(v)$, and each active vertex has $d(v)\ge2$. For every
edge $vw$ we have

$$
d(w)-1\le p(v)\le\lfloor3d(v)/4\rfloor.
$$

Choosing $w$ of maximum degree gives $d(w)\le4$. For $d(v)=2,3,4$
the upper bound equals $d(v)-1$. By symmetry adjacent vertices
have equal degree $d$ and $p(v)=d-1$.

For each neighbor $w$ of $v$, the other neighbors of $w$ are precisely
the $d-1$ vertices joined positively to $v$. Thus all neighbors of
$v$ have the same neighborhood, and the resulting component is
$K_{d,d}$. All pairs within a class are positive and all weights
between different components are zero. The vertex sum gives the
following three possibilities. For $d=2$ or $3$ the positive weights
must be $4$ because their total is at most $3d$. For $d=4$ their
total is at most $12$, again forcing each to be $4$.

| Component | Weights across classes |
|---|---|
| $K_{2,2}$ | All $-2$ |
| $K_{3,3}$ | A perfect matching of $-2$, all others $-3$ |
| $K_{4,4}$ | All $-3$ |

The list of triple sums and the possible corrections from (3) is

$$
\begin{array}{c|rrrrrr}
D(T)&-3&-2&-1&0&4&12\\ \hline
e_T&0,1&0,2&-2,5&0,4&0,8&0,16 .
\end{array}
$$

Indeed a triple meeting several components contains at most one
nonzero pair. Inside a single component its sum is either $12$ or
$4$ plus two negative weights. A negative correction is possible
only on a triple contained in a $K_{3,3}$.

## 3. A test on six vertices

We show that the sum of all twenty corrections inside any $K_{3,3}$
is strictly positive. Label the two classes $0,1,2$ and $3,4,5$, with
matching pairs $i,i+3$. For a subset $T$ of these six vertices write
$E(T)=\sum_{V\subseteq T,\,|V|=3}e_V$. For each four-set $C$ write
$g_C=d_{U\cup C}$. By (1) the two powers associated to $U\cup C$ are

$$
4+D(C)+E(C)+g_C,\qquad 16+4D(C)-2E(C)+g_C.
$$

Their difference, second minus first, is $3(4+D(C)-E(C))$. For a
nonzero difference $v$, the smaller power must be the largest power
of two dividing $|v|$, because the quotient of the two powers is even.
Thus the difference determines both powers and $g_C$ uniquely whenever
it is possible. The checker stops with an error if a zero difference
occurs on any branch tested.

For a five-set $T$ the sum of the two powers at $U\cup T$ is

$$
36+9D(T)-3E(T)+3\sum_{\substack{C\subset T\\|C|=4}}g_C .
$$

The unknown coefficient $d_{U\cup T}$ cancels. This sum must be at
least two and have at most two ones in binary.

The [exact checker](six_vertices.py) tries both choices from (3) on
each triple. A four-set is tested when its last triple is assigned.
If its difference is impossible then no extension can change that
test. Of the $2^{20}$ assignments, 87 pass all four-set tests.
The five-set tests give this complete list of surviving totals.

| Sum of twenty corrections | Assignments |
|---:|---:|
| 8 | 4 |
| 38 | 6 |
| 40 | 2 |

Run `python six_vertices.py` with Python 3.10 or later. The script uses
only integers and the standard library.

All triples outside such components have nonnegative corrections.
Thus for each $U$ the total correction is nonnegative, and strictly
positive if there is any $K_{3,3}$. Summing over $U$ gives zero by (2).
It follows that **no** $K_{3,3}$ occurs, and all triple corrections
are zero.

## 4. The remaining components

For any four-set $C\subseteq B$ the same difference test now requires
$3(4+D(C))$ to be a difference of powers of two. A class of four in
a $K_{4,4}$ gives $D=24$ and difference $84$, which is impossible
since $4+84=88$ is not a power of two. Two distinct $K_{2,2}$
components give $D=2$ by taking one positive pair in one component
and a negative pair in the other. The difference $18$ is impossible
since $2+18=20$ is not a power of two.

Hence each graph is empty or has exactly one $K_{2,2}$ besides isolated
vertices. For every $T\subseteq B$ one now has $L=4+D(T)\in\{2,4,8\}$.
In fact the weight sum on a triple of the component is zero, as is
the sum on all four vertices.

We prove $d_{U\cup T}=0$ for all two-sets $U$ and all $|T|=s\ge3$ by
induction on $s$. The base $s=3$ was established in Section 3.
If all smaller corrections vanish, put $e=d_{U\cup T}$. The two
powers from (1) are

$$
L+e,\qquad 2^{s-2}L+(-1)^s e.
$$

For even $s\ge4$ the nonzero difference uniquely determines the two
powers, so $e=0$. For odd $s$ their sum uniquely determines the unordered
pair, so $e=0$ or $e=(2^{s-2}-1)L>0$. Equation (2) forces all these
corrections to vanish. We have proved $F(U\cup T)=4+D(T)$ for every
two-set $U\subseteq A$ and every $T\subseteq B$.

## 5. Contradiction from the quotient

Choose $U$ giving a nonempty graph, which exists because the first
discrepancy has size four. Let $C$ be the four vertices of its
$K_{2,2}$. On subsets of $C$, $Q_U$ is nonzero only on pairs.
On a pair of weight $w$ it equals $16/(4+w)-4$. Thus the coefficient
of $x_C$ in this restriction is $4\cdot4-2\cdot2=12$, by
inclusion–exclusion. Adding elements of $B\setminus C$ leaves
$F(U\cup T)$ unchanged and multiplies both $G(U\cup T)$ and $z_B(T)$
by the corresponding power of two. Therefore

$$
Q_U(T)=2^{|T\setminus C|}Q_U(T\cap C).
$$

The coefficient of $x_B$ in $Q_U$ is still $12$, contradicting
$\deg Q_U\le b-2$ from Section 1. This excludes $k=4$.

## 6. Odd half-size

Let $k=2l$ with $l$ odd. Fix an $l$-set $V\subseteq B$ with at least
one nonzero weight $w_U=d_{U\cup V}$ on the $l$-sets $U$ of $A$.
For every $(l-1)$-set $R\subseteq A$, equation (1) on $R\cup V$
gives $\sum_{U\supset R}w_U=0$, since all extensions in $B$ vanish.
Summing over all such $R$ containing a given smaller set yields the
same identity for every $|R|<l$. Thus some $w_U$ is positive and
$w_U\ge2^l$, since $2^l+w_U$ is a power of two.

For this $U$, inclusion–exclusion gives

$$
\sum_{\substack{J\subseteq A\setminus U\\|J|=l}}w_J
=\sum_{R\subseteq U}(-1)^{|R|}\sum_{J\supseteq R}w_J
=(-1)^l w_U=-w_U.
$$

If $a=2l$, the value of $F$ on $(A\setminus U)\cup V$ is therefore
$2^l-w_U\le0$. If $a=2l+1$, write $S=(A\setminus U)\cup V$.
The two powers in (1) and in $F(S)$ are

$$
2^l-2w_U-d_S,\qquad 2^{l+1}-w_U+d_S.
$$

Their sum is $3(2^l-w_U)\le0$. Both cases are impossible, proving
the additional bound. With $k=6$ it gives $a\ge8$.
