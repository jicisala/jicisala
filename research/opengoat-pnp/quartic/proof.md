# A finite proof for complementary quartic caps in arbitrary dimension

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $X$ be a finite set with $|X|=4+b$. Write $S^c=X\setminus S$,
$0\le h(S)\le|S|$ integral,
$$
 F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)}.
$$
Assume the integer multilinear degrees of $F,G$ are at most four and
$b$ respectively. Set $A=\{i:h(\{i\})=1\}$ and call its members red.
The remaining coordinates are blue.

**Theorem.** We have $|A|=4$ and $h(S)=|S\cap A|$ for every $S$.
In particular in the associated switch problem, on adding any one
coordinate exactly one factor doubles and the other stays fixed.
Each product of the two increments is zero.

The proof uses finite exhaustive calculations on at most seven chosen
coordinates. The number of other coordinates can be arbitrarily large.
We do not impose any bound on the amount of cancellation among signed
coefficients. This theorem uses integer degree caps. It does not justify
applying the same result to a table known only to satisfy modular caps.

## 1. Reductions

The [height bound](../mixed/eight.md) gives $h\le8$. For a table $V$
let $V^c(S)=V(S^c)$. Reflection gives, with $k=|S|$, $x=h(S)$,
$y=h(S^c)$,
$$
 y\equiv x+4-2r(S)\pmod6,
