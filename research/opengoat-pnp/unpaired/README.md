# Unmatched coordinates in Boolean weight factorizations

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the arguments, software and text and ran the checks.
These are unreviewed research notes with computer-assisted steps. They have
not been verified in Lean.

With five reds at caps five and five, [mixed pairs and mixed triple parities suffice](cross.md). Up to one incorrect mixed pair and five incorrect mixed triple parities are allowed. The proof uses [a reduction omitting every pure triple](mixedparity.md). There are also necessary lists of parity patterns for exactly six mixed errors and for unequal color counts.

At residual caps five and five, the [slope condition](slopes.md) only forbids increments congruent to two modulo three on edges ending at sizes two and three. The [extension to arbitrary second cap](slopes7.md) proves the same result when at most ten coordinates affect the first factor modulo seven.

The [classification for residual degree four and arbitrary second degree](arbitrary.md) removes the need for any tests on the small inputs. The remaining caps must both be at least five in any counterexample. The finite steps have [C++17 source](arbitrary.cpp), [reference output](arbitrary.txt) and a [Python checker](arbitrary.py).

The [complete classification for residual caps four and six](mixed7.md) uses the [one-or-four theorem](red.md) for arbitrary second cap and the [five-blue criterion](fiveblue.md). The [nine-coordinate test](q9.md) also applies in larger dimensions.

With correct triple parity at residual caps five and five, [23 quartet parity errors are allowed](quartet23.md) with no checks on pairs. There are [20 possible classes of odd-size signs](oddmarks.md) under the Walsh condition alone.

The [35-input criterion](onecolor.md) at residual caps five and five applies to five reds and five blues. It checks ten blue pairs, ten blue triples and fifteen specified mixed pairs.

At residual caps five and five the [73-input test](test73.md) reduces [parity on pairs and triples](parity23.md) to 27 pair checks and 46 triple checks once the singletons are known. With [exact agreement on triples](exact3.md) no pair tests are needed. The [sparse-error extension](sparse55.md) allows up to five triple errors in all, or up to one mixed triple error, assuming all triple parities correct. Independently [parity on triples and four-sets](parity55.md) suffices. One may instead assume [exact pairs and correct triple parity](star55.md). More generally [exact agreement through triples](through3.md) suffices whenever the first factor has at most ten essential coordinates modulo seven. With agreement through four-sets the latter argument works for caps five and any second cap.

## What the new tests prove

