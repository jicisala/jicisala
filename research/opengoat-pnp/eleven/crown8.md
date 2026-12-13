# The two extensions of complementary exponent seven have different colors

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed the argument and checked the integer certificates.
The result has not undergone peer review or formal verification.

Use the [eight-red, three-change setting](core8.md), with $E$ the
red pair of state $(0,7)$. There are precisely two triples with
complementary exponent seven, both containing $E$.

**Theorem.** Their third vertices have different colors. The all-blue
triple has state $(1,6)$. In the [usual state order](ranks.md#theorem-2)
the counts of the monochromatic and mixed triples must be

~~~
1 1 6 9 1 39 0 | 11 1 27 66 0 3
~~~

The counts of the triples with one red must be either
$(0,0,11,12,0,1)$ or $(2,0,14,7,0,1)$. The argument leaves 17 possible
allocations to the individual blue vertices, without establishing that
any can be realized on the cube.

## Marking the two extensions

Use the [integer projection tests](red8.md#integer-inequalities)
and the 85 cases after [the preceding reduction](core8.md).
They each specify the 47 entries of [the previous model](three8.md),
including the two lists of extensions of $E$. Retain these entries
even when a block is split into smaller blocks by summing over all
the corresponding smaller classes.

Let $i$ count red third vertices of the two triples in question.
Put the ends of $E$ together. In each color separate the selected
third vertices from all others and require each selected vertex to
extend $E$ to a triple of complementary exponent seven. All red blocks
precede the blue blocks. Here are the block sizes and test counts.

| $i$ | Blocks | Input | Kept |
|---:|---|---:|---:|
| 0 | $(2,6,2,1)$ | 29 | 7 |
| 1 | $(2,1,5,1,2)$ | 33 | 13 |
| 2 | $(2,2,4,3)$ | 23 | 0 |

For $i=0$ let $Q$ be the union of the two triples. Also specify its
state. The 20 choices per case are all $(x,y)$ with $0\le x\le4$,
$0\le y\le7$ and $x+y$ odd. Of the 140 inputs, 15 pass and all have
$y=7$.

## Blue vertices

Use the [allocation and marked blue vertex tests](red8.md). For each
of the three blues record six counts for triples with one red and
both other blues, then six counts for triples with two reds and this
blue. There are 440 distinct tests with a single marked blue, of
which 139 pass. Require all three to pass.

Assign the three blue extensions of $E$ to the blue vertices in all
orders allowed by the latter six counts. Sort the vertices with
complementary exponent seven on these extensions first, then by
extension state index and the twelve recorded counts. Use blocks
$(2,6,1,1,1)$ for $i=0$ and $(2,1,5,1,1,1)$ for $i=1$, retaining
the distinguished red extension in the second case. Fix all three
extension states and lists of twelve counts.

For $i=1$ the test takes 96 inputs to 17. They give the counts in
the theorem. For $i=0$ it takes 78 inputs to six.

## Five coordinates for the last six cases

Write $b_0,b_1$ for the selected blues, $b_2$ for the third and $B$
for the set of all three. In all six cases $B$ has state $(0,5)$.
Every extension of $\{b_0,b_1\}$ by a red has state $(1,4)$. The
other two predecessors of $Q$ have state $(0,7)$. The count of odd
predecessors is two. With $y=7$ the
[reflection congruence](ranks.md) gives $x=0$, so $R(Q)=43$ for
$R=(F+F^c)/3$.

Let $h_j$ count the states of the two triples made from
$B\setminus\{b_j\}$ and one end of $E$. The list $h_2$ is known.
Choose $h_0,h_1$ as sublists of size two from the respective counts
on all eight reds. Adding the three lists and the state of $Q$
takes 90 inputs to twelve. In each, there is at most one odd
exponent across $h_0,h_1$.

Use $o$ for the odd count on a list, $v$ for the unit vector recording
the state of $E\cup\{b_2\}$ and $s=o(h_0)+o(h_1)$. Among the
quartets on $E\cup B$ other than $Q$ the odd predecessor counts are

* $o(h_j)+o(v)$ on $E\cup(B\setminus\{b_j\})$, $j=0,1$,
* $1+s,1$ on the two quartets consisting of one end of $E$ and all
  blues, in either order.

In the second line each end contributes one odd predecessor from
$h_2$, the blue triple is even and at most one other predecessor
is odd. Only the unordered pair of states matters in this projection.

Enumerate states for these four quartets satisfying reflection.
Writing $R$ also for the weighted sum on a count list, the value
on the full quintet is the sum on these four quartets plus

$$
 11-45+112-11-R(v)-86-R(h_0)-R(h_1)-12+43.
$$

Indeed $R$ has degree at most four, so its fifth alternating difference
vanishes. The first three terms are the alternating sums through
size two. The subtractions account for $B$, the three extensions of
$E$ and the six other triples. The last term is $R(Q)$.

Try each quintet state with this value and the required predecessor
residue, including $Q$ as an even predecessor. Fix the new counts
in the same projection. All 4,916 inputs fail.

## Reproduction

Use Python 3.10 or later and run `python -B core8.py` followed by
`python -B crown8.py` from this directory. The [checker](crown8.py)
uses [integer weights](crown8.json) found by numerical optimization.
The verification uses integer arithmetic. The final output line is
`Remaining 17 6`, recording the 17 allocations and the six distinct
47-entry cases to which they belong.
