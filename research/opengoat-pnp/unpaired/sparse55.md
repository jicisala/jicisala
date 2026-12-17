# Triple parity with sparse errors for two quintics modulo 63

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed the proof and finite check. This note has not
undergone peer review or Lean verification.

Let $|X|=10$ and let $0\le h(S)\le |S|$ be integral. Suppose the
multilinear membership degrees of $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$ are at most five modulo 63. Let $A$ consist of
the red coordinates with singleton exponent one, and let
$s(S)=|S\cap A|$. Other bits are blue.

Assume $h(T)\equiv s(T)\pmod2$ for every triple. An error is a
triple for which $h(T)\ne s(T)$, so its exponent must equal
$s(T)\mathbin{\mathrm{xor}}2$. A mixed triple contains both colors.

**Theorem.** If there are at most five errors in all, or at most
one mixed error with any number of errors on the monochromatic triples,
then $|A|=5$ and $h(S)\equiv s(S)\pmod6$ throughout the cube.
No condition is imposed on pairs. It remains open here whether
triple parity alone determines the table modulo six.

## Pair graph and singleton conditions

The [triple sum argument](star55.md#counting-pure-triples) shows
that $|A|=5$. Use the symmetric quartics $P=F+F^c$, $Q=G+G^c$,
where $c$ denotes complementation of the input. Let $D(S)$ denote
the pair of discrepancies from their standard values
$H(s(S)),H(|S|-s(S))$, where $H(i)=2^i+2^{5-i}$.

Join two points if their pair exponent is one. At a vertex $v$,
write $d_v$ for its number of neighbors of the same color, $c_v$
for its number of missing neighbors of the other color, $w_v$ for
its number of wrong same-color pairs and $z_v$ for its number of
mixed pairs with exponent two. As in the [exact-triples proof](exact3.md),
the singleton neighbor condition gives $c_v\equiv d_v\pmod3$.
The sum of pair discrepancies through $v$ equals
$$
  L_v=(-a_vw_v-9c_v+27z_v,\ -b_vw_v+18c_v-27z_v),
$$
where $(a_v,b_v)$ is $(9,27)$ on reds and $(27,9)$ on blues.

For a triple with $i$ reds and $o$ edges, let $r=o$ for even $i$
and $r=3-o$ otherwise. At either permitted exponent $x$, the
complementary exponent is $y=(x+5-2r)\bmod6$ by
[reflection](../frontier/balanced.md#reflection). Thus
$$
 D(T)=(2^x+2^y-H(i),\ 2^{3-x}+2^{7-y}-H(3-i))\pmod{63}.
$$
If $M_v$ is the sum of the triple discrepancies through $v$ and
$M$ is their sum over all triples, the same singleton incidence
calculation as in [the earlier proof](exact3.md#recovering-the-counts)
gives
$$
                     L_v=2(M_v+M)\pmod7.
$$
In particular, the pair graph and error set force all $w_v,z_v$.
Indeed the determinant of the two coefficients in $L_v$ is
$27(a_v+b_v)=27\cdot36$, a unit modulo seven. The bounds
$d_v\le w_v\le4$ and $0\le z_v\le c_v\le5$ allow at most
one lift of each residue.

Check that the two color classes have the same sum of $z_v$.
Also require a graph of wrong pairs on each color extending its
known edges and realizing degrees $w_v$, and a subset of missing
mixed edges with degrees $z_v$. The first test examines all
$2^{10}$ graphs. For the second, choose the neighbors in each red
row from its missing blue neighbors and track remaining column sums.

## Quartets at a monochromatic triple

Let $B=X\setminus A$. Try each possible graph of wrong pairs on
$B$. Each such pair has discrepancy $(-27,-9)$ regardless of its
exponent, so all discrepancies through size three within $B$ are
known. Label each quartet in $B$ by its exponent $u_j$ at
$B\setminus\{j\}$.

For every quartet $K$ with $i$ reds and exponent $x$, triple parity
gives $r=i$ if $x\equiv i\pmod2$ and $r=4-i$ otherwise. Put
$y=(x+5-2r)\bmod6$. Then
$$
 D(K)=(2^x+2^y-H(i),\ 2^{4-x}+2^{6-y}-H(4-i))\pmod{63}.
$$
This holds also on the mixed quartets.

For $T\subset B$ a triple, the quartic coefficients satisfy
$2c_T+\sum_{K\supset T,\ |K|=4}c_K=0$ by complement symmetry.
Expand the coefficients in raw discrepancies to obtain
$$
 \sum_{K\supset T,\ |K|=4} D(K)
 =5D(T)+\sum_{|T'|=3,\ |T'\cap T|=2}D(T')
   -3\sum_{J\subset T,\ |J|=2}D(J)-\sum_{v\in T} L_v
                       \pmod{63}.
$$
Indeed the seven quartets count $T$ seven times and every adjacent
triple once. Each internal pair occurs seven times and each pair
meeting $T$ once occurs once. Substituting the triple coefficient and
using $\sum_{v\in T}L_v$ gives the displayed weights.

Write $B\setminus T=\{j,k\}$. The left side includes the two
pure quartets with labels $u_j,u_k$ and five mixed quartets with
one red. Try all five remaining labels independently from zero to
four. If $a$ of the mixed labels are even and $b$ of the two pure
labels are odd, then the number of parity-changing flips at $T$
is $r(T)+5-a+b$. Thus also require
$$
                        b-a\equiv-r(T)\pmod3.
$$
This gives a list of possible ordered pairs $(u_j,u_k)$ for each
of the ten choices of $T$. The five mixed labels are used only for
that test. Allowing them to vary independently cannot exclude a
true solution.

Finally try all $5^5$ choices of $u$ and all $b_0=h(B)$ from zero
to five. If $o$ labels are odd, put $r=o$ for even $b_0$ and
$r=5-o$ otherwise. Reflection predicts $y=(b_0+5-2r)\bmod6$ at $A$.
Compute $D(B)=(2^{b_0}+2^y-33,2^{5-b_0}+2^{5-y}-33)$. Require
$$
 D(B)=\sum_{K\subset B,\ |K|=4}D(K)
      -\sum_{T\subset B,\ |T|=3}D(T)
      +\sum_{J\subset B,\ |J|=2}D(J)\pmod{63},
$$
which is the vanishing fifth coefficient. Retain the pair
$(b_0,5-y)$ whenever all ten label tests and this equation pass.

Exchange the two factors and repeat the same calculation with the
colors reversed, which interchanges $P,Q$ and replaces each $z_v$
by $c_v-z_v$. In the exchanged calculation the error set is unchanged
and the two recorded exponents appear in reverse order. Thus the
first list must intersect the reversal of the second.

## Enumeration

The [checker](sparse55.cpp) follows the pair graph construction
of [exact3](exact3.md#enumeration-and-conclusion), using the same
least graph encoding under relabeling within a color and the same
ordering of the two graphs under exchange. Both error bounds are
invariant under these operations. Additionally retain only the
lexicographically least sequence of five mixed missing-edge masks
under the product of the two graph automorphism groups. This leaves
32,534 pair graphs. We enumerate triple errors **after** this reduction,
without imposing any symmetry on them.

Use the group $(\mathbb Z/7)^2$ with its 49 elements coded by $7p+q$.
For each fixed graph start with the exact triples to compute all
$2(M_v+M)$. Changing a triple $T$ to its other permitted exponent
adds the vector
$$
         (1+\mathbf1_{v\in T})\cdot 2\,\Delta D(T)
$$
at each vertex $v$. Precompute all changes that lead to admissible
values of $w_v,z_v$.

1. For up to five errors, list the chosen triples in decreasing
   index order, padding the beginning to length five with the
   dummy index 120 representing no change. For each prefix of
   length four, intersect ten sets of allowed last indices, one
   per vertex, with the indices below the final prefix entry.
   Each nonempty error set of size at most five is thus covered.
   The no-error case follows from [exact3](exact3.md).
2. For at most one mixed error, choose none or one of the 100
   mixed triples. Enumerate the $2^{10}$ error sets on each color
   separately. For each such choice the contribution from errors
   on the other color is common to its five vertices, since none
   of them lies in any of those triples. Record the subset of the 49
   possible common vectors compatible with the five vertex tests.
   Combine any two choices for which both common vectors lie in
   their respective allowed sets. This includes every compatible
   combination among the $2^{20}$ pure error sets.

## Four residual records

The C++ test leaves three records with five errors each in the first
search and one with eight pure errors in the second. Each record
gives the two graph codes, five missing-edge masks, the error triples
as ten-bit masks, and the forced $w_v,z_v$ in vertex order. Low bits
0 through 4 are red and high bits 5 through 9 are blue.

For the remaining [Python test](sparse55.py) use the
[six-point restriction](star55.md#a-six-bit-restriction) with one
red $v$ and the five blues. We spell out the changes for arbitrary
pairs and triple errors. Write $F_j,G_j,P_j,Q_j$ for **sums of raw
discrepancies** at size $j$ in this restriction, including the
discrepancies from $2^s,2^{|S|-s}$ for the two factors. Write
$L=\sum_{i\in B}w_i/2$, $e$ for the number of graph edges within
$B$, and $c=c_v,z=z_v$. Of the $L$ incorrect blue pairs, $e$ have
exponent one and the others have exponent two. Of the $c$ incorrect
mixed pairs, $z$ have exponent two and the others have exponent zero.
Consequently
$$
\begin{aligned}
 F_2&=e+3(L-e)-c+3z,& G_2&=-2e-3(L-e)+2c-3z,\\
 P_2&=-27L-9c+27z,& Q_2&=-9L+18c-27z.
\end{aligned}
$$
All triple sums are fixed by the graph and the error set.

Start afresh with every labeled $(u,b_0)$ passing the pure five-set
equation and reflection, without using the other quartic tests.
Keep this same choice for every $v$. For each red $v$ use labels
$w_{ij}$ on the ten quartets omitting blue points $i,j$, and
$a_i$ on the five-sets omitting $i$. For the full six-set, let
$x,y$ be its exponent modulo six and that of its four-red complement.
Impose reflection in both directions. Degree-five and degree-four
interpolation give the following necessary equations modulo 63,
since discrepancies through singletons vanish.
$$
\begin{aligned}
 2^x&=2+F_5-F_4+F_3-F_2,\\
 2^{6-x}&=32+G_5-G_4+G_3-G_2,\\
 2^x+2^y&=18+P_4-2P_3+3P_2,\\
 2^{6-x}+2^{4-y}&=33+Q_4-2Q_3+3Q_2.
\end{aligned}
$$
For example, to see the quartic multipliers, sum the vanishing
fifth coefficients on the six five-sets to obtain
$P_5=2P_4-3P_3+4P_2$, then substitute this into the vanishing
sixth coefficient. The same calculation applies to $Q$.

These equations depend only on the multisets of the labels, so
enumerate all multisets $w$ of ten exponents from zero through four
and use [the earlier lookup](star55.py) for all permissible
multisets $a$ of five exponents from zero through five.

At each blue point $i$, the five-set omitting $i$ has quartet
labels $u_i$ and the four incident edge labels $w_{ij}$. Test
reflection and the two five-set equations, with standard value
18 in each and discrepancy equal to the quartet sum minus the
triple sum plus the pair sum within this five-set. For the pair
sum replace $L$ by $L-w_i$, $c$ by $c'=c-\mathbf1_{vi\text{ missing}}$
and try every $0\le z'\le c'$ with $0\le z-z'\le c-c'$.
Try all ways of assigning the five $a_i$ from their multiset and
all corresponding multisets of four incident edge labels. Together
these must consume each entry of $w$ twice. This is necessary even
without checking that opposite ends assign each edge the same label.

No record passes all five choices of $v$. Thus in both searches
there are no errors. The [exact-triples result](exact3.md)
now gives the theorem.

## Reproduction

Use a C++17 compiler and Python 3.10 or later with
[star55.py](star55.py) in the same directory.

```sh
c++ -O3 -std=c++17 sparse55.cpp -o sparse55
./sparse55 > counts.txt
python -B sparse55.py counts.txt
```

Alternatively run four copies with respective arguments 0, 1, 2
and 3, writing separate text files. Pass all four files to the
Python checker. The workers partition the outer loop of graph pairs
by its index modulo four.

The Python output starts with 32,534 graphs. Rows 1 through 5 give the
first search by error count. Row 6 gives the second search, with
the no-error case omitted. The two searches may overlap. Columns
after the row index count surviving graph and error-set choices
after the vertex bounds, equality of $z$ sums, realization of
both pure degree sequences, realization of the mixed degrees,
the blue quartet test, also the red quartet test, and compatibility
of the two five-set exponents.

```text
graphs 32534
1 98 0 0 0 0 0 0
2 2111 63 0 0 0 0 0
3 28549 1753 96 59 0 0 0
4 449976 38240 1444 532 8 0 0
5 7456576 626428 18185 5769 453 76 3
6 5713896 435854 11390 4376 446 27 1
5 [422, 12, 0, 0, 0, 0]
5 [422, 12, 0, 0, 0, 0]
5 [260, 6, 0, 0, 0, 0]
8 [400, 0, 0, 0, 0, 0]
```

For each residual record the last four lines of the output give
the number of errors, the number of initial labeled choices
$(u,b_0)$ and the number remaining after each of the five reds.
