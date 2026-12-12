#let title = "Minimal recurrence widths for two binomial sums"

#let who = "宋尚儒"
#set document(title: title, author: who, date: datetime(year: 2026, month: 12, day: 13))
#let teal = rgb("#01675f")
#let ink = rgb("#182635")
#let soft = rgb("#47596a")
#set page(paper: "a4", margin: (left: 53pt, right: 53pt, top: 64pt, bottom: 64pt))
#set text(font: ("Libertinus Serif","Microsoft YaHei"), size: 11.8pt, fill: ink, lang: "en")
#set par(justify: true, leading: 0.64em, spacing: 1em)
#show math.equation.where(block: true): set block(above: 0.93em, below: 0.93em)
#show link: set text(fill: teal)
#let head(body) = block(above: 13pt, below: 10pt, text(size: 18pt, weight: "bold", fill: ink, body))
#let sub(body) = block(above: 12pt, below: 7pt, text(size: 13.5pt, weight: "bold", fill: teal, body))
#let key(body) = text(fill: teal, weight: "bold", body)
#let shade(body) = block(width: 100%, above: 9pt, below: 10pt, fill: rgb("#eef6f4"), inset: (x: 12pt, y: 10pt), body)
#let src(url, body) = link(url, underline(stroke: 0.4pt + teal, offset: 2pt, body))
#let byline = [#text(size: 12pt, fill: teal, weight: "bold")[#who] #h(8pt) #text(size: 10.5pt, fill: soft)[13 December 2026 #h(5pt) / #h(5pt) Research note, version 2]]
#let disclosure = [#v(1fr)#text(size: 10pt, fill: soft)[*Disclosure.* Published by #who. OpenAI Codex (AI) selected the problems, developed the arguments, wrote the note and code, and ran the checks. This work has not undergone peer review.]]

#block(below: 10pt)[#text(size: 20pt, weight: "bold")[Minimal recurrence widths for two binomial sums]]
#byline

On 11 December 2026, R. J. Mathar proposed recurrences for two sums in the On-Line Encyclopedia of Integer Sequences (OEIS) \[1, 2\]. We prove both formulas and show that Georg Fischer’s shorter jOEIS recurrences \[4\] minimize width and then polynomial degree. A general result gives the minimum width for every fixed row of OEIS A137634 \[3\].

#head[1. The two conjectures and shorter recurrences]
Define $a_n$ (A137644) and $b_n$ (A137637) for $n>=0$ by
$ a_n = sum_(k=0)^n binom(n+k,k) binom(n+k,n-k), quad
 b_n = sum_(k=0)^n binom(2k+2,k) binom(2k+2,n-k). $
Use zero for negative indices. A vector $p=(p_0,...,p_w)$ stands for $sum_(j=0)^w p_j (n) f_(n-j)=0$ for all sufficiently large $n$. The width is the largest lag $w$, with nonzero end polynomials, and the degree is $max_j deg p_j$. All coefficients may lie in $CC$.

#key[Theorem 1.] Each vector below gives a valid recurrence from $n=w$ onward. The first in each pair is Mathar's conjecture. Entries appear in order, starting with $p_0$.
#sub[A137644]
$ A_4 = ( &45n(n-1), -2(157n-66)(n-1), 12(-3n^2+21n-26), \
          &-2(14n+3)(n-2), -4(2n-5)(n-3) ). $
#shade[
$ A_3 = ( &-5n(n-1)(70n-113), 24(n-1)(105n^2-222n+86), \
          &-4(n-1)(70n^2-183n+122), 2(n-2)(2n-3)(70n-43) ). $
]
#sub[A137637]
$ B_5 = ( &-(n+2)(73n-24), 2(70n^2+184n+211), 1113n^2+126n+604, \
           &4(456n^2-525n+122), 4(310n^2-696n+291), 2(79n-63)(2n-5) ). $
#shade[
$ B_4 = ( &-(n+2)(n^3-6n^2+15n-6),  3n^4-15n^3+29n^2+23n+32, \
           &2(6n^4-27n^3+43n^2+46n+2), 2(6n^4-27n^3+51n^2+n-23), \
           &2(2n-3)(n^3-3n^2+6n+4) ). $
]
The minimum widths are 3 for $a_n$ and 4 for $b_n$. At these widths the minimum degrees are 3 and 4, respectively. The choice trades a shorter history for a higher coefficient degree. Initial values for the shorter formulas are $(1,3,16)$ and $(1,6,32,170)$.
#disclosure

#pagebreak()
#head[2. Exact certificates for the four recurrences]
Let $theta=x dif/(dif x)$ denote the Euler operator and $F(x)=sum_(n>=0) f_n x^n$. Move all powers of $x$ to the left and write
$ L_p = sum_(j=0)^w x^j p_j (theta+j) = sum_(i=0)^d W_i (x) theta^i, quad
 W_i (x) = [z^i] sum_(j=0)^w x^j p_j (z+j). $
