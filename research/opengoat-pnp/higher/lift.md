# An integer recovery lemma using base 64

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Use the [same setup](powers.md). Assume $p=a\ge1$ and $h(S)=i(S)$ for $|S|<a$. In particular $D=F-2^i$ is homogeneous of degree $a$ in membership variables.

**Lemma.** Fix a red set $I$ of size $i$ and put $m=a-i$. Assume $d_K=0$ whenever $K\cap A$ is a proper subset of $I$. If $1\le i\le a$, $m\le63$ and every $d_{I\cup J}$ with $J\subseteq B$, $|J|=m$ vanishes modulo 63, then all these coefficients vanish as integers.

In particular, for $a\le64$ and $p=a$, agreement through size $a-1$ together with $h(K)\equiv i(K)\pmod6$ on every $a$-set implies the split. The argument allows the exponent to change by any multiple of six consistent with the table bounds.

## Proof

On the row with precisely $I$ selected in red,
$$
 f(T)=\frac{F(I\cup T)}{2^i}=1+\sum_{J\subseteq T,\ |J|=m}(f(J)-1),\qquad T\subseteq B.
$$
All values of $f$ are integral powers of 64, allowing negative exponents. Indeed the formula gives $F(I\cup T)\equiv2^i$ modulo 63 and two has order six.

Suppose there are two distinct $J$ with $f(J)\ne1$. Take an inclusion-minimal union $W$ of two such sets. Every two of the $q$ exceptional sets inside $W$ cover $W$. Their complements there are pairwise disjoint and nonempty, so $2\le q\le m+1\le64$. The formula gives
$$
 \sum_{\text{exceptional }J\subseteq W}64^{t_J}=q-1+64^{t_W},
 \qquad f(V)=64^{t_V}.
$$
For $q<64$, the left side has a zero units digit in base 64, while the right side has a nonzero units digit. This includes negative exponents by shifting both expansions equally. For $q=64$, a carry on the left requires all terms to be equal, so the sum is a single power. The right side is a single power only when $t_W=0$, giving 64 and forcing every $t_J=0$, impossible. Without a carry the left units digit is zero and the left has more than one occupied place, again impossible.

A unique exceptional $J$ gives
$$
 G(I\cup T)-2^{|T|}=2^{|T|}(64^{-t_J}-1)\,{\bf1}_{J\subseteq T}.
$$
Its coefficient of the full blue monomial is $2^{|J|}(64^{-t_J}-1)\ne0$, including when $J$ is empty. This coefficient must be independent of the red assignment because $\deg G\le b=|B|$. With no red vertices present the row is standard by the proper-subset hypothesis, a contradiction.

For the stated consequence we must start the induction at $i=0$. Assume the rank-$a$ congruence at red counts zero and one. If a blue $a$-set $K$ has $F(K)\ne1$, then $d_K$ is positive and odd. Add one red vertex. The other rank-$a$ contributions are all nonnegative and even since their exponents are one modulo six. Hence the resulting $F$ is odd and larger than one, impossible. Now apply the lemma in increasing order of $i$. This initial step and each subsequent row require congruences only at the indicated counts.
