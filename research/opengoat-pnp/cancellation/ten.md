# Ten modular frequencies and one exceptional product

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this argument. It has not undergone peer review or formal verification.

Use the notation of the [distance lemma](distance.md) and the [recovery argument](../general/recovery.md). In
particular $F=2^h$, $t=(-1)^h$, $H=(-1)^k G$, $k(S)=|S|$ and $r(S)$
counts sign-changing deletions. At frequency $I$ of size $a$ the top
coefficients $c_I,d_I$ give Walsh coefficients $(-1/2)^a c_I$ and
$(-1/2)^b d_I$ of $F,H$, respectively.

Suppose the Walsh support of $t$ modulo three has ten indices. As shown
in the [small-support argument](../general/small-support.md), their affine span has dimension four.
The real spectrum in that span has numerators $\pm1$ on those ten
indices and $\pm3$ on the other six, in eighths, whenever a product is
one. We exclude two lists of nonzero products by a finite calculation.

* Nine products $+1$ and one $-8$.
* Ten products $+1$ and one $-9$ outside the four-dimensional affine span.

## 1. Two truth tables

Choose a base frequency $A$ in this affine span with numerator $+3$.
It exists since the numerators sum to eight and $10-6\cdot3<8$.
The index $A$ need not have size $a$. Write $Z=\mathbb F_2^4$ and
parametrize the frequencies in the span by $I_d=A+D_d$ for $d\in Z$,
where $D_d$ is a linear isomorphism onto the direction space. Each
coordinate $i$ has a label $v_i\in Z$ such that
$\chi_{D_d}(\{i\})=(-1)^{d\cdot v_i}$, and orientation
$\alpha_i=\chi_A(\{i\})$. Put $z(S)=\sum_{i\in S}v_i$. Then

$$
 t(S)=\chi_A(S)f(z(S)),\qquad
 q_d=\frac12\sum_{z\in Z} f(z)(-1)^{d\cdot z}=8\widehat t(I_d).
$$

The labels span $Z$ by independence of the four directions.

Since $q_0=3$, the function $f$ has exactly five negative values.
These points are affinely independent, since otherwise a nontrivial
character is constant there, producing a numerator of magnitude five.
The origin is not a negative point. In the unique expression of the
origin as an odd sum of the five points, the number of summands is
therefore three or five. Permute the five points to put one summand
first, and use the four differences from that first point as a basis.
With four-bit vectors viewed as integers, the negative points are the
XOR translate of $\{0,1,2,4,8\}$ by $3$ or $15$ respectively.
Equivalently one can choose a nonsummand first in the three-summand
case, giving $7$ instead of $3$. The verifiers use $7,15$.

## 2. Computing the first residue

Let $J=\{d:|q_d|=3\}$ and $u_d=|I_d|-a$, zero outside $J$.
Put $E=h-r\bmod 3$. The following formulas use residues modulo three.
Choose six signs $s_d\in\{1,-1\}$ for $d\in J$, with

$$
 u_d s_d q_d\le0
$$

as an ordinary integer inequality. Set $g(z)=\sum_{d\in J}s_d(-1)^{d\cdot z}$.

In the first case the possible functions $E$ have the form

$$
E(S)=f(z)\bigl(g(z)\pm q_{\star} (-1)^{\star\cdot z}\bigr),\qquad z=z(S),
$$

where the starred term is either absent or uses any one of the ten
small numerators. In the second case write the exceptional frequency as
$A+D'$ and $b(S)=|D'\cap S|\bmod2$. Then

$$
 E(S)=f(z)\bigl(g(z)-g(0)(-1)^{b(S)}\bigr),\qquad g(0)\ne0.
$$

To verify these formulas, let $P$ project below level $a$. Use the
distance lemma's identity $2P(kt)\equiv t(2r-a)\pmod3$ and
$PF\equiv2Pt-3P(kt)\pmod9$. Put

$$
 B=2Pt+\sum_{|I|=a} c_I\chi_I .
$$

