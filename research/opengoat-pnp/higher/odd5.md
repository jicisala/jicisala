# An oddness condition on the mixed quartets

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the setting and notation of [the quintic criterion](single.md).
Suppose $|A|=5$. Require $h(S\cup C)=|S|$ only for
$|S|+|C|\le3$ and $|C|\le1$. In addition, suppose
$h(T\cup\{v\})$ is odd for every red triple $T$ and blue vertex $v$.

**Theorem.** These conditions imply the fixed split, for any number
of blue vertices. The tests beyond singletons are 20 red sets,
15 equalities per blue vertex, and 10 parity conditions per blue
vertex. No assumption concerns a red four-set.

At a red triple, all three deletions change parity, and no blue
addition does. By the [neighbor congruence](../general/README.md)
the total number of changes is five modulo three. Both red additions
must therefore change parity. All red four-sets have even exponent.

Write $R_*(U)=2^{|U\cap A|}+2^{5-|U\cap A|}$, and let $D=R-R_*$,
where $R=F+F^c$. Thus $D$ is complement-symmetric of degree at most
four. By reflection, $D\equiv0\pmod{126}$ on sets of size at most
three containing at most one blue vertex. For every red triple $T$,
$$
 \sum_{v\notin T} D(T\cup\{v\})\equiv0\pmod{126}.             \tag{1}
$$
Indeed the coefficient at $T$ of the complemented polynomial is
minus its own coefficient and minus the sum of the coefficients
of the four-sets containing $T$. The first coefficient vanishes
modulo 126. Each of the latter coefficients agrees modulo 126
with the corresponding value by the low-rank condition.

## The finite tests

[The checker](odd5.cpp) uses the same row extension test as in
[the quintic criterion](single.md), for $t=0,1,2$ blue coordinates.
Its predictions in the arithmetic of the earlier proof are the
unflipped base at $t=0$, the actual red row $W(\varnothing)$ at
$t=1$, and
$W(\{v\})+W(\{w\})-W(\varnothing)$ at $t=2$. At $t=0$, subtracting
the unflipped base preserves the two degree bounds. For $t=1,2$,
subtracting the prediction leaves the respective blue differences,
of degrees at most $5-t$ and $4-t$. Impose the assumed equalities
through size three and parity through size four only at $t=0,1$.

The five red four-set exponents may be sorted by permuting the
omitted vertices. This gives eleven possible red rows. For each,
generate every possible one-blue row. Nine red rows have a triple
$T$ such that every one-blue row gives zero contribution at $T$
in (1), while the two red contributions have nonzero sum. These
rows are impossible. The two survivors are exactly the flipped and
unflipped bases of the earlier proof.

For the flipped base, only its own row is possible with one blue.
For the unflipped base, there are 41 possibilities. Apart from the
base itself, each changes exactly one red triple entry, replacing
$(3,12)$ by $(1,3)$. Fix a triple, say mask 7. Four rows make
this change there. For the ten unordered choices of two such rows,
allowing repetitions, the two-blue extension test finds no solution.
In this test the code may sort singleton red exponents within any
class of vertices whose transpositions preserve both given rows.
Such transpositions also preserve the base and generate all
permutations within their class. The unflipped base is symmetric
in all red vertices, so the conclusion applies to every triple.

Consequently at most one blue vertex can change the entry at any
given triple. The two red contributions to (1) are zero for either
base, and a single change contributes $-9$, impossible. Thus
all one-blue rows coincide with the red row. The assumptions of
[the quintic criterion](single.md) now hold, proving the theorem.

## Reproduction

In addition to the earlier checker, run the following with a C++17
compiler and 32-bit or wider integers.

~~~sh
g++ -std=c++17 -O2 odd5.cpp -o odd5
./odd5
~~~

~~~text
flipped 1 columns 1 at mask 7 0
flipped 0 columns 41 at mask 7 4
red rows 11 excluded 9 ordinary 2 pair tests 10 nodes 760410917
~~~
