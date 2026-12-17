# One remaining allocation for the three blue vertices

Published by 宋尚儒 (Shangru Song) · 2026-12-17

OpenAI Codex developed and checked the argument. This research note has not undergone peer review or Lean verification.

Keep the [eight-red case with three incorrect pairs](partner8.md) at caps five and six. Use the notation of that note. In particular the two changed pairs of state $(0,1)$ include just one through $u$, written $uv$, with $v$ outside $E$.

**Theorem.** Both pairs of state $(0,1)$ avoid $E$. Exactly seven even all-red triples contain $u$, and eight mixed triples in state $(0,1)$ contain $u$. The quartet $Q=E\cup\{u,b_0\}$ has state $(4,7)$. Hence the second factor takes value one both on $Q$ and on its complement.

Among the three blue extensions of $uv$, that by $b_0$ has state $(0,1)$. If three even all-red triples extend $uv$, the two other blue extensions also have state $(0,1)$. Otherwise there are four even all-red triples extending $uv$, and the two other blue extensions have states $(0,1)$ and $(1,4)$ in either order.

## The degree bound at a partner

Take the previous 67 records. On the seven red vertices other than $u$, draw the graph whose edges extend $u$ to even all-red triples. It has $k$ edges. At a vertex $w$ of degree $p_w$, the odd count on blue extensions of $uw$ is congruent to $p_w$ modulo three. The sum $L$ of these counts is at most two. In the records $(k,L)$ is one of $(7,2),(9,0),(10,2)$.

If $v$ has degree six, the other six vertices have positive degree. At most $L$ have degree not divisible by three. Thus
$$
 2k\ge6+3(6-L)+L.
$$
This excludes degree six for $k=7,9$.

## Marking $v$ with $b_0$ separate

Use **Y** outside from the [previous test](partner8.md#2-marking-a-changed-partner) to recover possible counts $(p,a,c,z)$ on extensions of $uv$. Keep the combined record and the marked pair on blocks $(2,1,1,4,1,2)$ ordered as $E,u,v$, the other four reds, $b_0$, and the other two blues. In addition to those four counts, record two disjoint indicators $c_0,z_0$ for the extension by $b_0$ being odd or in state $(0,1)$, respectively. Thus
$$
 0\le c_0\le c,\quad 0\le z_0\le z,\quad c+z-c_0-z_0\le2.
$$
This extension is separate from the two in $P$ since $v$ lies outside $E$. It follows that
$$
 c_0\le L'_0-o(P),\qquad z_0\le x_0-P(0,1).
$$

After the degree test, the resulting 108 inputs are reduced to ten by 22 [integer inequalities](outer8.json). Their six entries $(p,a,c,z,c_0,z_0)$ are either $(3,0,0,3,0,1)$ or $(4,0,1,2,0,1)$. The only odd state available here is $(1,4)$ since both two-red triples of state $(3,6)$ contain $E$. Inspection gives all claimed restrictions.

The [verifier](outer8.py) uses integer arithmetic. The weights were found by numerical optimization. Run `python -B outer8.py` from this directory. Restoring the three individual blue labels gives 32 surviving full records, two of the [39 earlier records](trace8.md) and just one of the five allocations. These necessary conditions do not establish that any such table exists.