$$
where $r$ counts deletions changing the parity of $x$. The number of
parity changes over **all** neighbors of $S$ is four modulo three.
For the derivation see the [Walsh argument](../unpaired/nine.md#1-one-face-determines-all-residues).
In dimension $n=4+b$ the projection there is still onto levels one
and three. The adjacency eigenvalue becomes $n-8$, and the identity
for twice the rank is $2k=n-\sum_i\chi_{\{i\}}$. Thus the same
reflection and adjacency formulas hold.

Let $R=(F-F^c)/3$. This is integral by reflection, is antisymmetric
and has degree at most three by cancellation of the top terms.
Write $\rho_U,f_U$ for the monomial coefficients of $R,F$.

The [seven-red obstruction](seven.md) leaves $|A|\in\{1,4\}$.
If $|A|=4$, the [mixed-pair theorem](../mixed/cross.md) finishes
the proof once $h(\{i,v\})=1$ for every red $i$ and blue $v$.
Our task is to exclude a single red coordinate and all deviations at
mixed pairs in the four-red case.

We may assume at least eleven coordinates throughout the rest of the proof.
Adding a new coordinate $j$ on which $F$ is independent multiplies
$G$ by $1+x_j$ in the indicator variable $x_j$. The second cap and
ground size increase together. The new singleton is blue, the old
states including their complement values persist, and the new mixed
pairs all have first exponent one. Any counterexample of either kind
would therefore give one of size at least eleven.

## 2. Three choices of four coordinates

We call a set of four distinguished coordinates the base $C$.
The coordinates outside it are all blue. The [program](quartic.cpp)
has three branches.

* **four**. Use the four reds as the base, looking only for solutions
  with at least one mixed pair of first exponent different from one.
* **even**. Suppose $A=\{a\}$ and some mixed pair has first exponent
  different from one, hence even. At the red singleton the deletion
  accounts for one parity change. The number of even mixed pairs
  must therefore be a positive multiple of three. Take $a$ and any
  three of their blue endpoints. No agreement among their even
  exponents or their complementary exponents is required.
* **good**. Suppose $A=\{a\}$ and all mixed pairs have first
  exponent one. A further choice is justified next.

In the last case $R$ has value $-5$ at the empty input and each
blue singleton, and $-2$ at the red singleton and all mixed pairs.
In particular $\rho_{\{a,v\}}=0$. For distinct blues $v,w$ put
$$
 t_{vw}=\rho_{\{a,v,w\}}=R(\{a,v,w\})-R(\{v,w\})-3.
$$
Reflection gives the following possibilities, where the rows
refer to the first exponent at $vw$.

| Parity | $R(vw)$ | $R(avw)$ |
| --- | --- | --- |
| Even | $-5,1,-20$ | $0,-21,-2,-84,-8$ |
| Odd | $0,-42$ | $-5,-10,1,-20,2,-40$ |

Thus $t_{vw}=0$ forces $R(vw)=-5$ and $\rho_{vw}=0$.
For every pair $e$ we have
$$
 \sum_{T\supset e,\ |T|=3}\rho_T=-2\rho_e. \tag{1}
$$
Indeed the coefficient of $V^c$ at $U$ is $(-1)^{|U|}$ times the sum
of coefficients of $V$ over supersets of $U$. Apply this to $R^c=-R$.
If all $t$ vanished, every quadratic coefficient would be zero
and summing (1) would give zero total cubic coefficient. Then
$R(X)=-5+3=-2$, contradicting $R(X)=5$.

Choose $v$ incident with a nonzero $t$. By (1) at $\{a,v\}$ the sum
over $w$ of $t_{vw}$ is zero. Choose two neighbors giving opposite
strict signs. With $a$ and $v$ they give a base whose three
coefficients $t$ include both signs. This is the **good** branch.

## 3. Required sums over an arbitrary number of columns

A base word records the states $(x,y)$ of every $S\subseteq C$.
A column for $v\notin C$ records them at $S\cup\{v\}$. Use the
same state lists and coefficient tests as in the
[seven-coordinate proof](seven.md), fixing singleton colors. In
the single-red branches that coordinate occupies bit zero.
Keep the least base word under every permutation preserving the colors.

Let $e$ range over the six pairs of $C$ and $D$ over its four triples.
Comparing coefficients in $R^c=-R$ and $F-F^c=3R$ gives
$$
 \begin{aligned}
 \sum_{v\notin C}\rho_{e\cup\{v\}}
 &=-2\rho_e-\sum_{e\subset D\subset C,\ |D|=3}\rho_D,\\
 \sum_{v\notin C} f_{D\cup\{v\}}&=3\rho_D-2f_D-f_C .
 \end{aligned} \tag{2}
$$
At each of the sixteen subsets $S$ of the base, put a mark of one
on a column if its exponent has different parity from the base
entry, zero otherwise. The sum of the marks there is congruent
modulo three to four minus the number of parity changes in base
directions, by adjacency.

Each column type now has a vector of ten integer contributions
and sixteen marks. Each base specifies the target for the first ten
entries and a least nonnegative residue for each of the last sixteen.

### Initial filtering

If all columns have nonnegative entries in one equation, discard
any single column exceeding its target there. Use the reverse test
if all entries are nonpositive. If a nonzero residue is required
where all marks vanish, discard the base. Repeat until stable.
For **four**, discard any base lacking a column with a wrong mixed
pair. For **even** the checker additionally uses sums and differences
of two of the ten equations with the same sign rule.

In **even** we may pick among eligible bases by minimizing first
the surviving number of columns after this initial filtering and
then the canonical base word. If an additional blue coordinate also
forms an even mixed pair, replacing any of the three blue base
members by it gives another eligible base. Reject its column if
the replacement has been eliminated or has a smaller key.
Use the initial counts throughout these comparisons. Repeat the
sign tests on the columns left after replacement.

### Compatibility graph

For every remaining base test pairs of columns, including a column
with itself, using the [double-difference calculation](seven.md#pair-test).
Complementation still uses all of $X$. The two extra coordinates here
are blue. Only their singleton colors and the color-preserving
permutations of the base change. No assumptions on blue pairs are added.
The neighbors of a column are all column types compatible with it.
A loop means that two distinct coordinates of the same type pass this
test. No loop means that type can occur at most once.

### Deletion without a limit on multiplicities

Suppose a column type occurs. Subtract one copy from each of the
targets. Every other column must be a surviving neighbor of this type.

* There must be at least six other columns. Count each unlooped
  neighbor at most once. A looped neighbor allows any multiplicity.
* In each of the ten equalities a lower bound on the residual sum is
  the sum of all negative entries of unlooped neighbors, or minus
  infinity if any looped neighbor has a negative entry. Use the
  analogous upper bound with positive entries. The residual target
  must lie in the resulting interval.
* For each mark, the attainable upper bound must reach the least
  nonnegative residue of the residual target modulo three.

Remove a type that fails any test and repeat until stable.
This never removes a type used by an actual solution, by induction
over deletions. In the code a loop contributes seven to the test
requiring six other columns. For the interval tests it contributes
a bound of magnitude 10,000 of the corresponding sign. The program
checks that every residual target has magnitude strictly below this.
The lower bounds contain only nonpositive summands and the upper
bounds only nonnegative ones, so these finite sentinels suffice.

## 4. Finite results

| Stage | good | even | four |
| --- | ---: | ---: | ---: |
| Bases | 3,315 | 61,683 | 43,321 |
| Columns | 291,887 | 12,745,717 | 6,436,093 |
| Bases after initial filters | 1,904 | 30,753 | 20,799 |
| Columns after initial filters | 273,864 | 12,131,556 | 6,095,064 |
| Bases sent to pair tests | 1,904 | 23,975 | 20,799 |
| Columns sent to pair tests | 273,864 | 5,241,473 | 6,095,064 |
| Distinct three-coordinate tables | 161 | 343 | 176 |
| Direct pair tests | 45,422,643 | 1,239,453,947 | 7,413,568,684 |
| Compatible unordered pairs including loops after restoring images | 283,919 | 5,862,975 | 12,613,585 |
| Live columns after deletion | 0 | 0 | 149 |

This rules out both single-red branches. In **four** just one base
retains a wrong mixed pair. It has twelve such columns. All twelve
have nonzero contribution vectors and no loops. Every other live
column over that base has the all-zero contribution vector.

Ignore all zero vectors for this last test. This relaxes compatibility
and the size requirement without changing any sums or marks.
The procedure `extend` enumerates all mutually compatible subsets
of the remaining twelve columns by increasing index, testing the
targets at each node, including the empty subset. There is no success.
Thus all mixed pairs are correct, and the mixed-pair theorem completes
the proof.

An additional run of **even** omitted both the two-row sign tests
and the replacement comparisons. This is the version described in
the OpenGoat finding. Its 36,631 nonempty bases and 12,391,593 columns
led to 359 tables, 6,933,229,846 direct tests and 13,614,717 compatible
unordered pairs. It too left zero columns. The [shorter run](quartic.txt)
is sufficient. The optional longer run uses the same checker with
the final argument `plain` after the worker count.

All degree calculations and tests are integral. The state values
used here satisfy $|R|\le85$ and $F\le64$. A difference coefficient
on six bits is bounded in magnitude by $64\cdot85$. Pair totals use
64-bit integers. The program checks the list sizes for packing,
the bounds on projection indices, and the ranges of the residual
targets used by the interval test.

## 5. Reproduction

Use the [output](quartic.txt) and [source](quartic.cpp) with any
C++17 compiler. The optional last argument sets the worker count.
There are no input files or optimization solvers. Run the
[seven-coordinate test](seven.md#conclusion-and-reproduction) as well.

~~~text
g++ -O3 -std=c++17 -pthread quartic.cpp -o quartic
./quartic good 6
./quartic even 6
./quartic four 6
~~~

The preliminary [height calculation](../mixed/eight.md) and
[final mixed-pair theorem](../mixed/cross.md) use the following
additional checks from the preceding directory of results.

~~~text
cd ../mixed
python -B eight.py
python -B odd.py
g++ -O3 -std=c++17 even.cpp -o even
./even
~~~