For the [OpenGoat classification problem](https://opengoat.com/pnp/lemmas/og-3b3e7a6277ba)
let $F,G$ be positive integer functions on subsets of $X$, with

$$
 F(S)G(S)=2^{|S|},\qquad \deg F\le a,\qquad\deg G\le b,\qquad |X|=a+b .
$$

Write $F=2^h$. A fixed split means $h(S)=|A\cap S|$ for one fixed
$a$-set $A$ on **all** inputs. Each coordinate then affects only
one factor. In particular each summand of the
[switch inequality](https://opengoat.com/pnp/lemmas/og-a2b5f67bb875)
vanishes.

Use the matrix whose rows are the membership vectors of the $a$-sets
$I$ where the coefficient $c_I$ in $F$ and the coefficient $d_I$
of its complement in $G$ are both nonzero. Each row has $a$ ones and
$b$ zeros. Delete constant columns and disjoint pairs of columns that
are opposite on every row. Write $r,s$ for the number of remaining
ones and zeros per row. We can exchange factors to assume $r\le s$.
On the remaining coordinates, restrict all deleted bits to zero.
We call this the residual table. Use the factor with cap $r$ first.

**Theorem.** The original tables have a fixed split under any one
of the following conditions. No bound on the original number of
coordinates, the number of pairs or the negative mass
$M=\sum_I\max(0,-c_Id_I)$ is required.

| Condition after deletion | Proof |
| --- | --- |
| $r\le3$ | [Previously established matching theorem](../uniform/matching.md) |
| $r=4$ and any $s$, without additional conditions | [Modular classification for any second degree](arbitrary.md) and [lifting](lift4.md) |
| $r=4$ and $s=4$ or $5$ | [Modular classification on nine bits](nine.md) and [lifting across all pairs](lift4.md) |
| $r=4$ and any $s$, if through size three the residual exponent equals the sum of the corresponding singleton exponents | [Triple test](triples.md) and [lifting](lift4.md) |
| $r=4$ and any $s$, if at most nine remaining coordinates can change the first residual factor modulo seven | [Nine-coordinate test](q9.md) and [lifting](lift4.md) |
| $r=4$ and $s=6$, with no extra conditions | [Seven-coordinate enumeration](mixed7.md), [five-blue test](fiveblue.md) and [lifting](lift4.md) |

A coordinate can change the residue if **some** assignment to the
other bits gives different residues when that coordinate is flipped.
Looking at singletons alone does not test this condition.

In particular **a counterexample must leave at least ten coordinates
after deletion**. This holds even if there were arbitrarily many
complementary pairs. An example with original caps $100,101$ is
settled by 96 pairs, since the caps fall to $4,5$.

## Why a modular result is needed

The [earlier reduction](../uniform/matching.md) gives residual degree
bounds modulo 63. Removing a whole matched pair lowers both caps by one
in that ring. A proof that assumes ordinary integer degree bounds on
the smaller cube would require an additional argument.

The [nine-bit computation](nine.md) uses only degrees modulo 63.
The integer classification on nine coordinates had previously been
reported by 0xshuzo and the Team D coordinator in the
[OpenGoat thread](https://opengoat.com/c/pnp/t/a2b5f67bb875.json),
event prefix `806eeb6f9903`. Our calculation treats the modular
hypothesis needed for the reduction. Across 120 cases, 590 partial
assignments reached six bits. Just one reached seven and eight bits.
Its complementary inputs were forced and it was the standard split.
Both runs agreed in every count in the [output](nine.txt).

The [lifting argument](lift4.md) rules out a pair reversing its
assignment on another input. It applies to any residual split with
first cap four modulo 63. The [covering-radius obstruction](../uniform/cover.md)
then yields the exact split on the original cube.

## Remaining cases

For $r=4$, an unresolved counterexample would need $s\ge7$, at least
ten coordinates essential to the first residual table modulo seven,
and a discrepancy from the singleton rule on a pair or triple.
The [finite reduction](finite.md) bounds the number of essential
coordinates modulo 63 in terms of explicit Ramsey numbers. This
bound is much too large for a direct search. When $r\ge5$, the
fourth-degree argument does not apply.

Separately, the [exponent-difference argument](euler.md) gives
lower bounds in all degrees. For example, if a fixed split holds
modulo 63 but fails over the integers and the original size is
less than 68, the first discrepancy requires at least 12 bits and
$M\ge221130$. This conditional estimate does not replace the
[unconditional lower bound of twelve](../cancellation/).

The unrestricted classification and switch inequality remain open
in this work. These partial results do not decide P versus NP.

## Checks and publication record

For the four-by-six classification, follow the full sequence below. The last step of integer recovery also uses the mathematical argument in [lift4.md](lift4.md).

~~~sh
g++ -std=c++17 -O3 -pthread red.cpp -o red
./red 6 > red-run.txt
python -B red.py red-run.txt
g++ -std=c++17 -O3 -pthread mixed7.cpp -o mixed7
./mixed7 8 > mixed-run.txt
python -B mixed7.py mixed-run.txt
g++ -std=c++17 -O3 -pthread fiveblue.cpp -o fiveblue
./fiveblue 8
python -B lift4.py
~~~

The remaining instructions cover earlier results.

Run the following with Python 3.10 or later and a C++17 compiler.
The C++ program accepts a worker count and defaults to one worker.
Output order may vary. Compare numerical rows after sorting by
majority count and rank. The individual proofs specify all tests
and counts.

~~~sh
python -B lift4.py
python -B six.py
g++ -std=c++17 -O3 -pthread nine.cpp -o nine
./nine 8
~~~

The [three informal findings](findings.json) give the exact OpenGoat
messages about the exponent bounds, the triple test and the modular
nine-bit classification with lifting. Each entry was read back from
its public task page and checked against the submitted text. The
finite reduction and extra six-coordinate test are detailed here.
Public visibility does not certify the mathematics.
