#let title = "Coefficients of powers of a product of signed linear forms"
#let who = "宋尚儒"
#set document(title: title, author: who, date: datetime(year: 2026, month: 12, day: 13))
#let teal = rgb("#08665e")
#let ink = rgb("#152335")
#let soft = rgb("#485c6c")
#set page(paper: "a4", margin: (left: 55pt, right: 55pt, top: 64pt, bottom: 62pt))
#set text(font: ("Libertinus Serif", "Microsoft YaHei"), size: 12pt, fill: ink, lang: "en")
#set par(justify: true, leading: 0.65em, spacing: 1.08em)
#show math.equation.where(block: true): set block(above: 1.06em, below: 1.06em)
#show link: set text(fill: teal)
#let hd(body) = block(above: 14pt, below: 9pt, text(size: 17pt, weight: "bold", fill: ink, body))
#let sub(body) = block(above: 12pt, below: 7pt, text(size: 13pt, weight: "bold", fill: teal, body))
#let key(body) = text(fill: teal, weight: "bold", body)
#let shade(body) = block(width: 100%, above: 10pt, below: 10pt, fill: rgb("#eff6f5"), inset: (x: 12pt, y: 10pt), body)
#let mo = "https://mathoverflow.net/questions/413703/a-generalization-of-the-difference-of-squares-identity"
#let src(url, body) = link(url, underline(stroke: 0.4pt + teal, offset: 2pt, body))

#block(width: 100%, below: 10pt)[
  #set par(leading: 7pt)
  #text(size: 25pt, weight: "bold")[Coefficients of powers of a product \ of signed linear forms]
]
#text(size: 12pt, fill: teal, weight: "bold")[#who] #h(8pt) #text(size: 10.5pt, fill: soft)[13 December 2026 #h(5pt) / #h(5pt) Research note, version 1.1]
#v(3pt)
#key[Abstract.] PalmTopTigerMO conjectured a formula for the coefficient of a monomial involving four variables in a product over all choices of signs \[1\]. We prove the proposed terminating $""_7 F_6 (1)$ formula for every positive integral power of the four-variable product. The proof separates a double sum by a finite summation identity. A convolution then gives a symmetric five-variable formula, and a logarithmic expansion covers arbitrary support.

#hd[1. The coefficient formula]
For $n >= 3$ define
$ Q_n (x) = product_(epsilon in {plus.minus 1}^(n-1)) (x_n + sum_(i=1)^(n-1) epsilon_i x_i). $
Changing the sign of any of the first $n-1$ variables permutes the factors. Changing the last sign also negates every factor, an even number of sign changes. Interchanging $x_n$ and another variable requires negating $2^(n-2)$ factors to restore the convention that $x_n$ has coefficient $+1$. Thus $Q_n$ is even in each variable and symmetric. Setting any one variable to zero gives $Q_(n-1)^2$ for $n>=4$.

#key[Theorem 1.] Let $k>=1$ be an integer, $N=4k$, and $lambda=(a,b,c,d)$ a tuple of nonnegative integers summing to $N$. Write $(z)_r=product_(j=0)^(r-1)(z+j)$, with $(z)_0=1$. Put
$ u=(1-N)/2, quad h=u-1, quad s=u+k, quad
  B(lambda)= N!/ (product_(i=1)^4 lambda_i !) dot (u)_N/(product_(i=1)^4 (u)_(lambda_i)). $
Then $T_k (lambda)=[x_1^(2a) x_2^(2b) x_3^(2c) x_4^(2d)] Q_4 (x)^k$ is given by
#shade[
$ T_k (lambda) = B(lambda) sum_(r=0)^(min(a,b,c,d))
 ( (h)_r (1+h/2)_r (-k)_r ) / (r! (h/2)_r (s)_r)
 product_(i=1)^4 ((-lambda_i)_r)/((u+lambda_i)_r). $
]
The upper bound is at most $k$, and the denominators never vanish. The displayed sum is exactly the very-well-poised series in \[1\], with $h$ equal to its $Lambda$. Its falling factorial with step two satisfies $product_(j=0)^(r-1)(N-1-2j)=(-2)^r (u)_r$, so the powers of $-2$ cancel in the prefactor.

#key[Scope.] For a monomial in at most four variables of $Q_n$, $n>=4$, take $k=2^(n-4)$ and append zeros as needed. If any entry vanishes, only $r=0$ survives, proving the conjectures for two and three positive entries as well. For $n=3$, $Q_3=(x_1^2+x_2^2-x_3^2)^2-4x_1^2 x_2^2$ gives the same prefactor with $N=2$ and three entries. The case $n=2$ is the ordinary difference of squares.

