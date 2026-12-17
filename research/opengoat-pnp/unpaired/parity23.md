# Parity on pairs and triples suffices for two quintic factors modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof and arithmetic checks. This research note has not undergone peer review or Lean verification.

Let $|X|=10$ and $0\le h(S)\le |S|$ be integral. Suppose the
multilinear membership degrees of $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$ are at most five modulo 63. Let $A$ consist of
the red coordinates with singleton exponent one, and let
$s(S)=|S\cap A|$. Call the remaining bits blue.

**Theorem.** If $h(S)\equiv s(S)\pmod2$ whenever $|S|=2$ or $3$,
then $|A|=5$ and $h(S)\equiv s(S)\pmod6$ for all inputs.

The [exact-pair result](star55.md) already proves this if $h=s$ on
pairs. We remove that requirement by restricting the possible degree
sequences of the errors, then comparing complementary inputs. We use
the notation and local tests from that proof. In particular
$P=F+F^c$, $Q=G+G^c$ and $\delta$ denotes discrepancy from the
standard split. Its triple-sum argument for $|A|=5$ uses only parity
on triples and still applies.

## 1. Incidences at singletons

A pair with a wrong exponent must be monochromatic. Let $R,L$ count
the wrong pairs of reds and blues, respectively. The two discrepancies
$(\delta P,\delta Q)$ on a wrong blue pair are $(-27,-9)$ modulo 63,
and on a wrong red pair they are $(-9,-27)$. This follows from
[reflection](../frontier/balanced.md#reflection), since every pair has
correct parity. For the same reason the raw triple discrepancies in
[the earlier table](star55.md#counting-pure-triples) are unchanged.
They need no longer equal the cubic coefficients.

For a symmetric quartic with coefficients $c_K$, fixing a bit $v$
and comparing the singleton and triple coefficients under complement
as in the earlier proof gives
$$
         6c_{\{v\}}+3\sum_{\substack{K\ni v\\ |K|=2}}c_K
                    +\sum_{\substack{K\ni v\\ |K|=3}}c_K=0.
$$
Indeed the singleton relation is $2c_{\{v\}}$ plus the sums at
sizes two, three and four. Multiply by three and subtract the
triple relations through $v$ to eliminate the fourth coefficients.

Apply this to $D=\delta P-\delta Q$. It vanishes through singletons.
The coefficient of a triple is its raw value minus the values on its
three pairs. In the sum over triples through $v$ a pair through $v$
is counted eight times and each other pair once. Thus
$$
 \sum_{\substack{T\ni v\\ |T|=3}}D(T)
   =4\sum_{\substack{J\ni v\\ |J|=2}}D(J)+\sum_{|J|=2}D(J)
                 \pmod{63}.
$$
For a blue $v$, let $l_v$ count wrong blue pairs through it and
$n_v$ count wrong blue triples through it. The mixed triples give
zero in $D$, and a wrong pure blue triple or pair gives $-18$.
A wrong red pair gives $18$. Consequently
$$
                      n_v\equiv4l_v+L-R\pmod7.
$$
The residue determines $n_v$ uniquely since $0\le n_v\le6$.

Write $n=\sum_v n_v/3$ for the number of wrong all-blue triples.
The vector $(l_v)$ must be the degrees of a simple graph on the
five blues. So must $(n-n_v)$, since omitting each wrong blue
triple leaves a pair. The analogous conditions hold on the red side.
The checker tries the sorted blue degree sequences of all simple
graphs on five vertices and retains only choices consistent with
these restrictions on both sides. They give 16 cases.

## 2. Correcting the six-bit tests

Fix one red and the five blues, with the same data as in
[the six-bit restriction](star55.md#a-six-bit-restriction). In addition
to the $m$ wrong mixed triples with this red, we must account for the
$L$ wrong pure blue pairs and $n$ wrong pure blue triples. Their
individual discrepancies are as follows, modulo 63.

| Error | $\delta F$ | $\delta G$ | $\delta P$ | $\delta Q$ |
| --- | ---: | ---: | ---: | ---: |
| Blue pair | 3 | $-3$ | $-27$ | $-9$ |
| Blue triple | 3 | $-6$ | $-27$ | $-9$ |

Here $u_i$ is the exponent on the four blues omitting $i$, and
$w_{ij}$ is the exponent on the red and the three blues omitting
$i,j$. Let $b_0$ be the exponent on the five blues, and $a_i$ the
one on the red and four blues omitting $i$. All four-set tests are
unchanged since the triple parities are correct. For clarity, the
tests at larger sizes use the following additions to the predictions
of the exact-pair proof.

* On the five blues add $27(n-L)$ to the prediction of $P$ and
  $9(n-L)$ to that of $Q$.
* On the five-set omitting $i$, add $27t_i$ and $9t_i$ to these
  predictions, where
  $t_i=(n-n_i)-(L-l_i)\pmod7$. These are in addition to the two terms
  $9d_i$ for the $d_i$ wrong mixed triples avoiding $i$.
* On the six-set add
  $$
       (3n-3L,\ -6n+3L,\ 54n-81L,\ 18n-27L)
  $$
  to the predictions for $F,G,P,Q$ respectively.

Indeed on five inputs quartic interpolation predicts the discrepancy
by summing its raw values at size four, subtracting those at size
three and adding those at size two. On six inputs the multipliers
at sizes three and two are $1,-1$ for degree five, and $-2,3$ for
degree four. Substituting the table gives the displayed corrections.

Use the same multiset search, the same incidence tests for the mixed
triples and four-sets, and the same checks at the complementary
all-red four-set. As before we sort $u$ and then sort $a$ within
equal entries of $u$. Try every permutation of the five values $t_i$
to account for the original ordering of the blue degree sequence.
A record counts a choice of initial case, four-set multisets $u,w$,
mixed triple count $m$, five-set data $b_0,a$ and assigned shifts $t$,
when some incident color rows and mixed graph degrees pass. The
result is 137 records.

## 3. Compatibility across the two colors

Group the records by $(R,L,u,b_0)$, with $u$ still sorted.
In each group collect the possible values of $4-y$ where $y$ is the
exponent on the four-red complement of the six-set. This is the
exponent there after exchanging the two factors. There are 31 groups.

The same lists apply after exchanging the factors, which sends
$h(S)$ to $|S|-h(S)$ and preserves the hypotheses. A true assignment
gives a second group $(L,R,v,c_0)$ in this reversed description.
Here $v$ records the exponents of the second factor on four reds
and $c_0$ its exponent on the five reds.

* Reflection from $b_0$ using the parities of $u$ must give $5-c_0$,
  and reflection from $c_0$ using $v$ must give $5-b_0$.
* Each entry of $v$ must occur among the collected values of the first
  group. Indeed the six-bit test applies to every choice of the single
  red, with the same data on the five blues. Apply the converse test
  for the entries of $u$ as well.

The sole surviving pair of groups has $R=L=0$ and all the entries of
$u,v,b_0,c_0$ zero. In particular all pair exponents are exact.
The [exact-pair theorem](star55.md) now proves the full assertion.

## Reproduction

Run **python -B parity23.py** beside [star55.py](star55.py) with
Python 3.10 or later. The [checker](parity23.py) prints one line per
initial case giving $R,L,n$ and the surviving local record count.
The final counts are `16 137 31` for cases, records and groups, followed
by the unique compatible pair.
