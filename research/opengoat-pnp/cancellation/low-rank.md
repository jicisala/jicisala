# Classification at affine dimension at most three

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this argument. It has not undergone peer review or formal verification.

We retain the notation of [the distance theorem](distance.md). The common support $\mathcal C$ consists of the complementary top indices with nonzero product. Its affine hull is $W=A+V$ over $\mathbb F_2$.

**Theorem.** The pair is standard if $\dim V\le3$, regardless of the dimension of the original problem or the sizes of the products. It is also standard if $\dim V\le4$ and every member of $W$ has size $a$.

We use coordinates on $V$ and the corresponding dual labels $v_i$. Write $z(S)=\sum_{i\in S}v_i$ and $\alpha_i=\chi_A(\{i\})$. The table of signs is $t(S)=\chi_A(S)f(z(S))$, with $f(0)=1$. Write $r$ for the number of sign-changing deletions. The second distance theorem gives $E=h-r$ modulo three as a function of the label alone. In particular $E$ vanishes at zero and every singleton label. The origin $A$ for the affine coordinates may be changed inside $W$.

## 1. Paired coordinates

If all indices of $W$ have size $a$, then each nonzero label occurs equally often with each orientation $\alpha_i$. Indeed for $D\in V$ the equation

$$
 n-2|A+D|=\sum_i\alpha_i(-1)^{v_i(D)}
$$

is constant in $D$. Take its nonconstant Walsh coefficients. Conversely this balance forces constant weight.

Coordinates with label zero lie in all or none of the common indices, so [coordinate deletion](../general/recovery.md) removes them. This preserves all other top products with the constant position removed from their indices, by factoring off $1+x_i$ from the appropriate factor. The affine dimension and constant-weight hypothesis persist. Pair the remaining coordinates by equal label and opposite orientation. Thus $n=2m$, $a=b=m$, and every common frequency takes one member from each of the $m$ pairs.

Choose one coordinate from each of $l$ distinct pairs, for $l\le4$. Call these the singles. Reversing a choice toggles $t$ and also toggles $t$ at every deletion except the deletion of the reversed coordinate. Thus each corresponding contribution to $r$ can be toggled independently, while the label stays fixed. The difference $h-r$ has constant parity across these choices and is constant modulo three by the distance theorem. As $r$ runs through $0,\ldots,l$, translating this interval modulo six by that fixed residue must carry it into itself because $0\le h\le l$. A proper nonempty interval of this form admits only the zero translation. Therefore $h=r$ for all choices.

Let $p(S)=\sum_{i\in S}h(\{i\})$. Each pair has one doubled singleton and one undoubled singleton. We prove $h=p$ on singles of sizes up to four by induction. Suppose all smaller collections agree. If $t(S)=(-1)^{p(S)}$ we have $r=p$. Otherwise $r=l-p$. This latter case contradicts parity for even $l$. The only possible exception is $l=3$, with $h=3-p$ for all eight orientations of three fixed pairs.

### Ruling out the exceptional triple

For at most three fixed singles, adjoin any collection of other pairs, both members at a time. If $d$ whole pairs are added then the exponent increases by exactly $d$. To see this, the sign is multiplied by $(-1)^d$. Each whole pair contributes one to $r$, since its two possible deletions have opposite signs. The contributions from singles are unchanged. Thus the asserted value holds modulo six. For $d=1$ the size is at most five, so it holds exactly.

For a minimal failing collection of $d\ge2$ pairs, restrict $F/t=(-2)^h$ to the $d$ block indicators. The label is constant, so the degree statement after Theorem 1 of [the distance note](distance.md) makes the full coefficient zero modulo $3^d$. The predicted table $(-2)^{h(S)}\prod_{i=1}^d(1-3x_i)$ has the same property and agrees on all proper subsets. Hence the exponent difference at the full set is divisible by $2\cdot3^{d-1}$, using parity and the order of two modulo $3^d$. Its absolute value is at most $3+d<2\cdot3^{d-1}$, a contradiction.

Now suppose an exceptional triple exists. Subtract the standard table $2^p$ from $F$. Retain both coordinates in each of those three pairs, and in each other pair identify its two inputs as one variable and multilinearize. The resulting polynomial has degree at most $m$. Extract the coefficient of the product of the $m-3$ identified variables. The remaining polynomial has degree at most three. It vanishes unless each of the three pairs has exactly one input present, by the whole-pair result for at most two singles. On the eight single orientations its value is $2^{3-p}-2^p$, since the coefficient of the full product in $\prod(1+x_i)$ is one.

A degree-at-most-three polynomial supported on the three single choices must be a constant times $\prod_{j=1}^3(x_j-y_j)$, with $(x_j,y_j)$ the two coordinates of pair $j$. Indeed vanishing at each pair's $00$ forces every monomial to use at least one variable from each pair. Exactly one is therefore used, and vanishing at $11$ forces opposite coefficients. This would give equal absolute values on the eight choices, whereas the computed values include magnitudes seven and two. This excludes the triple.