#v(1fr)
#text(size: 10pt, fill: soft)[*Disclosure.* Published by #who. OpenAI Codex (AI) selected the problem, developed the proofs, wrote the text and code, and ran the checks. This note has not undergone peer review.]

#pagebreak()
#hd[2. Proof of Theorem 1]
#sub[Pairing the variables]
Set $(A,B,C,D)=(x_1^2,x_2^2,x_3^2,x_4^2)$ and $U=A+B-C-D$. Grouping the eight linear factors into differences of squares gives the quadruple quad identity \[3\]
$ Q_4 = product_(sigma,tau in {plus.minus 1}) ((x_1+sigma x_2)^2-(x_3+tau x_4)^2)
       = (U^2-4A B-4C D)^2-64 A B C D. $
Here and below the letter $B$ alone denotes $x_2^2$, while $B(lambda)$ denotes the prefactor. Write $X=(4A B)/U^2$, $Y=(4C D)/U^2$. Then $Q_4^k=U^N ((1-X-Y)^2-4X Y)^k$. We claim that
$ ((1-X-Y)^2-4X Y)^k =
  sum_(i+j<=2k) ((-2k)_(i+j) (s)_(i+j))/((s)_i (s)_j i! j!) X^i Y^j. $
Indeed, choose $r$ copies of $-4X Y$ and expand the remaining power of $1-X-Y$. The contribution to the coefficient of $X^i Y^j$ is
$ binom(k,r) (-4)^r ((-2k+2r)_(i+j-2r))/((i-r)! (j-r)!). $
Since $(-2k)_(2r)=4^r (-k)_r (s)_r$, the coefficient for $i+j<=2k$ is
$ ((-2k)_(i+j))/(i! j!) sum_(r=0)^(min(i,j)) ((-i)_r (-j)_r)/((s)_r r!)
   = ((-2k)_(i+j))/(i! j!) dot (s)_(i+j)/((s)_i (s)_j). $
The last equality is Chu-Vandermonde, proved in Section 3. Higher degrees are absent.

#sub[Extracting two coupled indices]
For fixed $i,j$ put $l=i+j$. The remaining coefficient from $U^(N-2l)$ is
$ (-1)^(c+d) (N-2l)! / ((a-i)! (b-i)! (c-j)! (d-j)!). $
The ranges are $0<=i<=min(a,b)$ and $0<=j<=min(c,d)$, which imply $l<=2k$. Using $N!/((N-2l)!)=4^l (-2k)_l (u)_l$ and collecting terms gives
$ T_k (lambda) = (-1)^(c+d) N!/(a! b! c! d!) sum_(i,j) W_(a b) (i) W_(c d) (j) R(i,j), $
where
$ W_(a b) (i) = ((-a)_i (-b)_i)/((u)_i i!), quad
  R(i,j) = ((s)_(i+j) (u)_i (u)_j)/((u)_(i+j) (s)_i (s)_j). $

#sub[Separating the indices]
Apply the terminating Dougall identity of Section 3 with parameters $(h,-k,-i,j)$. It gives
$ R(i,j) = sum_(r=0)^(min(i,j,k)) ((h)_r (1+h/2)_r (-k)_r)/((h/2)_r (s)_r r!)
             dot (-i)_r/(u+i)_r dot (-j)_r/(u+j)_r. $
The two final factors depend on $i$ and $j$ separately. All sums are finite, so we can sum first over $i$ and $j$ for each $r$. The two resulting sums have the same form.

#pagebreak()
#hd[3. Evaluation of the finite sums]
For $r<=min(a,b)$, shift $i=r+t$ and apply Chu-Vandermonde. With $V_(a b)=(u)_(a+b)/((u)_a (u)_b)$, this yields
$ sum_i W_(a b) (i) (-i)_r/(u+i)_r
  &= (-1)^r ((-a)_r (-b)_r)/(u)_(2r)
     sum_(t=0)^(min(a,b)-r) ((r-a)_t (r-b)_t)/((u+2r)_t t!) \
  &= (-1)^r ((-a)_r (-b)_r)/(u)_(2r) dot (u+b+r)_(a-r)/(u+2r)_(a-r) \
  &= (-1)^r V_(a b) ((-a)_r (-b)_r)/((u+a)_r (u+b)_r). $
The sum vanishes when $r>min(a,b)$. Replacing $a,b$ by $c,d$ gives the other factor, so the two signs cancel. Since $1-u-N=u$, reversing the last $c+d$ factors of $(u)_N$ gives
$ (u)_N=(u)_(a+b)(-1)^(c+d)(u)_(c+d). $
Thus $(-1)^(c+d) V_(a b) V_(c d)=(u)_N / (product_(q=1)^4 (u)_(lambda_q))$. Substitution proves Theorem 1. #h(1fr) $square.stroked$

