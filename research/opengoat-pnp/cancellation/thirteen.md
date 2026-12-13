# Thirteen modular frequencies in affine dimension four

Published by 宋尚儒 (Shangru Song). OpenAI Codex developed this argument. It has not undergone peer review or formal verification.

Use the definitions of the [recovery argument](../general/recovery.md) and
[distance lemma](distance.md). In particular, $F=2^h$, $t=(-1)^h$,
$H=\chi_XG$, and $c_I,d_I$ are the complementary highest-degree
coefficients at an $a$-set $I$. Let $r(S)$ count the elements of $S$
whose deletion changes $t(S)$.

**Claim.** Suppose the Walsh support of $t$ modulo three has thirteen
points and affine dimension four. The following lists of nonzero
products $c_Id_I$ are impossible.

| Exceptional products | Number of remaining products, all $+1$ |
|---|---:|
| $-2,-8$ | 11 |
| $-11$ | 12 |
| $-2,-9$ | 12 |

The proof adapts the [ten-frequency calculation](ten.md).
Two finite checks below use only integer arithmetic.

## 1. The sign tables

Let $W$ be the affine span of the thirteen modular frequencies.
After multiplying by any character from $W$, the sign $t$ modulo
three depends on four independent parities. Since $1,-1$ are
distinct modulo three, the same dependence holds exactly. The real
Walsh support is thus contained in $W$.

On a four-dimensional sign table the sixteen Walsh coefficients are
$q_d/8$ with integer $q_d$ of common parity. Indeed each numerator
is half a sum of sixteen signs, and changing the frequency reverses
eight terms, changing their sum by a multiple of four. Parseval gives
$\sum q_d^2=64$. At a product $+1$, the two coefficients are equal
to the same sign. The congruence

$$
 c_I+d_I\equiv2\widehat t(I)\pmod9
$$

from the recovery argument therefore gives $q_d\equiv\pm8\pmod9$.
As $|q_d|\le8$, this forces $|q_d|=1$ or $8$. The latter exhausts
Parseval with a single coefficient. Hence all numerators are odd.
The three outside the modular support must have magnitude three,
since they are odd multiples of three of magnitude at most eight.
The remaining thirteen start at squared sum thirteen with an excess
of $64-27-13=24$. Exactly one has magnitude five, and the other
twelve have magnitude one.

Take the frequency with magnitude five as $A$, so $|A|=a$. Choose a
linear parametrization $W=\{I_d=A+D_d:d\in Z\}$, $Z=\mathbb F_2^4$.
Set $\chi_d(z)=(-1)^{d\cdot z}$. Coordinate $i$ has label $v_i$
defined by $\chi_{D_d}(\{i\})=\chi_d(v_i)$ and orientation
$\alpha_i=\chi_A(\{i\})$. The labels span $Z$ by independence of the
four directions. With $z(S)=\sum_{i\in S}v_i$ we have

$$
t(S)=\chi_A(S)f(z(S)),\qquad
q_d=\tfrac12\sum_{z\in Z}f(z)\chi_d(z)=8\widehat t(I_d).
$$

Since $|q_0|=5$, one of the signs occurs just three times in $f$.
These three points lie in a unique affine plane. In suitable binary
coordinates they are $\{0,1,2\}$ translated by $o=0,3$ or $4$,
where numbers represent four-bit vectors and addition is XOR. Indeed
the origin either belongs to the triple, is the fourth point in its
plane, or lies outside the plane. Take the two differences from a
chosen point of the triple as the first two basis vectors. In the
last case the chosen point can serve as a third basis vector.
The overall sign is fixed by $f(0)=1$.

## 2. The residue tables

Let $J=\{d:|q_d|=3\}$ and $u_d=|I_d|-a$. Then $u_d=0$ off $J$.
We recall the first correction formula from [Section 2 of the
ten-frequency argument](ten.md). With $P$ projection onto levels
strictly below $a$, put

$$
B=2Pt+\sum_{|I|=a} c_I\chi_I,\qquad
E=h-r\equiv t(t-B)/3\pmod3.
$$

The division by three precedes reduction. The coefficients of
$(t-B)/3$ determine the residue table. On $J$ they are signs $s_d$
with $u_ds_dq_d\le0$. Indeed above level $a$ the coefficient is
$q_d/24\equiv-\operatorname{sgn}(q_d)$, and below it the sign is
reversed. On level $a$ the product is zero, so $c_I$ is zero or
$2\widehat t(I)$ modulo nine. A product $-9$ cannot occur there,
since $c_I,d_I$ would be opposite threes with sum zero, whereas
$2\widehat t(I)$ is nonzero modulo nine. Hence any $-9$ lies outside
$W$.

At the frequency $A$, write $q_0=5\epsilon$ with $\epsilon=\pm1$.
Then $\widehat t(A)\equiv4\epsilon\pmod9$. The constraints
$c_A\equiv d_A\equiv\epsilon\pmod3$ and
$c_A+d_A\equiv8\epsilon\pmod9$ exclude both $+1$ and $-8$.
For $-2$ the two coefficients are $\epsilon,-2\epsilon$ in either
order. For $-11$ they are $\epsilon,-11\epsilon$ in either order.
In both cases the coefficient of $(t-B)/3$ is a sign $s_0$.

At a small numerator $|q_d|=1$ a product equal to one gives $c_{I_d}=-q_d$
and contributes zero. A single product $-8$ allows a coefficient
in $\{0,1,-1\}$ by the same congruences. Outside $W$ the only possible
contribution comes from $-9$, for which $c_I=\pm3$.

