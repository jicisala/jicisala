# The exceptional complementary exponent on a red pair

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Suppose $F=2^h$, $0\le h(S)\le|S|$, and $F$ has degree at most four.
Assume the reflection law
$$
 h(S^c)\equiv h(S)+4-2r(S)\pmod6
$$
where $r(S)$ counts deletions changing exponent parity. Assume also
$h\le8$, four red singletons $A$, $h(e)=2$ for every red pair and
$h(e)=1$ for every mixed pair. Write $B=X\setminus A$, with no
restriction on its size.

**Claim.** Every red pair $e$ satisfies $h(e^c)=2$.

Put $R=(F-F^c)/3$ and write $\rho_U,f_U$ for the monomial
coefficients of $R,F$. Reflection makes $R$ integral and
complementation cancels the quartic terms, so $R$ is an antisymmetric
cubic. Its values at the origin and at red and blue singletons are
$-5,-2,-5$, respectively. On a mixed pair $R=-2$. On a red pair
reflection allows complementary exponent two or eight. Call the latter
pair high. Write $H$ for the high edges on $A$, so
$R(e)=-84\,\mathbf 1_{e\in H}$. Suppose $H$ is nonempty.

On a red triple $D$ the possible $R(D)$ are
$$
 \{-40,-20,-10,-5,1,2\}.
$$
Indeed all three predecessors have even exponent, so the complementary
exponent is $h(D)+4$ modulo six. On a red pair $e$ enlarged by a blue
coordinate $b$, there are two odd predecessors, giving
$$
 R(e\cup\{b\})\in\{-84,-21,-8,-2,0\}.
$$
Define $\delta_b(e)=R(e\cup\{b\})-R(e)$. Its sign is nonnegative
on a high edge and nonpositive otherwise.

Let $u_D$ count high edges in the red triple $D$ and $d_e$ count
high edges other than $e$ meeting $e$. Direct subtraction gives
$$
 \rho_e=-1-84\,\mathbf 1_{e\in H},\qquad
 \rho_D=R(D)-1+84u_D,\qquad
 \rho_{e\cup\{b\}}=\delta_b(e).
$$
The last equality holds because adding $b$ does not change $R$ at
the origin or any red singleton. Comparing the coefficients at $e$
in $R^c=-R$ gives
$\sum_{U\supset e,\ |U|=3}\rho_U=-2\rho_e$. Hence
$$
 L_e:=\sum_{b\in B}\delta_b(e)
 =4-\sum_{D\subset A,\ |D|=3,\ D\supset e}R(D)-84d_e.
$$

On a high edge, $0\le L_e\le84-84d_e$. In particular $d_e\le1$,
so there are at most two high edges on four vertices. The cubic
identity on $A$ gives
$$
 R(A)=-3+84|H|+\sum_{D\subset A,\ |D|=3}R(D)\le5.
$$
With two high edges all four triple values must be $-40$. With one
high edge, its opposite edge $e$ has $d_e=0$ and $L_e\le0$, forcing
both triples through $e$ to have value two. The upper bound on $R(A)$
then forces the two remaining triple values to be $-40$ as well.
Thus in every case $R(A)=5$, $h(A)=4$, and all red triples have
exponent three. In particular $f_A=f_D=1$ for each red triple $D$.

Choose a red triple $D$ containing exactly one high edge. It has
$\rho_D=-40-1+84=43$. Comparing the coefficient at $D$ in
$3R=F-F^c$ now gives
$$
 \sum_{b\in B} f_{D\cup\{b\}}=3\rho_D-2f_D-f_A=126. \tag{1}
$$

It remains to check one blue coordinate at a time. Write
$\Delta V(S)=V(S\cup\{b\})-V(S)$ on red subsets $S$. Both
$\Delta R$ and $\Delta F$ vanish through rank one, and their degrees
are at most two and three respectively. Consequently
$$
 \Delta R(S)=\sum_{e\subseteq S,\ |e|=2}\delta_b(e),
 \qquad
 F(A\cup\{b\})=16+\sum_{|U|=3,\ U\subset A}\Delta F(U)
                   -\sum_{e\subset A,\ |e|=2}\Delta F(e).
$$
The second identity follows by taking the fourth difference of
$\Delta F$. The coefficient in (1) is
$\Delta F(D)-\sum_{e\subset D,\ |e|=2}\Delta F(e)$.

The [one-blue checker](red8.py) tries every exponent pair $(x,y)$
on the six sets $e\cup\{b\}$ allowed by $0\le x\le3$, $0\le y\le8$
and reflection. Retain only
$\min(0,L_e)\le\delta_b(e)\le\max(0,L_e)$ since the summands have
one sign. On adding $b$ to a red triple, use the forced $R$ above
and reflection. On adding it to $A$, use both forced values and
reflection. At every step the number of odd predecessors is known
and the count $r$ in reflection is that number when $x$ is even,
or its complement among the predecessors when $x$ is odd.

| High edges | One-blue columns | Maximum $f_{D\cup\{b\}}$ |
|---|---:|---:|
| $01$ | 33 | 0 |
| $01,23$ | 3 | 0 |
| $01,02$ | 1 | 0 |

Thus every summand in (1) is nonpositive, a contradiction for any
number of blue coordinates. This proves the claim.