If $\dim V\le4$, select a basis from the occurring labels and use one representative per basis element. The preceding result gives $t=(-1)^p$ on all their subsets. Hence $f$ is multiplicative on all subset sums of the chosen basis and is a character of the label space. For every coordinate $i$, $(-1)^{h(\{i\})}=\alpha_i f(v_i)$. Multiplication gives $(-1)^p=t$ everywhere. In particular $t$ is a character. Were $F\ne 2^p$, the [first nonzero residue](rank.md) of the difference, after division by its common power of three and by $t$, would factor through the same labels. It vanishes on the representatives of every label just examined, a contradiction. This proves the constant-weight case.

### Extension using short representations

The same proof works in any dimension under the constant-weight hypothesis if every label is a sum of at most four occurring labels and all binary relations among the distinct occurring labels are generated by relations of length at most eight. For each generating relation, divide its terms into two groups of at most four. They have equal sum, so the singles calculation gives equal products of the corresponding $f$ values. Thus assignment of the singleton signs $f(v)$ respects every relation and extends to a character. The short representations now show that $f$ agrees with it everywhere and that the first nonzero residue, if present, vanishes everywhere. For instance this covers dimension five with any nonzero label outside a chosen basis. Its expression uses at least two basis vectors, so it shortens the sum of all five to at most four. The relations expressing extra labels in that basis have length at most six and generate all relations.

## 2. Small affine dimension without constant weight

Suppose $\dim V\le3$. The number of nonzero frequencies of $t$ modulo three is $1$ modulo three by Parseval, hence one, four or seven. A single frequency gives a character, treated in [the character argument](rank.md). The other two cases follow.

### Seven frequencies

Their span is an affine three-space. Choose its missing point as the origin $A$. If its size is also $a$, Section 1 applies. Otherwise the Walsh inversion of the displayed weight equation shows that every nonzero label occurs with the same nonzero orientation imbalance. In particular one orientation is available at every nonzero label, and $E$ vanishes on all labels.

The real coefficients of $f$ are multiples of $1/4$. Their numerators in fourths have common parity, because changing a character reverses four signs. They cannot all be even by Parseval and the seven nonzero entries. The missing numerator is odd and divisible by three. The sum of the eight squares is sixteen, so the missing numerator is $\pm3$ and the other seven have magnitude one. Hence $f$ is constant apart from one point.

If the exceptional point is nonzero, take two distinct nonzero labels summing to it. If it is zero, take any two distinct nonzero labels. In either case $f(v+w)=-f(v)f(w)$ and $f(v)=f(w)$. Choose the common orientation for these labels. Their singleton signs agree, the pair sign is negative, and its exponent is one. But $r$ is zero or two, contradicting $E=0$.

### Four frequencies

The four points form a plane by the repeated-difference argument in [the earlier note](../general/small-support.md). If their plane is all of $W$, Section 1 applies. Otherwise the labels can be written $(g,\lambda)$, with $g\in\mathbb F_2^2$ from that plane and one extra bit $\lambda$. Choose a plane frequency as origin $A$. Then $f$ depends only on $g$. On the four inputs its product of values is $-1$, since otherwise it would be a signed character. Thus for distinct nonzero $g,g'$ we have $f(g+g')=-f(g)f(g')$.

Each occurring nonzero projected label $g$ has equally many singleton exponents zero and one, by the weight equation restricted to the plane. At least two such labels occur. For coordinates from distinct nonzero projected labels the pair always has $E\ne0$. Indeed for two exponents zero the pair has $h=1,r=2$, for two ones it has $h=1,r=0$, and for opposite exponents it has $h$ even and $r=1$.

For any two such projected labels, the full labels of the two zero-exponent representatives must have a different sum from those of the two one-exponent representatives, since $E$ is respectively $-1$ and $1$. Thus for each projected label its extra bit is determined by the singleton exponent. The change of bit between its two exponents must differ for every pair of projected labels. Therefore exactly two nonzero projected labels occur. One changes its bit and the other does not.

Use the two projected labels as basis and add a linear form in $g$ to the extra bit to give the two zero-exponent representatives extra bit zero. In binary integer notation with extra bit of weight four, the resulting label and singleton exponent pairs are

$$
 (1,0),\ (5,1),\ (2,0),\ (2,1).
$$

There must also be a coordinate of label $4$. Otherwise the two labels $1,5$ have opposite nonzero imbalances of equal magnitude, while label $2$ is balanced. Every frequency outside the plane then has weight different from $a$ by the weight equation, impossible since $\mathcal C$ spans dimension three.

Let the exponent at label $4$ be $x$. We know $E(3)=-1$ and $E(7)=1$ from the two equal-exponent pairs. If $x=0$, use the triple with labels $5,2,4$ and exponents $1,1,0$. Its sign is negative and $r=0$, so its exponent is five modulo six. If $x=1$, use labels $1,2,4$ and exponents $0,0,1$. Its sign is positive and $r=3$, giving exponent four modulo six. Both contradict the size of a triple. This completes the theorem.
