# At most four doubled singletons for a quartic factor modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Suppose $|X|=4+b$ and $h(S)$ is integral in $[0,|S|]$ on all subsets.
Let $F(S)=2^{h(S)}$ and $G(S)=2^{|S|-h(S)}$ have multilinear membership
degrees at most four and $b$, respectively, modulo 63. Call $i$ doubled
when $h(\{i\})=1$.

**Theorem.** The number of doubled singletons is one or four for every
$b$. In particular this excludes both seven and ten doubled singletons
when the caps are four and six. It does not by itself classify the
tables with one or four doubled singletons.

## Local tests

We use the [full-cube reflection identity](finite.md#2-coordinates-inessential-modulo-seven).
The number of doubled singletons is one modulo three by the neighbor
identity at the empty set. It suffices to rule out seven doubled
singletons anywhere in the cube. Suppose we have chosen seven.
All restrictions below set the other coordinates to zero, and all
complements still refer to $X$.

At a subset $S$ of the seven bits write $m=|S|$, $x=h(S)\bmod 6$
and $o$ for the number of odd exponents at its immediate predecessors.
Set $r=o$ for even $x$ and $r=m-o$ for odd $x$. Reflection gives
$$
y=h(X\setminus S)\bmod6=(x+4-2r)\bmod6.
$$
The raw values for the two main tests are
$$
F(S)=2^x\pmod{63},\qquad
R(S)=\frac{2^x-2^y}{3}\pmod{21}.
$$
The division is over integers since $x,y$ have the same parity.
The difference $F(S)-F(X\setminus S)$ has degree at most three
modulo 63 by cancellation of its quartic terms. Hence $R$ has degree
at most three modulo 21. The degree of $F$ is at most four modulo 63.
These two tests use no upper bound on $y$ beyond the choice of residue.

For any such table $H$, write $H_j$ for the sum of its raw values on
$j$-subsets of the mask being tested. The degree bounds give the
following predictions by inclusion-exclusion.

| Mask size | Predicted $R$ modulo 21 | Predicted $F$ modulo 63 |
| ---: | --- | --- |
| 4 | $R_3-R_2+R_1-R_0$ | unrestricted |
| 5 | $R_3-2R_2+3R_1-4R_0$ | $F_4-F_3+F_2-F_1+F_0$ |
| 6 | $R_3-3R_2+6R_1-10R_0$ | $F_4-2F_3+3F_2-4F_1+5F_0$ |

Indeed the coefficient multiplying $H_j$ for degree cap $d<m$ is
$\sum_{i=j}^d(-1)^{i-j}\binom{m-j}{i-j}$. Here $R$ is $-5$ at the
empty set and $-2$ at each singleton, and $F$ is one and two there.
At sizes five and six the $F$ prediction determines $x$ uniquely
if it is one of $1,2,4,8,16,32$, and rejects the mask otherwise.

For comparison the checker separately flags the restrictions passing
two additional tests specific to $b=6$. Require $y\le10-m$ and apply
the degree-five test to
$$
T(S)=G(S)-G(X\setminus S)
    =2^{m-x}-2^{(10-m-y)\bmod6}\pmod{63}.
$$
The degree-six terms cancel. The only new coefficient to check is
$T$ at the full six-set minus $(T_5-T_4+T_3-T_2+T_1-T_0)$.
These flags do not remove any restriction from the general search.

## Four anchor bits

The [C++17 enumerator](red.cpp) uses bit masks in increasing order.
On four bits with weights $1,2,4,8$ record the six pair exponents
in mask order $3,5,6,9,10,12$ as a base-three numeral, most significant
first. Multiply it by 256 and add the base-four numeral of the four
triple exponents in mask order $7,11,13,14$, again most significant
first. Let $L$ be the least such code over the 24 permutations of
the four bits. Define the rank of the four-set as $5L+x$, where
$x$ is the exponent of the four-set itself.

Among all four-sets of the proposed seven bits choose one of least rank.
Place it first, permuted to realize its least code. The routine
`init` tries all $3^6 4^4$ codes, records the allowed fourth exponents
from the first test in the table, and retains each least code with
each allowed fourth exponent as a possible anchor. Every other
four-set encountered must have rank at least that of the anchor.

At each anchor, `grow` adds a fifth doubled singleton by filling masks
17 through 31, starting with exponent one at mask 16. At sizes two
and three it tries the entire range $0,\ldots,m$. At sizes four and
five it uses the table and the rank condition. A vertex label is the
resulting block of 16 exponents on masks 16 through 31.

Try each unordered pair of vertex labels, **including repeats**. Copy
their blocks to masks 16 through 31 and 32 through 47. Swapping the two
outside bits only interchanges their vertex labels. The final block on
masks 48 through 63 is unchanged. It is filled as follows.

1. Try the exponent on the outside pair at mask 48 and the three
   triple exponents at masks 49, 50 and 52. Check all three mixed
   four-sets at masks 51, 53 and 54. Try every allowed combination of
   their exponents. Check the five-set at mask 55.
2. Add the remaining triple at 56. Check the remaining four-sets
   at 57, 58 and 60 and the five-sets at 59, 61 and 62. The last
   four-set can be postponed until mask 59 has passed, since 60 is
   not a subset of 59. Check the six-set at 63.

For the first step, `gates` tabulates possible pairs of mixed triple
exponents. On an anchor pair $i,j$ and two outside bits $u,v$ the key
consists of the exponents on $ij$, $uv$, and two triples of entries
$(iu,ju,iju)$ and $(iv,jv,ijv)$. The remaining two entries of the
four-set code are the exponents on $iuv,juv$. The gate admits them
precisely when some fourth exponent passes the $R$ test. Intersecting
two gate rows for the third mixed triple thus retains every possibility.
The subsequent loops check the rank as well. The routines `prep` and
`pairs` split the size-five prediction at mask 55 into contributions
from anchor bits, each outside bit separately, and terms involving
both. The routine `five` uses the same prediction directly elsewhere.
All raw values have magnitude at most 64. The signed sums above and
the code indices fit in 32 bits. The program uses 64-bit visit counts
and adds 630 before reducing signed $F$ predictions modulo 63, more
than the largest possible negative contribution in either row.

## Why a graph suffices

For each fixed anchor make an undirected graph whose vertices are
the fifth-bit labels occurring on accepted six-sets. Each accepted
six-set supplies an edge between its two labels. Loops are allowed.
The [Python checker](red.py) recomputes the degree tests at every
emitted six-set by direct subtraction of coefficients on strict
submasks, and constructs the graphs.

A putative seven-set would give three labels outside its common
minimum-rank anchor. Every pair would occur in one of the enumerated
six-sets with that same anchor. Thus all three edges must be present.
This includes repeated labels, in which case the corresponding loop
is required. The checker intersects the two neighborhoods for each
edge, allowing equality of labels, and considers labels in
nondecreasing order. No triangle survives the extra $b=6$ tests.

For the general test, retain on each edge the possible 16-entry
blocks on masks 48 through 63. For three mutually adjacent labels
$u,v,w$ choose any of these blocks for each of the three edges,
independently even if some labels repeat. Place the three outside
bits at weights 16, 32 and 64. The anchor, the three vertex labels
and the three chosen edge blocks together supply masks 0 through
111, in block order
$$
\text{anchor},\quad u,\quad v,\quad uv,\quad w,\quad uw,\quad vw.
$$
The only missing masks, 112 through 127, contain all three outside
bits. Fill them in increasing order, trying every $x$ from zero to
$\min(5,m)$. Check the original $F$ and $R$ caps by direct coefficient
subtraction throughout, equivalently using $3R$ modulo 63. The eight
triangles give eight choices of edge blocks in total. None extends
to all 128 masks.

## Reproduction

~~~sh
g++ -std=c++17 -O3 -pthread red.cpp -o red
./red 6 > red.txt
python -B red.py red.txt
~~~

Use Python 3.10 or later. The optional argument to the C++ program is
the number of workers. Output lines may be interleaved in different
orders. The [reference output](red.txt) is sorted. The first phase
has the following counts, before the optional $b=6$ flags.

| Anchor choices | Fifth-bit labels | Unordered pairs | Passed mask 55 |
| ---: | ---: | ---: | ---: |
| 6,154 | 1,705,585 | 612,172,397 | 941,752,892 |

The last column counts assignments of additional exponents and may
exceed the number of pairs. The graph counts are as follows.

| Conditions | Six-set leaves | Anchors with leaves | Vertices across graphs | Triangles |
| --- | ---: | ---: | ---: | ---: |
| With the extra $b=6$ tests | 71 | 33 | 128 | 0 |
| General | 1,402 | 238 | 1,881 | 8 |

The failed extensions in the general row exclude every choice of seven doubled singletons.
Together with the singleton congruence this proves the theorem.
