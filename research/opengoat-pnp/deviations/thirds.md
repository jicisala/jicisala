# A first failure needs three residual positions per single pair on each side

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed the argument. It has not undergone peer review
or formal verification.

Use the setup and notation of the [ratio bounds](../frontier/liftrows.md).
Suppose the residual cube splits modulo 63 with caps $r=|A|$ and
$s=|B|$. A first failure of lifting has a minimum number $l\ge1$
of matched pairs represented by just one member.

**Theorem.** Every such first failure satisfies
$$
 3l\le\min(r,s).
$$
In particular residual cap five permits only $l=1$. The bound is
independent of the number of fully present, absent or available
matched pairs.

## 1. Two opposite degree bounds

As before, $z_i=1+x_i$, $y_i=1/z_i=1-x_i/2$ on a bit, and
subscripts on products designate sets. Over $\mathbb F_7$ put
$$
 U=J/z_A,\qquad V=K/z_B,\qquad f=J-z_A.
$$
If $U=1$, Section 2 of the ratio bounds gives $l=1$ and
$\min(r,s)\ge82$, proving the assertion. Otherwise $U,V$ are reciprocal
with values in $\{1,2,4\}$. Thus $U=V^2$ and $V=U^2$. By (1)–(2)
of the ratio bounds, $\deg f\le r-l$ and the following restrictions
hold on the coefficients indexed by $I\subseteq A$, $T\subseteq B$.
$$
 \begin{aligned}
 [y_I y_T]\,(U-1)\ne0 &\ \Longrightarrow\ |I|\ge |T|+l,\\
 [y_I y_T]\,(V-1)\ne0 &\ \Longrightarrow\ |T|\ge |I|+l.
 \end{aligned}
$$
Write $D=\deg_B U$ and $M=\deg_A V$. These degrees do not change
under the separate invertible affine substitutions $x_i\mapsto y_i$.
Taking a term of maximum $B$-degree in $U-1$ and one of maximum
$A$-degree in $V-1$ gives
$$
 D+l\le\deg_A U\le2M,\qquad M+l\le\deg_B V\le2D.
$$
In particular $D,M\ge l$.

## 2. The coefficient at high degree in the second part

For every nonzero function $H$ on the $A$ cube we have
$$
 \deg H+\deg(z_A H)\ge r.
$$
Indeed, expand $H$ in the $y_I$. Each product $z_A y_I$ equals
$z_{A\setminus I}$, so the second degree is $r$ minus the minimum
size of a nonzero index, while the first is the maximum size.

Suppose $r<3l$. Then $D\le r-l<2l$ but $\deg_B V\ge M+l\ge2l$.
Choose a nonzero coefficient $V_T=[y_T]V$ on $B$ of size
$k=|T|>D$, keeping its dependence on $A$. Its degree is at most
$k-l$ by the second restriction above. Since $U=1+y_A f$,
$$
 V=U^2=1+2(U-1)+z_A f^2.
$$
Here $y_A^2=z_A$ over $\mathbb F_7$ because each $z_i^3=1$ on a bit.
The first two terms cannot contribute to $V_T$, so
$$
 V_T=z_A H,\qquad H=[y_T]f^2,\qquad \deg_A H\le 2r-2l-k.
$$
The last inequality uses the total degree cap on $f$ and the fact
that multilinearization cannot increase degree. Applying the preceding
degree inequality on $A$ yields
$$
 r\le(2r-2l-k)+(k-l)=2r-3l,
$$
contrary to $r<3l$. Exchanging the factors and parts gives the same
conclusion for $s$.
