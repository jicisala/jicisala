# A stronger bound from small Walsh supports

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this additional argument. It has not undergone peer review or Lean verification. We use the notation and lemmas in [Recovery](recovery.md).

**Claim.** The lower bound $M\ge6$ for a nonstandard pair can be strengthened to $M\ge8$. The sign condition remains open in general.

It suffices to rule out $M=6,7$. No nonzero product $c_I d_I$ can be divisible by three, since then it would be divisible by nine and the positive and negative totals are both less than nine. Thus $\mathcal C=\{I:c_Id_I\ne0\}$ equals the support of the Walsh coefficients of $t=(-1)^h$ modulo three. The negative products must be three copies of $-2$ for $M=6$, or $-5,-2$ for $M=7$. Each positive product is $1,4$ or $7$. Since the total sum is one, $m=|\mathcal C|$ is four, seven or ten. If $m$ is seven or ten, some positive product is one.

## 1. Four frequencies

The repeated-difference property from [Section 4](recovery.md) forces the four frequencies $I_1,\ldots,I_4$ to form an affine plane over $\mathbb F_2$. Indeed a second pair giving the same nonzero difference must be disjoint from the first. Multiplying $t$ by any one of the four characters therefore gives an exact sign function of two independent parities. The original real coefficients of $t$ are supported on the plane and are multiples of $1/2$. All four are nonzero. Parseval forces absolute value $1/2$ for each, and $t(\varnothing)=1$ gives three positive coefficients and one negative. Label the negative one by $I_1$.

A coordinate's column of memberships among the four sets has even weight. Columns with two ones occur in complementary pairs with equal multiplicities. To see this, subtract half the all-ones vector from each weight-two column. The three possible opposite pairs of resulting vectors lie on three mutually orthogonal lines. Their total is zero because the four sets have equal cardinalities, after removing columns of weight zero or four. At least two of these lines occur since the four rows are distinct.

Choose coordinates $i,j$ on different lines, both with a one in row one. Let $i',j'$ have the complementary columns. Then $t(\{i\})=t(\{j\})=1$ and $t(\{i'\})=t(\{j'\})=-1$, by the four real coefficients. Put $S=\{i,j\}$ and $T=\{i',j'\}$. Each of the four characters takes the same value on $S$ as on $T$. The negative character values occur at the two distinct positive-coefficient rows where the weight-two columns differ. Thus $t(S)=t(T)=-1$ and $F(S)=F(T)=2$. The number $r$ of sign-changing deletions is two on $S$ and zero on $T$.

Let $P$ project onto levels below $a$. Since $t$ is exactly supported on level $a$, $PF=P(F+H)\equiv-3P(kt)\pmod9$. At any level-$a$ index outside the four, at least one of $c_I,d_I$ vanishes and $c_I+d_I\equiv2\widehat t(I)=0\pmod9$. Both coefficients vanish modulo nine. Hence $F+3P(kt)$ modulo nine depends only on the four characters. But the downward-shift calculation of the [reflection lemma](README.md) gives

$$
2P(kt)\equiv t(2r-a)\pmod3.
$$

This differs on $S,T$ despite their identical four characters and identical $F$, a contradiction.

## 2. Seven frequencies

As shown in [Recovery](recovery.md), affine dimension is at most three for seven frequencies. All real coefficients are multiples of $1/4$. A product equal to one would force a Walsh coefficient of absolute value one by the congruence modulo nine, again impossible.

## 3. Ten frequencies

First we bound the affine dimension by four. Suppose that six affinely independent points occur. Identify their affine span with the odd-weight vectors in $\mathbb F_2^6$ by sending the six points to singletons. All pair comparisons below use differences, so this affine identification preserves the equalities in question.

The fifteen edges between the six singletons give fifteen distinct differences. Each must be represented again. An extra point gives at most three matches via pairing with singletons, attained exactly for a triple in this span. A point outside the span gives none, and a five-set gives none. Pairs among the four extra points give at most six more matches. Thus at least three extras must be triples. If only three are triples, all nine matches from these triples and all six extra-pair matches must be distinct. Yet two triples giving an edge difference share a pair, so their matches with the singletons overlap. Hence all four extras are triples.

Write $m_e$ for the number of triples containing edge $e$. Counting the distinct edges reached by pairing triples with singletons gives $12-\sum_{m_e>0}(m_e-1)$. Two triples give an edge difference exactly when they share an edge, so at most $\sum_e\binom{m_e}{2}$ more distinct edges occur. Covering fifteen edges requires

$$
\sum_{m_e>0}\left(\binom{m_e}{2}-(m_e-1)\right)\ge3.
$$

At most one edge has multiplicity at least three. Otherwise two distinct triples would share two edges. It follows that one edge belongs to all four triples.

In that case the ten points form five pairs under translation by the common edge. Modulo that translation the five representatives can be taken as one endpoint of the common edge and the four singletons outside it. Their ten pairwise differences are distinct in the quotient. Thus between any two translation pairs each cross difference has exactly two representations as an unordered pair. Write the nonzero residues $\widehat t(I)\pmod3$ as signs. The vanishing at a cross difference of the Walsh transform of $t^2=1$ forces the products of the two signs within the respective translation pairs to be opposite. Five such products cannot be pairwise opposite. This proves the dimension bound.

The dimension is therefore exactly four, as the support has ten elements. Up to one character the function $t$ is a sign on four independent parities. Its sixteen coefficients, including any zeros in that affine space, are $q_I/8$ for integers $q_I$ of the same parity. Indeed changing a character reverses eight signs in a sum of sixteen, so the sum changes by a multiple of four. Parseval gives $\sum q_I^2=64$.

A product equal to one forces $\widehat t(I)\equiv\pm1\pmod9$. Hence $q_I=\pm8$ or $\pm1$ since $|q_I|\le8$. The first option would make $t$ a single character. Thus all numerators are odd, including the six divisible by three outside the modular support. It follows that $64\ge 6\cdot9+10=64$ with equality. All ten support numerators must be $\pm1$. At a product of $-2$, however, the integer coefficients sum to $\pm1$, whereas $2\widehat t(I)=\pm1/4$ is neither residue modulo nine. This last contradiction proves the claim.