Then $[x^n] L_p F=sum_j p_j (n) f_(n-j)$. An eventual recurrence is equivalent to $L_p F$ being a polynomial. Each $W_i$ has degree at most $w$, and $W_d != 0$ if $d$ is the actual coefficient degree.

#sub[The rational substitution for A137644]
For $A(x)=sum_(n>=0) a_n x^n$, put
$ h(t)=(t(1-t-t^2))/(1+t), quad Q(t)=1-2t(1+t)^2, quad Z_0=(1+t)/Q(t). $
The substitution $x=h(t)$ has a formal inverse since $h'(0)=1$, and $h'=Q/(1+t)^2$. To see that $A(h)=Z_0$, change variables in the coefficient residue for the series taking value $Z_0$ at $h$.
$ op("Res")_(t=0) (Z_0 h')/(h^(n+1)) dif t = [t^n] (1+t)^n/(1-t-t^2)^(n+1)
 =sum_(k=0)^n binom(n+k,k) binom(n+k,n-k). $
The last step expands in $t(1+t)$. This recovers the parametrization in \[1\]. Set $Z_(i+1)=(h/h') Z_i '$. Substituting the vectors on page 1 and clearing denominators gives
$ sum_i W_i (h) Z_i = 0 quad "for both" quad A_4 " and " A_3. $
Only three derivatives are needed. For example $Z_1=h (1+t)^2 (2t+3)(2t^2+2t+1)/Q^3$.

For a polynomial-only check, write $Z_i=M_i/Q^(2i+1)$ and start with $M_0=1+t$. Then
$ M_(i+1)=t(1-t-t^2)(1+t)(M_i ' Q-(2i+1) M_i Q'). $
Multiplication of each residual by $(1+t)^w Q^(2d+1)$ now reduces the test to a zero polynomial of degree at most $3w+6d+1$ before cancellation.

#sub[The square root for A137637]
For $B(x)=sum_(n>=0) b_n x^n$ write $y=x(1+x)^2$, $D=1-4y$, $H=1/(2x^2(1+x)^2)$. Then
$ B=(1+x)^2 sum_(k>=0) binom(2k+2,k)y^k = U_0 + V_0/sqrt(D),
 quad U_0=-H, quad V_0=H(1-2y). $
Indeed, $(1-2y)/sqrt(1-4y)$ has constant term 1, zero linear term and coefficient $2 binom(2k+2,k)$ at $y^(k+2)$ by the binomial theorem. Take the square root with constant term 1.

Set $U_(i+1)=x U_i '$ and $V_(i+1)=x(V_i '-(V_i D')/(2D))$. Direct rational simplification gives
$ (sum_i W_i U_i , sum_i W_i V_i ) = cases((48(1+x),0) & "for " B_5, (12,0) & "for " B_4.) $
Thus both residuals vanish at every required index. The companion script reproduces each rational identity exactly from the four displayed vectors.
 
#pagebreak()
#head[3. Minimum width for an entire family]
#key[Theorem 2.] Let $P in CC[x]$ satisfy $P(0)!=0$. Suppose $D=1-4x P^2$ is squarefree. Write $delta=deg D$, and let $e$ count the distinct roots of $P$. For $r>=0$ integral define
$ C(y)=2/(1+sqrt(1-4y)), quad F_r (x)=(P(x)^r C(x P(x)^2)^r)/sqrt(D). $
#shade[
The coefficients of $F_0$ have minimum recurrence width $delta$. For every $r>=1$ the minimum width is $w=delta+e$. At this width a recurrence exists of degree at most $delta floor(r/2)+1$.
]
#key[Application.] For $P=1+x$, $D$ has discriminant $-688$, so $delta=3$ and $e=1$. Row $r$ of A137634 has generating function $F_r$. Indeed, substituting $y=u/(1+u)^2$ in the coefficient residue gives
$ [y^k] (C(y)^r)/sqrt(1-4y) = [u^k](1+u)^(2k+r)=binom(2k+r,k), $
since $C=1+u$ and $sqrt(1-4y)=(1-u)/(1+u)$. Thus $[x^n]F_r=sum_(k=0)^n binom(2k+r,k) binom(2k+r,n-k)$. Row zero needs width 3 and every positive row needs width 4. In particular $F_2=B$.

#sub[Proof of the lower bound]
For $r>=1$ rationalize $C$ and expand $(1-sqrt(D))^r$ to write $F_r=U+V/sqrt(D)$ with $U,V$ rational and
$ V = N_0/(x^r P^r), quad N_0=2^(-r) sum_(i=0)^floor(r/2) binom(r,2i) D^i. $
If $L_p F_r$ is a polynomial, the irrationality of $sqrt(D)$ forces $L_p (V/sqrt(D))=0$. At a root of $D$ the leading local exponent of $V/sqrt(D)$ is $-1/2$. At a root of $P$ of multiplicity $m$ it is $-r m$, since $D=1$ and $N_0=1/2$ there. At these nonzero points each application of $theta$ reduces the exponent by one. The most singular term can cancel only if $W_d$ vanishes at that point. Hence $deg W_d>=delta+e$. For $r=0$, the same argument uses the roots of $D$ alone, and $2D theta F_0+x D' F_0=0$ attains the bound.

#sub[Proof of the upper bound]
Put $T=D op("rad")(P)$, using the product of the distinct monic linear factors of $P$, and $s=floor(r/2)$. By differentiation, $theta^i (V/sqrt(D))=N_i/(x^r P^r T^i sqrt(D))$, with
$ N_(i+1) = x T N_i ' - (r T + (r x T P')/P + i x T' + (x T D')/(2D)) N_i. $
The bracket is polynomial of degree at most $w$, so $deg N_i<=delta s+w i$. With $d=delta s+1$, choose $W_i$ of degrees at most $w$ to make $sum_(i=0)^d W_i N_i T^(d-i)=0$. There are $(w+1)(d+1)$ unknowns and at most $delta s+w(d+1)+1$ equations, leaving a nonzero solution. 

