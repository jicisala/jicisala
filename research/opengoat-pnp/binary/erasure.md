# A test on 110 specified triples for caps five and six

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

**Setting.** Take $a+b=n$ coordinates and integral $0\le h(S)\le |S|$ with multilinear degrees of $F=2^h$, $G=2^{|S|-h}$ bounded by $a,b$. Call a point red when its singleton has exponent one, and blue otherwise. Write $A$ for the red set and $r(S)=|S\cap A|$.

**Theorem.** At $(a,b)=(5,6)$ there is a choice of 110 triples determined by the singleton colors alone such that
$$
 h(T)\equiv r(T)\pmod 2
$$
on those triples implies $|A|=5$ and $h(S)=r(S)$ on every input. No pair values need be checked. The proof uses the specified placements.

The reduction from 165 to 110 uses only the adjacency equations at singletons and pairs. The final passage from all triple parities to the integer table uses the [previous eleven-coordinate theorem](../triple/triparity.md).

## How to choose the triples

At these caps the [singleton count result](../eleven/) gives $|A|\in\{2,5,8\}$. Set aside any one red point $p$, leaving ten points $Y$. Number the smaller color class in $Y$ first, starting at zero, followed by the other class. Within each color any ordering works. Let $m$ be the size of the smaller class. Use the following table. Each three-digit word specifies three distinct point labels, so for instance 140 denotes points 1, 4 and 0.

| $m$ | Omit these ten triples in $Y$ |
|---|---|
| 1 | 140 170 250 290 350 360 460 680 690 780 |
| 2 | 018 230 280 290 461 480 571 581 670 790 |
| 3 | 016 023 123 340 360 390 571 591 671 892 |
| 4 | 029 036 129 136 451 460 491 583 681 793 |
| 5 | 035 126 138 245 561 570 592 692 780 894 |

Check every other triple in $Y$, hence $\binom{10}3-10=110$. All 45 triples using $p$ are omitted. The three cases for eleven points use rows 1, 4, 3 respectively. The two other rows are included for the general statement below.

## The adjacency equations

Work modulo three and put $D=n-2a$. Let $c_v=-1$ on reds and $+1$ on blues. Let $q_S$ be one if $h(S)$ differs from $r(S)$ in parity, and zero otherwise. The [Walsh argument](../general/README.md#1-proof-of-the-reflection-lemma) shows $|A|\equiv a$ modulo three and that cube adjacency acts by $D$ on $(-1)^h$. It acts by the same scalar on $(-1)^r$ since the latter is a character at level $|A|$. Their difference modulo three is $q_S(-1)^{r(S)}$.

The errors vanish at singletons, so at every pair $v,w$,
$$
 D q_{vw}=\sum_{z\ne v,w} c_z q_{vwz}.                   \tag{1}
$$
At our caps $D=1$. More generally suppose $D\ne0$ modulo three, so $D^2=1$, and choose the set-aside point with $c_p=-D$. Put $Y=X\setminus\{p\}$.

For every $v$, multiplying (1) by $c_w$ and summing over $w\ne v$ shows
$$
 D\sum_{w\ne v} c_w q_{vw}
 =2\sum_{\{w,z\}\subseteq X\setminus\{v\}} c_w c_z q_{vwz}.
$$
We also have $\sum_{w\ne v} c_w q_{vw}=0$ by the singleton equation. Hence the sum on the right is zero. For $v\in Y$ split off the terms with $p$ and use (1) at $vp$ to obtain
$$
 q_{vp}=\sum_{\{w,z\}\subseteq Y\setminus\{v\}}c_wc_z q_{vwz}.       \tag{2}
$$

## Ruling out errors

For each triple in the table its first two points are of the same color and the third is of the other color. If the triple changes parity, it contributes $-1,-1,+1$ at those three points respectively to the right sides of (2). For each row, among all $2^{10}-1$ nonempty selections of its ten triples, every selection gives a coordinate equal to two modulo three. The [integer check](erasure.py) verifies all 5,115 selections. No such coordinate is possible on the left of (2).

Consequently all triples in $Y$ have correct parity. By (2) the pairs using $p$ do as well. Equation (1) at $vw$ in $Y$ now gives $q_{vw}+q_{vwp}=0$ modulo three. Both terms lie in $\{0,1\}$, so both vanish. This proves parity agreement on all triples and all pairs. The [integer recovery for five and six](../triple/triparity.md) proves the stated theorem.

## General form

For $n\ge11$ and $D\ne0$ modulo three, assume there is a point $p$ with $c_p=-D$ whose removal leaves both colors. There is a set of
$$
 \binom n3-\binom n2
$$
specified triples on which agreement in parity implies it on **all pairs and triples**. In general this conclusion concerns parity only.

Choose ten points in $Y$ with both colors present and omit triples on those points by the same rule, breaking a tie in class size arbitrarily. For each remaining point $v$ of $Y$ omit one more triple consisting of $v$ and two of the original ten, one of each color. At this $v$ the only possible contribution in (2) is negative one from its extra triple. Thus that triple cannot change parity. Now the table argument applies as before. Including the triples through $p$ the number omitted is $\binom{n-1}2+(n-1)=\binom n2$.

## Scope of the count

For a fixed set-aside point $p$, the $|Y|$ extra omissions in $Y$ are optimal **for the step which forces all triple errors in $Y$ to vanish using (2) alone**. This is a restriction on that step of the method. Equation (2) uses both the singleton and pair equations. Applying the original equations in other ways or using more degree constraints could allow further savings.

Indeed put $M=|Y|$. If more than $M$ triples in $Y$ are omitted then (2) has more than $2M$ binary unknowns counting the $M$ pair errors on its left. Its coefficient columns live in the additive group of $\mathbb F_3^M$.

Any list of more than $2M$ columns $v_i$ has a nonempty sublist summing to zero. In the group algebra over $\mathbb F_3$, the basis elements $X^v$ satisfy $X^vX^w=X^{v+w}$. All $1-X^v$ lie in the ideal generated by the $M$ elements $1-X^{e_j}$, whose cubes vanish. A product of more than $2M$ elements of that ideal is zero by expansion. If there were no nonempty zero sum, the coefficient of $X^0$ in $\prod_i(1-X^{v_i})$ would instead be one. Thus (2) has a nonzero binary solution. It uses some triple since the columns for the pair errors are independent. This argument makes no claim that such a solution extends to the original exponent table.
