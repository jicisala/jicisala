# A uniform test on triples and quartets

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $|X|=5+b$, $b\ge5$. Suppose that $h(S)$ is an integer between $0$ and $|S|$ and the multilinear degrees in the membership bits of
$$
 F(S)=2^{h(S)},\qquad G(S)=2^{|S|-h(S)}
$$
are at most $5,b$. Use $A=\{i:h(\{i\})=1\}$, $p=|A|$ and call these $p$ vertices red. Write $F^c(S)=F(X\setminus S)$.

**Theorem.** Suppose $h(S)\equiv |S\cap A|\bmod 2$ on all triples and all four-sets. Then $p=5$ and $h(S)=|S\cap A|$ everywhere. The hypotheses leave the pairs and the five-sets unrestricted.

## Recovering the red count

Write $t=(-1)^h$ and $\chi_A(S)=(-1)^{|S\cap A|}$. Over $\mathbf F_3$, the identity $t=F=\chi_X G$ puts $t$ on Walsh level five. Its cube neighbor sum is therefore $(|X|-10)t$. Evaluating at the origin gives $p=5+3q$. Every level-five character has the same generating polynomial $(1-z)^5(1+z)^b$ for the sums on sets of each size, and the coefficients of the expansion of $t$ sum to $t(\varnothing)=1$. For $\chi_A$ the polynomial gains the factor
$$
 ((1-z)/(1+z))^{3q}=1+qz^3+O(z^6)
$$
modulo three. Triple agreement gives $q\equiv0\bmod3$, so $p=5$ or $p\ge14$.

The difference $t-\chi_A$ vanishes on pairs too. Its neighbor sum at a triple vanishes and its four-set values vanish. Thus the three pair differences on any triple sum to zero. For any two vertices $i,j$, subtract the equations obtained by adding either vertex to a fixed pair outside them. The differences of the two rows of pair values sum to zero on each outside pair, forcing all these row differences to vanish. Hence the pair differences are constant. With both colors present the only constant allowed by the signs is zero. If all vertices are red, the neighbor sum at a singleton gives $(p-1)$ times the constant equal to zero, with $p-1$ invertible.

Suppose $p\ge14$. On any seven reds, $t$ has degree at most five modulo three with all monomial coefficients through degree four equal to one, since $\chi_A$ on this face is $\prod(1+x_j)$ and the values agree through size four. For the full seven-set $S$,
$$
 \sum_{i\in S} t(S\setminus\{i\})
 =2t(S)+\sum_{j=0}^4(5-j)\binom7j
 =2t(S)+201\equiv2t(S).