#sub[Two classical identities used above]
We give proofs to make the argument valid directly at the terminating parameters. Both equalities are identities of rational functions, specialized only where their displayed denominators are nonzero.

#key[Chu-Vandermonde \[4\].] For an integer $m>=0$,
$ sum_(r=0)^m ((-m)_r (b)_r)/((c)_r r!) = (c-b)_m/(c)_m. $
Compare the coefficients of $z^m$ in $(1-z)^(-c)(1+z/(1-z))^(-b)=(1-z)^(b-c)$, expanding the second factor on the left first, and multiply by $m!/(c)_m$.

#key[Terminating Dougall sum \[5\].] Let $u=1+h$ and let $m$ be a nonnegative integer. Then
$ D_m (h,b,c) := sum_(r=0)^m (h+2r)/h dot ((h)_r (b)_r (c)_r (-m)_r)/(r! (u-b)_r (u-c)_r (u+m)_r)
  = ((u)_m (u-b-c)_m)/((u-b)_m (u-c)_m). $
For the application, $(h+2r)/h=(1+h/2)_r/(h/2)_r$. With $b=-k,c=-i,m=j$, the right side becomes $((u)_j (s+i)_j)/((s)_j (u+i)_j)=R(i,j)$.

#key[Proof.] Induct on $m$, starting at zero. For generic $h,c$, multiply both sides by $(u-b)_m$ to get polynomials in $b$ of degree at most $m$. At $b=-j$ with $0<=j<m$, the original sum equals $D_j (h,-m,c)$ by symmetry. Its proposed value is also invariant under interchanging $j,m$, by $(z)_m (z+m)_j=(z)_(m+j)$. Induction gives $m$ points of agreement.

At $b=h+m$ only $r=m$ survives after cancellation, since $(u-b+r)_(m-r)$ vanishes for $r<m$. Using $(h+m)_m/(u+m)_m=(h+m)/(h+2m)$, both polynomials give $(-1)^m ((u)_m (c)_m)/(u-c)_m$. This proves the identity. #h(1fr) $square.stroked$

#pagebreak()
#hd[4. Five variables and arbitrary support]
#sub[A symmetric five-variable convolution]
Let $t>=1$ be an integer. Take five nonnegative half-exponents summing to $8t$, and single out two of them as $a,b$. Write $nu$ for the remaining triple and $z$ for its variables. Fix the sign of $x$ in $Q_5 (x,y,z)$ to be positive. Grouping by the sign of $y$ gives
$ Q_5 (x,y,z)^t = Q_4 (x+y,z)^t Q_4 (x-y,z)^t. $
For each triple $0<=beta<=nu$ (coordinatewise), set $gamma=nu-beta$, $m=4t-|beta|$ and $l=4t-|gamma|$, where $|beta|$ is the sum of its entries. Omit terms with $m<0$ or $l<0$. Then $m+l=a+b$. Define
$ K_b (m,l)=sum_(j=0)^(2b) (-1)^j binom(2m,2b-j) binom(2l,j), $
taking out-of-range binomial coefficients as zero. This is the coefficient of $x^(2a)y^(2b)$ in $(x+y)^(2m)(x-y)^(2l)$. Thus the coefficient of $x^(2a)y^(2b)z^(2nu)$ is
#shade[
$ sum_(beta) T_t (m,beta) T_t (l,gamma) K_b (m,l). $
]
Here $T_t (m,beta)$ means that the triple supplies the last three arguments. Interchanging $x,y$ leaves the kernel polynomial unchanged because $2l$ is even. All ten unordered pairs give the same coefficient, so averaging these ten explicit expressions makes the symmetry manifest. For support five in $Q_n$, take $t=2^(n-5)$.

#sub[A finite formula in every dimension]
For $Q_n^p$ with $p>=1$ integral put $N=p 2^(n-2)$. Choose any one variable, set it to $1$, and denote the remaining variables by $z$ and their half-exponents by $mu$. The missing half-exponent is $N-|mu|>=0$. Write $beta! = product_i beta_i !$ and put
$ w_beta = -2N ((2|beta|-1)!)/((2beta)!) quad (0!=beta<=mu). $
Sum over nonnegative integers $m_beta$ indexed by the nonzero vectors $beta<=mu$. The desired coefficient is
$ C(mu)= sum_(sum_beta m_beta beta=mu) product_(0!=beta<=mu) (w_beta^(m_beta))/(m_beta !). $
Indeed, expand the formal logarithm of $product_epsilon (1+epsilon dot z)^p$ over all $2^(n-1)$ sign vectors. A power containing any odd exponent cancels in the sign sum. At $z^(2beta)$ the logarithm contributes $-2N$ times the multinomial coefficient $(2|beta|)!/((2beta)!)$ divided by $2|beta|$. Exponentiating gives the stated expression. Homogeneity recovers the omitted exponent. Averaging over the omitted variable makes the formula symmetric. This uses the sign filter of \[6\]. For $p=1$, the product is a specialization of the group determinant of $(bb(F)_2)^(n-1)$, retaining the identity and the standard basis elements. The same even-exponent condition appears in the zero-sum partitions of \[7\].

