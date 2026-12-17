# Twenty possibilities for the signs on odd inputs

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this argument and its finite check.
This note has not undergone peer review or Lean verification.

Use the [modular quintic setting](parity23.md) on ten bits. Let
$A$ consist of the red points with singleton exponent one, $B$
of the blue points, and $s(S)=|S\cap A|$. Suppose $h(T)\equiv
s(T)\pmod2$ on every triple. Mark a subset if its exponent has
incorrect parity.

**Result.** Up to permutations within the two colors and exchange
of the factors and colors, the sign restriction to sets of odd
size has at most 20 possibilities. Any departure from the standard
sign there requires at least 32 marked five-sets.

This is an exact classification at the level of the pure Walsh
constraint modulo three. Realizability under the two original degree
bounds modulo 63 is a further question.

## Reduction

The [sum on triples](star55.md#counting-pure-triples) gives five
points of each color. By [reflection](../frontier/balanced.md#reflection),
$t=(-1)^h$ belongs to Walsh level five modulo three. It changes sign
under complementation, so marks come in complementary pairs. All
odd-size inputs except five-sets are already unmarked, using the
hypothesis at size three and the definitions at size one.

Let $g$ be $t-(-1)^s$ on odd inputs and zero elsewhere, over the
field of three elements. Multiplication by the full character sends
each level-five character to another one. Thus projecting to odd
inputs preserves level five, and $g$ belongs to that level. Its
values are $(-1)^s$ on the marked five-sets and zero elsewhere.
In particular, for each $U$ of size at most four,
$$
              \sum_{S\supseteq U}g(S)=0\pmod3.                 \tag{1}
$$
This is orthogonality to the membership monomial at $U$. Conversely,
for such a marking, (1) eliminates all Walsh levels below five since
each low character is a linear combination of these monomials.
Multiplication by the full character negates $g$, eliminating
levels above five too. Thus (1) suffices for this sign constraint.

## Enumeration

Index each color independently by five points. Use the following
binary data, recording only one member of each complementary pair.

* $z$ records the mark at $B$, also the mark at $A$.
* $N_{ij}$ records the mark on the red singleton $i$ together with
  all blues except $j$.
* $D_{IJ}$ records the mark on the red pair $I$ together with
  all blues except the pair $J$.

Apply (1) on a pure blue quartet. Every column sum of $N$ is
$z$ modulo three. By exchange the same holds for the row sums.
For $U$ consisting of the red singleton $i$ together with all blues
except $J=\{j,k\}$, (1) gives
$$
              \sum_{I\ni i}D_{IJ}=N_{ij}+N_{ik}\pmod3.
$$
There is also the transposed condition, since exchanging the factors
and colors transposes both matrices, using complementation.

The [checker](oddmarks.py) takes each possible $z$, enumerates the
rows of $N$ as nondecreasing five-bit masks and keeps the least such
list under column permutations after sorting the rows again. For
each column of $D$, try the graphs on the five red points with the
prescribed degree residues. For each row of $D$ simultaneously
maintain the possible graphs on blue points. Each chosen column
discards all incompatible row options. This covers every binary $D$
satisfying the displayed constraints.

For each $N$ enumerate all permutations preserving it, allowing also
transposition. The checker verifies that every listed $N$ is equivalent
to its transpose. Partition the matrices $D$ into orbits under these
symmetries and check (1) explicitly for each representative. All
pass. To recover labeled counts multiply each orbit size by
$120^2/r$, where $r$ is the number of row and column permutation
pairs preserving $N$ without transposition. The color classes remain
fixed for this count.

## Output

Run **python -B oddmarks.py** with Python 3.10 or later. The checker
prints each representative, giving $z$, the five row masks of $N$
and the ten column masks of $D$. Pair indices are lexicographic,
low bit first. The final counts are as follows.

| Marked five-sets | Classes | Labeled patterns |
|---:|---:|---:|
| 0 | 1 | 1 |
| 32 | 1 | 120 |
| 72 | 2 | 225 |
| 84 | 1 | 1,200 |
| 90 | 2 | 3,840 |
| 116 | 2 | 4,950 |
| 122 | 7 | 14,640 |
| 128 | 1 | 2,400 |
| 134 | 1 | 600 |
| 162 | 1 | 100 |
| 182 | 1 | 120 |
| Total | 20 | 28,196 |

In the class with 32 marks, pair the reds bijectively with the blues.
A five-set is marked precisely when it takes one point from each
matched pair. This gives the representative with both $N$ and $D$
identity matrices and $z=1$.