$$
Indeed each degree-$j$ term survives $7-j$ deletions. Thus the number $d$ of sign-changing deletions satisfies $7-2d\equiv2\bmod3$. By [reflection](../general/README.md#1-proof-of-the-reflection-lemma), $F^c/F=2^{5-2d}=1$ modulo seven.

Now sum $F^c-F$ over all seven-sets of any thirteen reds. Each degree-$j$ monomial on these coordinates occurs $\binom{13-j}{7-j}$ times. For $j=0,\ldots,5$ the residues modulo seven are $1,0,0,0,0,0$. Consequently $F^c-F$ vanishes at the origin modulo seven. Yet reflection there gives $F^c/F=2^5=4$, impossible. This proves $p=5$.

## Two possible supports

Use the [cubic reduction](quintic.md), including its [finite checker](quintic.cpp). An active input means that its parity is incorrect. All subsequent computations until the lifting step are modulo seven. For a fixed set $R$ of selected reds put $F_R(Y)=F(R\cup Y)$ with $Y$ a set of blues, and write
$$
 D_R(Y)=F^c(R\cup Y)-2^{5-2|R|} F_R(Y).
$$
The reduction proves that $F$ has blue degree at most three, $D_\varnothing=D_{\{i\}}=0$, and each $D_{ij}$ for a red pair is homogeneous cubic. Here and below omit braces around a list of reds. Such a cubic takes values in $\{0\}\cup U$ with $U=\{1,2,4\}$. It equals $2F_{ij}$ on active inputs and zero elsewhere.

If there is any active input, one red $z$ is distinguished. Write $K=A\setminus\{z\}$. All six pairs inside $K$ have the same support of nonzero blue triples. The other four pairs have empty support. The common support must be one of the following.

* **A.** All six triples through a center among five specified blues.
* **B.** All eighteen mixed triples on two blocks of three specified blues.

At a fixed pair in $K$, activity equals the number of contained support triples modulo three. All additional blue coordinates are irrelevant to this count. We will exclude both cases.

## Relations between coefficients

For a blue triple $T$, its coefficient in $F$ as a polynomial in the red bits has the form
$$
 L(x)=a+\sum_i b_i x_i+\sum_{i<j}c_{ij}x_i x_j.
$$
The corresponding coefficient in $F^c$ is $-L(1-x)$ since the blue degree is at most three. Write $L(i)$ and $L(ij)$ for evaluations with just those red bits selected. The identities at zero and one red give
$$
 L(1,\ldots,1)=-4a,\qquad L(1-\mathbf e_i)=-L(i).
$$
Subtracting them gives $\sum_{j\ne i}c_{ij}=4a$ for every $i$. Summing gives $\sum_{i<j}c_{ij}=3a$, so $\sum_i b_i=-a$.

Write $\lambda_{ij}=D_{ij}(T)$, the blue cubic coefficient on $T$. Expanding the two-red expression gives
$$
 \lambda_{ij}=3a-b_i-b_j-3c_{ij}.
$$
Summing over all edges and then over those incident to a vertex gives
$$
 \sum_{i<j}\lambda_{ij}=4a,\qquad
 \sum_{j\ne i}\lambda_{ij}=4a-3L(i),\qquad
 L(i)/2=-\sum_{j<k,\ j,k\ne i}\lambda_{jk}.
$$
The last identity uses $6=-1$ in this field. If $i\in K$ the last sum involves just the triangle in $K$ avoiding $i$. For a triple outside the support all labels vanish and all coefficients above are zero.

## The triangle calculation

The [checker](lifting.py) lists label vectors for a single edge of $K$ on the specified blues. Assign $1,2,4$ in increasing mask order of the support triples. Each subset must have label sum zero if its triple count is zero modulo three, and in $U$ otherwise. Check a subset as soon as its last triple is labeled.

For each triangle take the negative sum of three such vectors with repetition. This must be the cubic coefficient vector of $F_i/2$. On zero or one blue that function is one, since mixed pairs have odd exponent. On two or three blues it is one or four by the integer bounds and the assumed parity through size four. Thus each cubic coefficient equals $3(v-\sum u_P)$ with $v$ and the three pair indicators $u_P$ in $\{0,1\}$. Possible residues are $0,1,3,4,5$. Enumerate the binary pair indicators, check the triple values including zeros of the coefficient vector off the support, and require values in $U$ everywhere else on the specified blues.

| Blues | Single-edge vectors | Distinct triangle sums | After residue test | After value tests |
|---:|---:|---:|---:|---:|
| 5 | 6 | 40 | 10 | 1 |
| 6 | 24 | 2317 | 37 | 1 |

Only the zero vector survives in either case. Hence every triangle sum vanishes. Each edge of $K$ occurs in two triangles, so the total label sum is zero. It follows that $a=b_i=0$ for all $i$, including $z$, and $L(ij)=2\lambda_{ij}$. These conclusions hold on all blues since triples outside the support were already handled.

Fix an edge $ij$ of $K$. The cubic terms cancel in
$$
 V=F_{ij}-2D_{ij}.
$$
This is a quadratic on the blue bits. Its values lie in $U$ because $V=F_{ij}$ on ordinary inputs and $V=2D_{ij}$ on active inputs. Its values at the empty input and singletons are in $\{1,4\}$.

## Case B

Label the two blocks $X_1,X_2$ with elements $x_i,y_j$ respectively, $1\le i,j\le3$. With $\lambda(T)$ denoting the labels for our fixed edge, form
$$
 A_{ij}=\lambda((X_1\setminus\{x_i\})\cup\{y_j\}),\qquad
 B_{ij}=\lambda(\{x_i\}\cup(X_2\setminus\{y_j\})).
$$
For each of the 24 label vectors we have $A\ne B$, each row and column a permutation of $1,2,4$. Their row and column sums therefore vanish.

On these inputs $V$ equals twice the corresponding label. In both evaluations the mixed quadratic coefficient for $x_i y_j$ enters with a minus sign when expressing the partial sum as a full sum minus the omitted term. The remaining terms each depend only on $i$ or only on $j$. Thus $2(A-B)$ has the form $u_i+v_j$. Its zero row and column sums force this matrix to vanish, since three is invertible. This contradicts $A\ne B$.

## Case A

With the center selected, the six pair values on the four remaining points are twice the six labels. Enumerate the two allowed constant values and $3^4$ choices of singleton values on this face. A quadratic is determined by its values through size two. To pass to the center-absent face, choose its constant and singleton values from $\{1,4\}$. The difference between faces is affine, so this determines the remaining pair values. Check both quadratic tables on every subset.

For each of the six label vectors there is exactly one table. Both faces of $V$ coincide, with constant four and all singleton values one. An extra blue bit changes this table by an affine function which vanishes whenever the center and exactly two leaves are selected, since there $V=2D_{ij}$ regardless of extra bits. Comparing leaf pairs makes all leaf coefficients equal. The possible changes are thus $j+\ell s$ without the center and $\ell(s-2)$ with it, for $s$ selected leaves. Of the 49 choices only $j=\ell=0$ retains values in $U$ everywhere. A term on two extra bits is also impossible because its coefficient is constant and the function is independent of the extra bits at any active input. Therefore $F_{ij}=V+2D_{ij}$ depends on the specified five blues alone.

The coefficient on the monomial of **all** blue bits in $G$ must be independent of the reds, by the bound $\deg G\le b$. On the edge $ij$ use $G=2^{2+|Y|}F_{ij}^2$ in the field. Each extra blue contributes the factor $1+x$, whose linear coefficient is one. On the five specified bits the checker evaluates the alternating sum and obtains four for every label vector.

At zero reds the cubic coefficients vanish. Thus $F_\varnothing=1+3\sum_P x_P$ for a selection of blue pairs $P$. Two selected pairs sharing an endpoint would give zero or three on the triple, incompatible with $U$. Two disjoint pairs would then give zero on their union. So there is at most one pair. With no pair $G=2^{|Y|}$ has full coefficient one. With a pair $P$, $F_\varnothing^2=1+x_P$, giving full coefficient $1+4=5$. Neither value is four, a contradiction.

## Lifting to equality

There are no active inputs left. The [five-active-coordinate theorem](../frontier/active5.md) gives $h(S)\equiv |S\cap A|\bmod6$ because the red side has five bits and the degree bounds hold modulo 63. Through size five this is exact equality. Both $F$ and $\prod_{i\in A}(1+x_i)$ have degree at most five and agree on those inputs, so they coincide everywhere. This proves the theorem.

Run the two independent stages of the finite calculation in this directory with a C++20 compiler and standard Python 3.10 or later.

~~~sh
g++ -O3 -std=c++20 quintic.cpp -o quintic
./quintic
python -B lifting.py
~~~
