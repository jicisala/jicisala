# Rectangular vanishing forces many common coefficients

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Suppose the hypotheses and notation of [the strict radius
bound](radius.md) hold. Thus $F,G$ are integer tables of
complementary degree caps, $F=2^h$ with the parity of $h$
given by $p=|S\cap A|$, and the split fails. Put
$$
 L=2\cdot3^{j-1},\qquad w=(h-p)/L,\qquad
 \delta=2^L,\qquad
 \mathcal S=\operatorname{supp}\widehat{(w\bmod3)}.
$$
The transform here is the normalized Walsh transform over
$\mathbb F_3$ on subsets of $A\sqcup B$.

**Theorem.** If $L\ge6$ then $|\mathcal S|\ge6\delta-21$.
For $j=2$ this gives at least 363 terms in the first nonzero digit.
The support bound uses no assumption on the dimension or rank.

Write the Walsh coefficients as a matrix
$M_{xy}=\widehat w(x,y)$, $x\subseteq A$, $y\subseteq B$.
As in the [first digit calculation](../uniform/cover.md),
$M$ is nonzero and its support is balanced, so every nonzero
entry has $|x|=|y|$. There are at least $L+1$ nonzero columns.
Indeed the span of the $B$ indices of the support has orthogonal
complement contained in $\pi_B K$, where $K$ is the period space
of $w$ modulo three. Thus the dimension of that span is at least
$\rho(\pi_B K)\ge L+1$. Here a binary subspace of codimension $d$
has covering radius at most $d$, since a basis of $d$ coordinate
images in the quotient represents every coset. The same argument
applies to the rows.

We use an elementary support estimate. If a function on subsets
of any finite set is nonzero modulo three and vanishes on sets of
size less than $L$, its Walsh transform has at least $\delta$
nonzero entries. Indeed take a smallest nonzero input $U$. Group
the coefficients by restriction to $U$. Their sums give the
Walsh coefficients on the restricted cube where just the full
input has nonzero value. Thus all $2^{|U|}$ groups are nonzero.
The converse form, switching the roles of inputs and coefficients,
follows by Walsh inversion.

## 1. At least three dense columns

Suppose for contradiction that $|\mathcal S|<6\delta-21$.
For inputs $S\subseteq A$, $T\subseteq B$ the integer bounds give
$$
 -|S|\le Lw(S,T)\le |T|.                                   \tag{1}
$$
Thus $w$ vanishes whenever both sizes are less than $L$.

Choose $k$ least such that there are $U\subseteq A$ of size $k$
and $T_0\subseteq B$ of size less than $L$ with
$w(U,T_0)\ne0$ modulo three. If no such input exists,
then for each fixed $S$ the function of $T$ vanishes below size
$L$. In particular for each fixed $x$ the partial transform in $A$
has that vanishing in $B$. Every nonzero row of $M$ therefore
has at least $\delta$ entries, contradicting the bound on the total
since there are at least $L+1$ nonzero rows. We have $k\ge L$.
If $k\ge L+3$, the support estimate for $w(\cdot,T_0)$ already
gives at least $8\delta$ distinct $A$ indices. Thus
$L\le k\le L+2$.

For each $\alpha\subseteq U$, group all rows with
$x\cap U=\alpha$ and form the vector
$$
 g_\alpha(y)=-2^k(-1)^{|\alpha|}
     \sum_{x:\,x\cap U=\alpha} M_{xy}\quad\text{in }\mathbb F_3 .
$$
For all $|T|<L$ its unnormalized character sums satisfy
$$
 \sum_y g_\alpha(y)(-1)^{|y\cap T|}=-w(U,T)\in\{0,1\}.      \tag{2}
$$
Indeed, on subsets of $U$ all proper inputs have $w(S,T)=0$
modulo three by minimality. Taking its Walsh coefficient at
$\alpha$ proves the equality. The range follows from (1) and
$k<2L$. At $T_0$ this sum is one, so no vector $g_\alpha$ is zero.
The character sums in (2) are independent of $\alpha$.

For $\alpha\ne\varnothing$, balance excludes the column
$y=\varnothing$. Such a $g_\alpha$ must have support at least
three. A single nonempty index gives both signs on inputs of
size at most one. For two distinct nonempty indices the corresponding
binary linear forms are independent. All four sign patterns occur
already on inputs of size at most two, by choosing a basis of
two coordinate columns for the pair of forms. The two coefficients
are signs modulo three, so some choice makes both summands one
and their sum two. These possibilities contradict (2).

If $k\ge L+1$, counting the disjoint groups gives at least
$3(2^k-1)+1\ge6\delta-2$ entries. Thus $k=L$. Some nonempty
$\alpha$ has $g_\alpha$ supported on $m\le5$ entries, since
otherwise the total would be at least $6(\delta-1)+1$.
Fix such a vector $g$, with $3\le m\le5$.
Any other distinct vector $g_\beta$ differs from $g$ on at least
$\delta$ coordinates by (2) and the support estimate.
Thus a differing vector has at least $\delta-m$ entries.
If three or more groups differed, the total would be at least
$$
 (\delta-3)m+3(\delta-m)=3\delta+m(\delta-6)\ge6\delta-18 .
$$
This is impossible. Hence at least $\delta-2$ groups have the same
vector $g$. Each of its at least three nonzero positions therefore
indexes a column of $M$ with at least $\delta-2$ nonzero entries.

## 2. Counting the intersection

Exchange $A,B$ and $F,G$, which replaces $w$ by $-w$ and
transposes the support. The same proof gives three rows of size at
least $\delta-2$. The three columns and these three rows have at
most nine common positions, so
$$
 |\mathcal S|\ge6(\delta-2)-9=6\delta-21,
$$
a contradiction.

## 3. Consequences

Every index in $\mathcal S$ becomes a common index after taking
symmetric difference with $A$. At each other than the split index
itself the two top coefficients $c_I,d_I$ have
$c_Id_I/3^{2j}\equiv-1\pmod3$, as in the
[first-error proof](../cancellation/first-error.md). For $j\ge2$
choose 362 such indices. If at least 242 products are negative,
the cancellation mass $M$ is at least $242\cdot81=19602$.
Otherwise at least 121 are positive, so $M+1$ is at least
$121\cdot162=19602$. In either case $M\ge19601$.

Separately, the strict radius bound extends the finite obstruction
of [the earlier reduction](../frontier/reduction.md) to residual cap
$r=13$. Indeed if the proposed modular split holds globally, any
failure over the integers has $j\ge2$ and hence at least fourteen
active positions on each side. The constant and matched positions
are inactive by the same projection argument as there. This is
impossible for $r\le13$. If instead the modular split fails, retain
the first witnessing $l$ pairs as in that reduction. The
[new lifting bound](thirds.md) gives $3l\le r$, including trivially
the case $l=0$. Thus when $r=13$ one obtains a nonsplit modular
cube with first cap $13\le d=13+l\le17$. Applying the
[twin bound](../frontier/twins.md) at that cap gives a finite
dimension bound independent of the number of pairs.
