# Omitting every monochromatic triple in the parity test

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed this computer-assisted proof and its checker. This note has not undergone peer review or Lean verification.

Use the [modular quintic setting on ten coordinates](parity23.md). Assume that there are five red and five blue points, with $s(S)$ the red count of an input. Suppose that the exponent $h$ agrees with $s$ **in parity** on every pair and every mixed triple. Then
$$
                   h(S)\equiv s(S)\pmod6
$$
on all inputs. No pure triple or larger input needs testing. Pair exponents can initially differ from their predictions by two.

## 1. Reduction to nineteen cases

The neighbor sum of $(-1)^h$ is zero modulo three by [reflection](../frontier/balanced.md#reflection). At any pure pair, the two singleton and five mixed triple neighbors are correct in parity. Thus the remaining three neighbors are all correct in parity or all wrong. Connecting triples by one-point exchanges, each color has a single parity status on all ten pure triples. If both are correct, use the [pair and triple parity result](parity23.md). Otherwise exchange the factors and colors if necessary to make every pure blue triple odd. Write $D=1$ if the red triples also have incorrect parity and $D=0$ otherwise.

Let $R,L$ count incorrect pure red and blue pairs. For a blue $i$ let $l_i$ count incorrect blue pairs through it. Let $t_i$ count blue triples through it with exponent one. Then
$$
                         t_i=-(4l_i+L-R)\pmod7.               \tag{1}
$$
Indeed for the symmetric quartics $P=F+F^c,Q=G+G^c$ apply the [singleton incidence identity](parity23.md#1-incidences-at-singletons) to their difference after subtracting the standard values. The mixed triple contributions vanish since these pairs are exact and mixed triples have correct parity. The incorrect blue and red pairs give $-18$ and $18$ respectively. The six blue triples through $i$ each give $-42+18\mathbf1_{h=1}$ by reflection, with $6\cdot42$ a multiple of 63. This gives (1). If the pure triples have correct parity, the corresponding count of exponent-two triples through a blue is instead $4l_i+L-R$ modulo seven. Use that formula or (1) after exchange for red, according to $D$.

For each $R$ take all sorted degree sequences $(l_i)$ of simple graphs on five points, giving $L=\sum l_i/2$. Equation (1) uniquely fixes $0\le t_i\le6$. Require $(t_i)$ to be the numbers of edges **avoiding** each vertex in a simple graph. Its edges index the exponent-one triples by omitted pairs. Put $N=\sum t_i/3$. Thus on deleting $i$ there remain $L-l_i$ incorrect pairs and $N-t_i$ exponent-one triples. Also require an admissible sequence on the other color for the same totals of incorrect pairs. There are eleven cases with $D=0$ and eight with $D=1$.

## 2. A red extension

Take all five blues and one red. The ten mixed triples on these six points have exponent one or three. Let $m$ count those of exponent three. Every triple here is odd. In particular the four entries $F,G,P,Q$ at a quartet depend only on its exponent since all four predecessors are odd.

The [checker](mixedparity.py) uses the [six-set interpolation tests](slopes.md#4-all-ten-pure-blue-triples-odd). Denote the sum of raw values at rank $j$ by $Z_j$. For $m=0,\ldots,10$ use the following data through rank three.

* Pairs on the blues have $L$ twos, the others zero. All five mixed pairs have exponent one.
* Pure triples have $N$ ones and $10-N$ threes. Mixed triples have $10-m$ ones and $m$ threes.

Try all multisets of fifteen quartet exponents and of six five-set exponents, and the six-set residue $x$. Require
$$
\begin{aligned}
 Z_6 &= Z_5-Z_4+Z_3-Z_2+Z_1-Z_0 &&(Z=F,G),\\
 Z_6 &= Z_4-2Z_3+3Z_2-4Z_1+5Z_0 &&(Z=P,Q)
\end{aligned}
$$
modulo 63. Reflect $x$ using the five-set parities to get the exponent $y$ on the complementary four reds. Require $y\le4$, and reflect back using zero odd predecessors for $D=1$ or four for $D=0$. This excludes every case with $D=0$.

Label the six five-sets by the omitted points, starting with the red. In each row choose a remaining five-set exponent and a multiset of five incident quartet exponents. Require
$$
              Z_5=Z_4-Z_3+Z_2-Z_1+Z_0 \pmod{63}\qquad(Z=P,Q).
$$
The first row uses $L,N$ and no mixed inputs. For the row omitting blue $i$ use $L-l_i,N-t_i$ and try each possible number $d_i$ of exponent-three mixed triples avoiding $i$. These triples are indexed by their two blue points. Precompute the lists of counts avoiding each vertex for every graph of $m$ edges. Require every prefix of the chosen counts to have a completion on that list. This also forces $\sum d_i=3m$.

Each quartet labels an edge joining the two omitted points. Use each quartet digit twice per occurrence, then realize the six multisets together by trying each available common label at both ends of each successive edge of the complete graph on the six points. For adjacent equal pairs $(L-l_i,N-t_i)$ take the row data in nondecreasing order of $(d_i,\text{five-set exponent},\text{sorted incident labels})$. This preserves existence since these vertices can be exchanged in all the tests. The pure graphs are used only through the two counts at each vertex, and the mixed graph can be relabeled as well.

## 3. Comparing the two orientations

The following table gives the number of six-set multiset candidates before assigning rows and all possible $y$ after the necessary tests. A search for a given $y$ stops on its first witness.

| $R$ | $L$ | $N$ | Candidates | $y$ |
|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 519 | 2 |
| 2 | 2 | 4 | 541 | 0, 1, 4 |
| 3 | 3 | 6 | 560 | none |
| 4 | 10 | 10 | 503 | 0, 2 |
| 5 | 5 | 10 | 510 | 0 |
| 5 | 6 | 8 | 471 | 0, 2 |
| 6 | 5 | 0 | 499 | 0 |
| 10 | 4 | 4 | 511 | 0, 2 |

Both colors now have incorrect pure triple parity, so either orientation must be on this list. Match entries with $R,L$ interchanged. In the original orientation, any quartet exponent $u$ in the pure five-blue row must give $4-u$ in the other orientation's list of $y$. Indeed use the omitted blue as the single added point in that orientation. Require some pure five-blue row passing its interpolation test with every label allowed, and impose the reverse condition too. No pair of entries passes.

Run **python -B mixedparity.py** in this directory with [slopes.py](slopes.py) and Python 3.10 or newer. The columns are $D,R,L,N$, candidate count and the surviving list. The conclusion requires the stated singleton counts. In particular the three-neighbor argument does not apply to a color with eight points.