#pagebreak()
#hd[5. Examples and checks]
#sub[Four summands for a degree-8192 product]
A computation in \[8\] asks for the coefficient of $b^12 c^8 d^6$ in $Q_4 (1,b,c,d)^1024$. By homogeneity this is $T_1024 (4083,6,4,3)$. Only $r=0,1,2,3$ contribute. Cancel the long factors before performing any arithmetic, using $(u)_4096/(u)_4083=(u+4083)_13$. The result agrees with the earlier calculation in \[8\].
#shade[
#align(center)[$-841854147465097693828672676093256048820224$]
]
For a smaller example, $T_1 (1,1,1,1)=-40$. In $Q_5$, the only positive half-exponent tuples up to permutation are $(4,1,1,1,1)$, $(3,2,1,1,1)$, and $(2,2,2,1,1)$. Their coefficients are $-752$, $928$, and $-1520$, respectively.

#sub[Independent arithmetic checks]
The companion program `verify.py` multiplies the original linear forms over the integers. Separately, it evaluates the general formula by applying the Euler derivative in the variables $z_i^2$ to the exponential in Section 4. With $C(0)=1$, the recurrence is
$ |mu| C(mu)=-N sum_(0!=beta<=mu) ((2|beta|)!)/((2beta)!) C(mu-beta). $
The program compares all ordered tuples for $Q_3$, $Q_4^k$ with $1<=k<=8$, $Q_5^t$ with $t=1,2$, and $Q_6$, a total of 43,055. It also checks Theorem 1 for those four-variable cases and all ten pair choices for each five-variable permutation class. These finite checks supplement the proofs.

#sub[Attribution and references]
#block[
#set text(size: 10.8pt)
#set par(leading: 0.58em, spacing: 1em)
The conjectured series is due to PalmTopTigerMO \[1, 2\]. Reference \[2\] relates two hypergeometric expressions. Sections 2 and 3 derive the series directly from the polynomial. The #src("https://lefttosolve.com/p/mo-413703")[Lean statement indexed under the same question] as of 13 December 2026 concerns symmetry and evenness for $n=3,4$. It makes no coefficient assertion. No priority claim is made.

\[1\] PalmTopTigerMO. #src(mo)[A generalization of the difference of squares identity]. MathOverflow 413703, 2022. #src("https://mathoverflow.net/posts/413703/revisions")[Revision 24], 10 July 2025, states the four-variable conjecture.

\[2\] PalmTopTigerMO. #src("https://mathoverflow.net/a/488402")[Answer on symmetrizing a balanced hypergeometric series]. MathOverflow 440406, 2025.

\[3\] N. J. Wildberger. #src("https://mathoverflow.net/a/341718")[Answer on a polynomial defined recursively by a resultant]. MathOverflow 337088, 2019.

\[4\] NIST Digital Library of Mathematical Functions. #src("https://dlmf.nist.gov/15.4.E24")[Equation 15.4.24, Chu-Vandermonde identity].

\[5\] W. Zudilin. #src("https://arxiv.org/pdf/math/0311195#page=4")[On a combinatorial problem of Asmus Schmidt]. _Electronic Journal of Combinatorics_ 11 (2004), R22, Proposition 1, equation (7).

\[6\] R. Stanley and te4. #src("https://mathoverflow.net/questions/456340/a-symmetric-function-related-to-sums-of-square-roots")[A symmetric function related to sums of square roots]. MathOverflow 456340, question and answer, 2023.

\[7\] X. Wang and H. Zhang. #src("https://arxiv.org/abs/2605.05117")[On immanants of Cayley tables]. arXiv:2605.05117, 2026, Theorem 2.1.

\[8\] PalmTopTigerMO and Akku14. #src("https://mathematica.stackexchange.com/questions/263153/out-of-memory-when-computing-a-coefficient-of-a-large-symmetric-polynomial")[Out of memory when computing a coefficient of a large symmetric polynomial]. Mathematica Stack Exchange 263153, question and answer, 2022.
]
