# A mixed-pair criterion for the quartic case in every dimension

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $|X|=4+b$. For each $S\subseteq X$ take an integer $0\le h(S)\le|S|$.
Assume the multilinear degrees of $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$ are at most four and $b$ over the integers.
Write $A=\{i:h(\{i\})=1\}$ and $B=X\setminus A$. We call $A$ red
and $B$ blue.

**Theorem.** If $|A|=4$ and $h(\{i,v\})=1$ for every $i\in A$,
$v\in B$, then $h(S)=|S\cap A|$ for every $S$. Only $4b$ pairs
are tested. No same-color pair, complementary pair or larger
input has to be prescribed. The number $b$ is arbitrary.

The [quartic height bound](eight.md) gives $h\le8$.
As in the [reflection proof](../unpaired/nine.md#1-one-face-determines-all-residues),
the sign $(-1)^h$ has only Walsh level four modulo three. In
dimension $4+b$ its adjacency eigenvalue is $(4+b)-8$. Hence
the number of parity-changing neighbors at each vertex is four
modulo three. Reflection gives $h(S^c)=h(S)+4-2r(S)$ modulo six,
where $r$ counts parity-changing deletions. These statements do
not require the conclusion about pairs.

At a red singleton the deletion changes parity, and adding a blue
coordinate leaves parity unchanged. Thus the number of its three
red partners giving an even exponent is zero modulo three. Either
all three give an even exponent or all three give an odd exponent.
Since an edge has the same parity at both ends, the six red pairs
are all even or all odd.

* [All odd](odd.md) is impossible. For each of 20 possible red
  bases, one coefficient would have to be a sum of numbers of
  the opposite weak sign.
* [All even](even.md) forces the split. Signed sums of up to four
  equations eliminate the exceptional red bases. On the remaining
  bases a two-blue calculation and the degree bound for $G$ exclude
  all misassigned pairs.

This proves the theorem. For a fixed grouping the converse follows
by direct substitution.

## Relation to the other tests

The [two-point theorem](local.md) needs no assumption on the number
of doubled singletons when all pairs are tested. It also gives a
separate proof when at least two singletons double $F$ and all pairs
touching those singletons are correct.

In [ten dimensions](red46.md) both hypotheses of the present theorem
are proved, including the mixed-pair condition. Beyond ten the
present argument still needs the two hypotheses. The degree bounds
here are integer bounds throughout. Deleting paired coordinates in
a larger cube may preserve only modular degree bounds, which do not
suffice for this argument.