For this operator $L$, $L F_r=L U$ is rational. Its only possible finite poles are at zero and at roots of $P$. At each such point the local branch with $sqrt(D)=1$ at the point makes $F_r$ analytic by its original definition. The radical term is annihilated on both branches, so $L U$ is analytic there too. Hence it is a polynomial. Recover $p_j (z)=sum_i ([x^j]W_i)(z-j)^i$. This proves Theorem 2.

#pagebreak()
#head[4. Optimality for the two conjectures]
#sub[Why A137644 needs three lags]
In Section 2 the polynomial $Q$ has discriminant $-140$. The three critical values of $h$ at its roots are distinct and nonzero, as seen from
$ op("Res")_t (Q(t),t(1-t-t^2)-x(1+t))=4x^3-4x^2+36x-5, $
whose discriminant is $-686000$. None of the critical points is $-1$. At each, $Z_0$ has a simple pole and $(h/h') dif/(dif t)$ raises its order by two at every step. Thus $sum_i W_i (h) Z_i$ cannot be a polynomial in $h$ unless $W_d$ vanishes at all three critical values. This proves the lower bound. The vector $A_3$ attains it, and Theorem 2 does the same for $B_4$.

#sub[Why the coefficient degrees are minimal at these widths]
The residual of any width-3 recurrence for $A$ is a polynomial of degree at most two. Indeed, as $t$ tends to infinity, $h$ grows quadratically, $Z_0=O(t^(-2))$ and $(h/h') dif/(dif t)$ preserves this bound. The residual at $h$ is therefore $O(t^4)$. For $B$ at width 4 the residual equals $L U_0$ and is constant, since $U_0=O(x^(-4))$ at infinity and $theta$ preserves the bound.

For each row below form the square matrix with entry $n^i f_(n-j)$ in row $n$ and column $(j,i)$, ordered first by $j=0,...,w$ and then by $i=0,...,d$. The preceding bounds force every candidate of degree at most $d$ into its kernel. Integer elimination gives
#align(center)[
#table(columns: 6, align: center, inset: (x: 10pt, y: 4pt), stroke: (x: none, y: 0.4pt + rgb("#b0c6c2")),
  [Sequence], [$w$], [$d$], [Rows $n$], [Size], [Determinant mod 10007],
  [$a_n$], [3], [2], [3 to 14], [12], [6252],
  [$b_n$], [4], [3], [1 to 20], [20], [2702],
)]
Both matrices are nonsingular. The vectors on page 1 therefore achieve the least degrees at the minimum widths, completing Theorem 1.

#sub[Sources and verification]
#block[
#set text(size: 10.8pt)
#set par(leading: 0.61em, spacing: 0.92em)
\[1–3\] P. D. Hanna, OEIS entries #src("https://oeis.org/A137644")[A137644], #src("https://oeis.org/A137637")[A137637] and #src("https://oeis.org/A137634")[A137634]. The first two record Mathar's conjectures. See also the row formulas in #src("https://oeis.org/A137635")[A137635] and #src("https://oeis.org/A137636")[A137636], and V. Kruchinin's parametrization in \[1\].

\[4\] G. Fischer, jOEIS implementations of #src("https://github.com/archmageirvine/joeis/blob/c755e55be77837a322de6409756cbfa4df734678/src/irvine/oeis/a137/A137644.java#L14")[A137644 (2025)] and #src("https://github.com/archmageirvine/joeis/blob/dc04ec50c975f35c16f88ec7d2964bc069b326a0/src/irvine/oeis/a137/A137637.java#L12")[A137637 (2023)]. Reversing the list of lag polynomials and changing the overall sign gives $A_3$ and $B_4$ exactly.

For related methods see R. J. Mathar, #src("https://arxiv.org/abs/2109.02112")[_P-finite Recurrences From Generating Functions with Roots of Polynomials_], Example 2, and D. Dumitrașcu and L. Suciu, #src("https://arxiv.org/abs/2607.25160")[arXiv:2607.25160], p. 16, on singularities and width.

The file #raw("verify.py") checks the rational identities, discriminants and determinants and independently tests the two sums through index 200. Its #raw("construct_row") function implements the linear system of Theorem 2 for $P=1+x$. The finite tests supplement the identities.
]