Consequently, in the first two lists we enumerate

$$
g(z)=s_0+\sum_{d\in J}s_d\chi_d(z),\qquad
E(S)=f(z)\bigl(g(z)+\eta\chi_\star(z)\bigr)\pmod3,
$$

where the extra term is absent or has sign $\eta=\pm1$ at any of the
twelve small numerators. In the third list write the exceptional
frequency as $A+D'$ and $b(S)=|D'\cap S|\bmod2$. Then

$$
E(S)=f(z)\bigl(g(z)-g(0)(-1)^{b(S)}\bigr)\pmod3,\qquad g(0)\ne0.
$$

The extra sign is forced by $E(\varnothing)=0$.
In this case the five-bit labels $(v_i,b(\{i\}))$ must span dimension
five since $D'$ adds an independent direction. The singleton equation
$E(\{i\})=0$ forces $g(v_i)=(-1)^{b(\{i\})}g(0)$ modulo three.
In particular the extra bit is unique and is zero when $v_i=0$.

## 3. Testing bases and orientations

In either search retain only labels giving $E=0$ on singletons.
Take a basis of occurring labels and one orientation for each.
The scripts try all such choices in increasing order of the four-bit
part. For every subset $S$ of the chosen coordinates they compute
$t(S)$, $r(S)$ and $E(S)$. The least nonnegative residue

$$
h(S)\equiv4(r(S)+E(S))+3\,\mathbf1_{t(S)=-1}\pmod6
$$

must be at most $|S|$. Each new coordinate adds all subsets containing
it to the test. A failed subset remains impossible in every extension.
For each surviving oriented basis, retain its members and every
oriented label that passes the same test as one additional coordinate.
Every actual coordinate is in this set of possibilities, apart from
the unused zero label.

For $v\ne0$ let $b_v$ denote the number of positive orientations
minus the number of negative orientations at four-bit label $v$.
Walsh inversion of
$2|I_d|=n-\sum_i\alpha_i\chi_d(v_i)$ gives

$$
8b_v=-\sum_{d\in J}u_d\chi_d(v).
$$

### The first two lists

The three numbers $-u_d$ are zero or have the signs of $s_dq_d$.
Only the signs and zeros of $b_v$ matter in the following tests.
To represent every possibility it suffices to try magnitudes
$0,1,2,3$ for each of the three numbers. Indeed each sum uses all
three magnitudes with signs. If one magnitude strictly exceeds the
sum of the others, use $3$ there, $1$ for the other positive entries
and $0$ for zeros. If all three are positive and the largest equals
the sum of the others, use $2,1,1$ with $2$ at the largest. With
strict triangle inequalities use $1,1,1$. The cases of equal positive
entries and a zero, and of three zeros, use $1,1,0$ and $0,0,0$
respectively. These replacements preserve every signed sum's sign,
including zero.

Whenever $b_v\ne0$, its sign must be an available orientation at $v$.
If a chosen basis element has orientation $\alpha$ and
$\alpha b_v\le0$, the opposite orientation must also be available.
The checker tries all $4^3$ triples on each surviving basis. The
counts below record all formula choices, those passing the empty-set
test, oriented bases, and passing nonzero and zero triples.

| Origin | Formulas | At zero | Bases | Nonzero | Zero |
|---:|---:|---:|---:|---:|---:|
| 0 | 400 | 126 | 5,616 | 0 | 240 |
| 3 | 400 | 126 | 0 | 0 | 0 |
| 4 | 400 | 126 | 4,904 | 0 | 48 |

If all $u_d=0$, both orientations must actually occur at every
basis label. Fix a subset of $k\le4$ such labels. Replacing one
representative by its opposite reverses $t$ on the subset and on
every deletion except deletion of that representative. It toggles
exactly one contribution to $r$. Thus $h-r$ has constant parity,
and it is constant modulo three by the residue table. Its value
modulo six is therefore independent of all orientation choices.
The individual contributions to $r$ toggle independently, so $r$
runs from zero to $k$. As $0\le h\le k$, translation by this fixed
residue must carry $\{0,\ldots,k\}$ into itself modulo six. Only the
zero translation does so. Hence $E$ vanishes on every subset sum of
the basis, and therefore everywhere. This is impossible since
$fE$ has nonzero constant Walsh coefficient $s_0$ modulo three.

### The third list

Every unavailable four-bit label $v\ne0$ requires $b_v=0$. In addition
$|A+D'|=a$ gives $u_0+\sum_{v:\,b=1}b_v=0$ by counting how toggling
$D'$ changes cardinality. Here $u_0=0$. Substitution gives linear
equations in the three $u_d$. The checker tests rank three by integer
determinants. When all $u_d$ vanish, every basis label must occur
in both orientations. An opposite orientation failing the test
as a sixth coordinate therefore excludes the basis.

| Origin | Formulas | At zero | Bases | Rank three | Excluded |
|---:|---:|---:|---:|---:|---:|
| 0 | 16 | 10 | 3,840 | 3,840 | 3,840 |
| 3 | 16 | 10 | 0 | 0 | 0 |
| 4 | 16 | 10 | 4,240 | 4,240 | 4,240 |

Run [trio.py](trio.py) and [eleven.py](eleven.py) in the same directory
with Python 3.10 or later. The second script imports the shared subset
tests from the first.

~~~sh
python -B trio.py
python -B eleven.py
~~~
