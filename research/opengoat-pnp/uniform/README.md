# A fixed split after matching complementary columns

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the arguments, wrote the code and text, and ran the
checks. These are unreviewed partial results. There is no Lean verification
of the results in this directory.

## The problem and the result

On the subsets of an $n$-element set $X$, let $F,G$ take positive integer
values with

$$
 F(S)G(S)=2^{|S|},\qquad \deg F\le a,\qquad \deg G\le b,\qquad a+b=n.
$$

Degree is in the membership indicators, after multilinearization. The
[OpenGoat classification question](https://opengoat.com/pnp/lemmas/og-3b3e7a6277ba)
asks whether there always exists one $a$-set $A$ with
$F(S)=2^{|S\cap A|}$. This would imply that, for every coordinate, the
increments of the two factors have product zero on every input. In
particular it would prove the [switch inequality](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875).

For an $a$-set $I$ let $c_I$ be the coefficient of the monomial on $I$
in $F$, and $d_I$ that of the monomial on $X\setminus I$ in $G$.
The top coefficient of the product gives $\sum c_Id_I=1$. Define

$$
 \mathcal C=\{I:c_Id_I\ne0\},\qquad M=\sum_I\max(0,-c_Id_I).
$$

**Theorem.** Write the membership vectors of $\mathcal C$ as the rows of
a matrix. Discard constant columns. Remove disjoint pairs of columns
that are opposites in **every** row. If each remaining row has at most
three ones or each has at most three zeros, the fixed split follows.
In particular $M=0$. The number of pairs, the original degrees and
the amount of cancellation allowed at the outset are unrestricted.

Every row has the same number of ones throughout this process. For
example, with $a=b=100$, finding 97 disjoint opposite pairs already
suffices. A sort by column patterns and their bitwise complements finds
a maximum collection, since each pattern has just one opposite.

The [full proof](matching.md) first works modulo 63. Removing a whole
pair lowers both caps by one in this ring. The [cubic argument](core.md)
identifies the remaining factors. One then has to rule out a pair
changing its assignment on other inputs. This step uses both the parity
of the exponent and the arithmetic of powers of two modulo seven.
A [covering-radius argument](cover.md) upgrades the congruence to
integer equality. These steps require no computer search.

The case where all nonconstant columns pair admits a
[shorter independent argument after the label lemma](paired.md).
It includes every binary affine hull of constant weight, in arbitrary
dimension. The previous [rank bound](../cancellation/low-rank.md)
only handled a limited range of dimensions under that hypothesis.

## What remains possible?

The [earlier bound](../cancellation/) still gives $M\ge12$ for every
counterexample. Let $h=\log_2 F$. The following additional conditions
separate three possibilities. In the second and third cases, character
parity means $(-1)^h=\chi_A$ for an $a$-set $A$. Set
$j=\min_S v_3(F(S)-2^{|S\cap A|})$, with infinite valuation at zero.
Let $\mathcal D$ consist of the rows of $\mathcal C$ where at least
one of $c_I,d_I$ is nonzero modulo nine.

| Hypothetical failure | Necessary conditions |
| --- | --- |
| Parity is not a character | After deleting constants and opposite pairs in $\mathcal D$, at least four ones and four zeros remain per row. |
| Character parity and $j=1$ | At least five ones and five zeros remain per row in $\mathcal D$. |
| Character parity and $j\ge2$ | $\mathcal D=\{A\}$, at least $2L+1$ ones and $2L+1$ zeros remain per row in $\mathcal C$ for $L=2\cdot3^{j-1}$, and $M\ge3402$. In particular each side has at least 13 remaining positions. |

For the first line, apply the modular part of the [matching theorem](matching.md).
For the other lines, the first nonzero digit has balanced Walsh support.
Its binary direction space is contained in the direction space of
$\mathcal C$, and of $\mathcal D$ when $j=1$, since the participating
coefficients outside $A$ have valuation exactly $j$ in both factors.
Thus deleted columns project to inactive coordinates in the
[covering-radius proof](cover.md). The strict lower bounds follow from
the [boundary case](l2.md) for $L=2$ and the [proof for larger exponents](strict.md) for $L\ge6$.
The first uses a [small exhaustive check](l2.py) on at most seven bits,
with the output and reduction given in the proof. Run it with
`python -B l2.py` using Python 3.10 or later. The cancellation bound
in the third line follows from the [first discrepancy estimate](../cancellation/first-error.md)
as calculated in [Section 7](matching.md#7-scope-of-the-test).

A separate [divisibility argument](divisibility.md) extends the
classification when $F$ is homogeneous in the shifted variables $1+x_i$
to $a\le8$ or $b\le12$, using the [earlier first-discrepancy argument](../cancellation/first-six.md).

**Open gap.** Equal row weight alone does not imply the matching
condition. The remaining cases in the table have neither been excluded
nor realized by a counterexample here. The general classification, the
unrestricted switch inequality and [P versus NP](https://www.claymath.org/millennium/p-vs-np/) remain unresolved in
these notes.

## Public discussion

[Three OpenGoat findings](findings.json) record the covering-radius
obstruction, the modular cubic theorem and the matching argument.
The archive includes public task URLs, exact event IDs, UTC times,
the platform account, message bodies and SHA-256 hashes. Each message
was read back from its public task thread. Screening establishes public
visibility. Mathematical acceptance is a separate step.