Expanding $F=t(1-3h)\bmod9$ and $(-1/2)^a=1-3a/2\bmod9$
gives $E\equiv t(t-B)/3\bmod3$, since the top coefficient sum
reduces to $t$ modulo three.

At a product $+1$ one has $c_I=d_I=-q_d$, equal to $q_d/8$ modulo
nine. At $-8$ the possible first coefficients are $-q_d$, $2q_d$ and $-4q_d$
modulo nine, by factoring $-8$ and imposing $c_I+d_I\equiv2\widehat
t(I)\pmod9$ and $c_I\equiv d_I\equiv\widehat t(I)\pmod3$. This gives
the optional term. At a missing frequency the coefficient of $B$ is
$0$ above level $a$ and $2\widehat t$ below. At level $a$ it is either
one of these modulo nine, by the zero product and the same congruence.
Thus the coefficient of $(t-B)/3$ is a sign, namely
$q_d/24\equiv-\operatorname{sgn}(q_d)$ above and its opposite below.
All remaining coefficients vanish modulo three except possibly at
$-9$, where $c_I=\pm3$ since both factors are divisible by three.
This contributes a nonzero extra sign fixed by $E(\varnothing)=0$.

## 3. Counting orientations

For each nonzero label $v$ let $b_v$ be the number of its positive
orientations minus the number of its negative orientations. Walsh
inversion of $|I_d|=(n-\sum_i\alpha_i(-1)^{d\cdot v_i})/2$ gives

$$
 8b_v=-\sum_{d\in J}u_d(-1)^{d\cdot v}.
$$

Every forbidden nonzero label therefore gives a homogeneous equation
on the six unknowns $u_d$. If they all vanish, any occurring nonzero
label must occur in both orientations.

The Python verifiers use only integer and rational arithmetic. Run
`python -B ten.py` and `python -B nine.py` in this directory.

### Negative mass eight

The verifier `ten.py` enumerates $21\cdot64$ formulas, allowing
the optional term to be absent or to have either sign at any of ten
indices. Require
$E(0)=0$ and retain only labels with $E(v)=0$, since singletons have
$h=r$. They must contain a basis. For each truth table 442 formulas
pass the first test and 320 pass both. In 200 cases the forbidden-label
equations have rank six. In 120 cases their kernel is a line whose
generator gives both signs among $u_d s_d q_d$. Thus only zero is
possible in either case.

For each basis of possible labels, every pair $v,w$ must satisfy
$f(v+w)=f(v)f(w)$ and $E(v+w)=0$. Indeed choose both orientations
giving singleton exponents zero, and then both giving one. If the pair
sign is negative both pair exponents equal one but $r$ is two and zero,
respectively, impossible. If positive, $r$ is zero and two respectively
and the exponents are zero or two, so zero is the only common residue.
The verifier finds no passing basis.

### Negative mass nine

In `nine.py`, the five-bit labels $(v,b)$ have to span dimension
five by independence of $D'$. Of the 64 sign choices, 42 have $g(0)\ne0$.
The singleton condition requires $g(v)=g(0)(-1)^b$, so $b$ is determined
whenever the label is allowed. In particular $v=0$ forces $b=0$.

Enumerate bases among the allowed labels in increasing order of $v$,
with both choices of orientation at each step. For each subset $S$ of
these coordinates compute $t$, $r$ and $E$ by the formulas above. The
least nonnegative residue

$$
 h(S)\equiv4(r(S)+E(S))+3\,\mathbf1_{t(S)=-1}\pmod6
$$

must not exceed $|S|$. This leaves 5640 oriented bases for origin 7 and
none for origin 15.

For each surviving basis, test every other label as a sixth coordinate
in each orientation by the same rule. If neither passes, the label is
forbidden. Include one additional linear equation from $|A+D'|=a$,
namely $u_0+\sum_{v:\ b=1} b_v=0$. The verifier checks rank six in
every case, hence the opposite orientation of each basis coordinate
must occur. Testing these required extensions as sixth coordinates
rejects every basis. All these checks are necessary conditions, so this
proves the exclusions in all dimensions.
