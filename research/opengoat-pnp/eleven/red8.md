# Both exceptional red pair states are necessary

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the argument and checked the integer certificates.
This research note has not undergone peer review or formal verification.

Use the [eleven-coordinate setting](ranks.md) with caps five and six.
There are eight red singleton exponents one and three blue singleton
exponents zero. Suppose that on every pair the exponent has the parity
of the number of red vertices. Write $x=h(S)$ and $y=h(S^c)$.

**Theorem.** There is a red pair in state $(0,1)$ and a red pair
in state $(0,7)$. In particular there must be two distinct nine-sets,
each containing all three blue vertices, with $G$ values 256 and 4.
The number of incorrect pairs is unrestricted.

## Inventories

The [height bound](triangle8.md) gives $h\le8$. By reflection,
incorrect pairs can be blue $(2,1),(2,7)$ or red $(0,1),(0,7)$.
Count them in that order by $q=(a,b,r,s)$. The [pair restrictions](eight56.md)
give 108 candidates, with $r+s>0$ after ruling out blue errors alone.
The [parity bound](parity.md) gives $a+r>0$.
We know there are [at least three errors](two56.md).
Assume $rs=0$. Exactly 28 count vectors pass these tests.

Use the [rank equations and state order](ranks.md#theorem-2) with
57 monochromatic and 108 mixed triples. Throughout, count lists are
in $L_0$ order for monochromatic triples and $L_2$ order otherwise.
As in that calculation the number of odd triples is 85 modulo three.
For each red pair the number of odd triple extensions is zero modulo
three, and for each blue or mixed pair it is two modulo three, by
the neighbor law. Thus each of the two mixed triple color compositions
has odd count divisible by three. For two reds this follows from the
red pair incidences, and for two blues the three blue pairs contribute
six modulo three with the all-blue triple counted three times.

The checker uses the same inventory enumeration as in the rank equations.
In the notation there, $b+v\equiv1$ on the pure triples and $Y+V\equiv0$
on the mixed triples, modulo three. The bounds on $k$ and $j$ in the
loops simply enforce $0\le h\le V$ and $0\le l\le X$ using the two
displayed linear expressions in that calculation. Recompute all four
moments on every output. Including $q$, this gives 24,899 inventories.

## Splitting the counts by color

Write $R=(F+F^c)/3$. At a vertex $i$ let $d_1,d_7$ count incident
incorrect pairs by complementary exponent. The rank-two total of $R$ is
$$
 D=289-9a+33b-3r+39s.
$$
The sum $M_i$ of $R$ over the triples containing $i$ is
$$
 M_i=\begin{cases}
 D-115-15d_1+195d_7&\text{red},\\
 D-70-45d_1+165d_7&\text{blue}.
 \end{cases}
$$
Indeed, with $p_i$ the sum on its incident pairs, the
[rank interpolation with one fixed vertex](two56.md#rank-sums)
gives $M_i=-15R(i)+5p_i+D-6\cdot81+21\cdot11$.
Here $p_i$ equals $46-3d_1+39d_7$ or $70-9d_1+33d_7$ respectively.

Try the state of the unique blue triple and subtract it from
the monochromatic counts. Split off a list $H$ of size 24 for triples
with one red from the mixed counts. The remaining list $U$ has size 84.
Require the odd count in $H$ divisible by three. The sum on the red
vertices is
$$
 \sum_{|S|=3}|S\cap A|R(S)=8(D-115)-30r+390s,
$$
where $A$ is the red set. Test this by weighting the four compositions
by their red counts. This step is called division in the checker.

## Allocating triples to the three blue vertices

Index the three blue pairs by their omitted vertices, ordered by
complementary exponent with the classes in order $1,7,5$.
For each blue vertex $i$ let $H_i$ count the eight extensions of the
opposite blue pair by a red vertex, and let $U_i$ count the 28
extensions of $i$ by a red pair. These are sublists of $H$ and $U$.
Let $p$ be the parity of the blue triple and $R_*$ its $R$ value.
Write $o(V)$ for the number of odd states in a list and $R(V)$ for
the sum of its $R$ values.

The necessary tests are
$$
\begin{aligned}
 o(H_i)&\equiv 2-p, & o(U_i)&\equiv p \pmod3,\\
 R(U_i)-R(H_i)&=M_i-R_*-R(H).
\end{aligned}
$$
The first congruence counts odd extensions of the opposite blue pair.
For the second, sum over all eight mixed pairs containing $i$.
This gives $2o(U_i)+o(H)-o(H_i)\equiv16\pmod3$.
The equality follows from the triple sum at $i$.
Generate the possible columns $(H_i,U_i)$ using these tests.
Choose two columns and obtain the third by subtraction, checking
membership in its list. Vertices with equal opposite pair labels
can be sorted by column, since all their permutations preserve
the pair labels.

## Integer inequalities

Use the [population equations](eight56.md#the-population-equations).
For each test append the recorded counts as equality rows. The
[integer certificates](red8.json) use arbitrary weights on equalities
and nonnegative weights on upper inequalities. For the resulting
system $Mz\le b$, the population $z$ has total 1024, so any feasible
row of counts must satisfy
$$
 wb-1024\min_j(wM)_j\ge0 .
$$
Only the first entries of $b$ depend on the recorded counts.

| Test | Additional grouping or data | Weights | Input | Kept |
|---|---|---:|---:|---:|
| Inventories | Red and blue blocks | 27 | 24,899 | 38 |
| Required blue error | Mark its two ends and impose its state | 4 | 54 | 48 |
| All blue pairs | Three separate blue vertices, ordered as above | 13 | 32 | 13 |
| Divisions | Red and blue blocks | 8 | 500 | 20 |
| Divisions with blue labels | Three separate blue vertices | 4 | 20 | 10 |
| Blue column | One blue vertex, its opposite pair and their labels | 14 | 204 | 6 |

In the second test retain an inventory only when each required type of
blue error passes. Thus 32 inventories reach the third test.
The ten divisions yield 396 allocations. For each of their 204
distinct columns, mark its blue vertex in a singleton block and put
the other two blues together. Include the label of the opposite pair
and the two lists in the column. An allocation requires all three
columns to pass. Exactly one allocation survives.

## The last graph

In the final allocation, for the first blue vertex $z$ both incident
blue pairs have eight odd extensions by a red vertex. Exactly three
odd triples contain $z$ and two reds. Form the simple graph on the
reds with edges given by these three triples after removing $z$.
For each red vertex $v$ the mixed pair $vz$ requires two odd
extensions modulo three. Both blue extensions are already odd,
so every graph degree is divisible by three. A nonempty simple
graph of this kind has at least four nonisolated vertices and
at least six edges. This contradicts the three edges and proves
the theorem.

Run the [checker](red8.py) with Python 3.10 or later in this directory.
It uses only the standard library and imports the earlier checkers.

~~~sh
python -B red8.py
~~~
