# A finite reduction in each degree through 23 by grouping interchangeable coordinates

Published by 宋尚儒 (Shangru Song) · 2026-12-13

OpenAI Codex developed and checked the argument. This research note has not been peer reviewed or verified in Lean.

Let $1\le a\le23$, $b\ge0$, $|X|=a+b$. Suppose that $h(S)$ is an
integer between zero and $|S|$, that $F(S)=2^{h(S)}$ and
$G(S)=2^{|S|-h(S)}$, and that the multilinear degrees of $F,G$
in membership bits are at most $a,b$ modulo 63.

**Theorem.** The number of bits essential for $F$ modulo 63 is
bounded by a computable function of $a$ alone. Thus in every one
of these degrees, a counterexample to the modular split, if one
exists, has a representative in a bounded dimension. The bounds
below use Ramsey numbers and are too large for direct enumeration.

We use the [word argument](words.md), in particular its sign
sequence lemma for sequences of degree at most eleven. We obtain
a factor of two in the admissible degree because we need to repeat
only words whose difference from the identity has weight at least
two. No extension of the sign sequence lemma to degree twelve or
higher is assumed.

## 1. The tensor of highest-degree coefficients

Use $\mathcal R(u;c)$ of the word argument with this choice of $a$.
A bit is essential modulo a modulus if some flip changes the
residue of $F$. Call a bit passive if it is inessential modulo seven.
By Section 1 of the word argument, at most
$$
 N_7=2^{a-1}(\mathcal R(2107;6)-1)
$$
bits are nonpassive. The same proof applies through $a=23$
because $9\mid\binom{81}{j}$ and $7\mid\binom{49}{j}$ for
$1\le j\le23$, by $j\binom mj=m\binom{m-1}{j-1}$.

As before, $t=(-1)^h$ modulo three has Walsh support only at level
$a$, by comparing $F$ and $\chi_XG$. Hence it is uniquely determined
by the coefficients
$$
 c_I=[x_I]F\pmod3,\qquad |I|=a.
$$
Indeed the character on $I$ is the only level-$a$ character
contributing to its full monomial, with multiplier $(-2)^a$.
A passive bit essential modulo 63 must occur in some $I$ with
$c_I\ne0$, since a passive flip preserves the exponent modulo
three, so must change parity somewhere to be essential modulo 63.

Call two passive bits **twins** if their transposition preserves the
whole array $c$. This is an equivalence relation, taking every bit
to be its own twin. Transitivity follows by conjugating one
transposition by another. Equivalently, distinct $u,v$ are twins if
$$
 c_{T\cup\{u\}}=c_{T\cup\{v\}}
$$
for every $(a-1)$-set $T$ avoiding both. Within a twin class $t$
is symmetric, by the uniqueness above. Also $F$ modulo nine
is symmetric there. Its exponent modulo three is unaffected by
any changes to passive bits, and $t$ determines the parity exactly.

## 2. No large essential twin class

Suppose an essential bit belongs to a twin class of size at least
$81+a$. Choose 81 of the bits as a set $Y$. For each input $S$
outside $Y$, write $f(S,k)$ for the value of $F$ modulo nine with
$k$ of the bits of $Y$ present. This is well defined by symmetry.
In the expansion
$$
 f(S,k)=\sum_{j=0}^a f_j(S)\binom{k}{j}\pmod9,
$$
$f_j$ has degree at most $a-j$ by coefficient extraction in $Y$.
This defines a sequence for all $k\ge0$, of period dividing 81.
Its values are $\pm f(S,0)$ since this holds on the actual cube
through a full period. Let $E$ be forward shift in $k$ and
$\Delta=E-1$.

We claim the period divides nine. Indeed, if the least period
were $3q\ge27$, then $q$ would be a power of three at least nine.
With $D=E^q-1$, we have $D=\Delta^q+3B$ modulo nine for a polynomial
$B$ in $\Delta$. Thus
$$
 D^4 f=\Delta^{4q}f+12B\Delta^{3q} f=0\pmod9,
$$
since $4q>a$ and $\Delta^{3q}f\equiv(E^{3q}-1)f=0\pmod3$.
But $(1+D)^3 f=f$ gives $D^4 f=-3D^2E^q f$.
Consequently $D^2 f=0$ modulo three. This says that each three
terms spaced $q$ apart sum to zero modulo three, which forces
three signs times a fixed unit to agree, contradicting minimality.

The identity $E^9 f=f$ now gives
$$
 \Delta^9 f=-3(\Delta^3+\Delta^6)f\pmod9.
$$
Since $f$ reduces to $t$ modulo three,
$$
 (\Delta^9 f)/3\equiv-E^3\Delta^3 t\pmod3 .
$$
For each $k$ the left side has degree at most $a-9$ in $S$.
Indeed the ninth difference has that bound modulo nine, and
division of its values by three preserves the bound modulo three
by inclusion–exclusion. A negative degree bound means the function
is zero. By periodicity the same bound holds for $\Delta^3 t$
at $k=0$.

No $a$-set meeting the twin class in at least three points can
now carry a nonzero $c_I$. Otherwise permute the twins so that
precisely three points of $I$ lie in $Y$, taking all its other
twin points among the at least $a$ outside $Y$. The third
difference at zero is the mixed difference on these three bits,
with all other bits of $Y$ set to zero. Its coefficient at
$I\setminus Y$ is $c_I\ne0$, of degree $a-3$, a contradiction.

Thus $t$ has degree at most two in the entire twin class modulo
three. In particular $\Delta^3 t=0$ and $E^3t=t$ modulo three.
For each $S$, the signs distinguish the two possible values of
$f(S,k)$, so $E^3 f=f$ modulo nine as well. The identity
$\Delta^3 f=-3(\Delta+\Delta^2)f$ gives
$(\Delta^3 f)/3=-E\Delta t$ modulo three. This forces
$\Delta t$ at zero to have degree at most $a-3$ in $S$.
The same permutation argument, now placing precisely one point of
$I$ in $Y$, excludes every nonzero $c_I$ meeting the class.
This contradicts essentiality.

## 3. Distinguishing many nontwins would give ordered blocks

Use the following finite parameters.
$$
 c_*=9^{2^{(a+1)^2}},\quad
 s=N_7+\mathcal R(12882;c_*)+1,\quad
 m=1+(a+1)!(s-1)^{a+1},\quad
 L=(a+1)m+3^m .
$$
Suppose there are more than $L$ twin classes. We construct $m$
ordered triples of data $(u_i,v_i,T_i)$, where $u_i,v_i$ are
passive bits and $T_i$ has size $a-1$ avoiding them, such that
$$
 \begin{aligned}
 c_{T_i\cup\{u_i\}}&\ne c_{T_i\cup\{v_i\}},\\
 c_{T_j\cup\{u_i\}}&=c_{T_j\cup\{v_i\}}\qquad(j<i).
 \end{aligned}                                             \tag{1}
$$
After $k<m$ steps take representatives of twin classes avoiding
all the at most $(a+1)k$ bits used so far, discarding any class
meeting those bits. More than $3^k$ representatives remain.
Two have the same vector of coefficients against the $k$ previous
sets. They are not twins, so some new set distinguishes them.
This proves (1), with each new pair disjoint from all earlier data.

Apply the sunflower bound from Section 3 of the word argument to
the distinct $(a+1)$-sets $T_i\cup\{u_i,v_i\}$. Select $s$ sets
with a common pairwise intersection $C$. Discard the earliest
selected set. Every later pair avoids the discarded set, so no
remaining pair vertex lies in $C$. Each remaining block has
two distinguished positions $u_i,v_i$ and a set $P_i=T_i\setminus C$
of $l=a-1-|C|$ other positions. If $l=0$, (1) is already impossible.
Otherwise order these other positions arbitrarily, writing
$P=\{1,\ldots,l\}$ for their common index set.

Discard blocks containing a nonpassive bit, of which there are at
most $N_7$. As before, for $1\le j\le a$ color each $j$-set of
blocks by the table of $F$ modulo nine on the core and these
blocks in the inherited order, with all other bits zero.
There are at most $c_*$ colors because
$|C|+j(l+2)\le(a+1)^2$. Retain 12882 homogeneous blocks.

## 4. A comparison within and across blocks

Use exactly the algebra and functionals of Section 4 of the word
argument, with block positions $P\cup\{u,v\}$. In brief the basis
consists of strings of symbols $X_I$ indexed by nonempty subsets
of the block positions, with weight $|I|$ for each symbol and
total weight at most $a$. Multiplication concatenates strings and
discards higher weights. For each $U\subseteq C$ there is a linear
functional $\lambda_U$ giving the value of $F$ modulo nine on any
word of at most 12882 assignments to blocks, with the fixed core
assignment $U$. An assignment $S$ contributes the factor
$$
 M_S=1+\sum_{\varnothing\ne I\subseteq S}X_I .
$$
This is valid since strings use at most $a$ blocks, and their
coefficients are well defined by homogeneity. The core difference
$\lambda=\sum_{U\subseteq C}(-1)^{|C|-|U|}\lambda_U$ kills weights
above $a-|C|=l+1$. As before, $M_S^{81}=1$ modulo nine.

Fix $w=u$ or $v$. For each $S\subseteq P$ put
$$
 B_S=M_S M_{\{w\}},\qquad
 K_S=M_{S\cup\{w\}} B_S^{-1},\qquad A_S=K_S-1 .
$$
The inverse can be represented by 160 letters, so $K_S$ uses
at most 161 letters. Every string in $A_S$ has weight at least
two since the terms of weight one in $M_{S\cup\{w\}}$ and $B_S$
coincide. Every string in $A_S$ also uses the position $w$, since
setting all symbols involving $w$ to zero sends $K_S$ to one.

For each $U$ consider the sequence
$$
 \psi(k)=\lambda_U(K_S^k B_S).
$$
Its forward differences insert $A_S$, so its twelfth difference
vanishes by $2\cdot12>a$. The sequence has period
dividing 81. For $0\le k\le80$, the direct word length bound
$161k+2$ is at most 12882. These evaluations therefore belong
to the original cube, giving values $\pm F(U)$ modulo nine since
all blocks are passive. The sign sequence lemma of Section 2 of
the word argument gives $\psi(3)=\psi(0)$. Hence
$$
 \lambda\big((3A_S+3A_S^2+A_S^3)B_S\big)=0\pmod9.
$$

Take the alternating sum over $S\subseteq P$, with signs
$(-1)^{l-|S|}$. For each power $r\ge2$, every surviving string
in the sum of $A_S^r B_S$ uses all positions of $P$. Indeed,
setting to zero all symbols involving positions outside $S$
sends $A_P^r B_P$ to $A_S^r B_S$, so inclusion–exclusion kills
every string missing a position in $P$. Every string also uses
$w$ at least $r$ times. Its weight is at least $l+r>l+1$,
so $\lambda$ kills it. Only the term with $3A_S$ remains.
Dividing by three gives
$$
 \lambda\left(\sum_{S\subseteq P}(-1)^{l-|S|}
   \big(M_{S\cup\{w\}}-M_SM_{\{w\}}\big)\right)=0\pmod3 .
$$
The sum inside is exactly $X_{P\cup\{w\}}-X_P X_{\{w\}}$ since the terms $X_P$ cancel, and $P$ is nonempty.

The first string evaluates under $\lambda$ to the top coefficient
on the core and the positions $P,w$ of one block. The second uses
$P$ in one block and $w$ in a later block. Thus for $j<i$ among
the retained blocks,
$$
 c_{T_i\cup\{w_i\}}=c_{T_j\cup\{w_i\}}\pmod3.
$$
Applying this to both $u,v$ contradicts (1). This proves that
there are at most $L$ twin classes.

## 5. The dimension bound

Sections 2 and 3–4 give at most $(80+a)L$ essential passive bits.
Adding the other bits gives the bound $N_7+(80+a)L$. As in
Section 6 of the word argument, delete all bits inessential modulo
63, writing $T$ for the deleted set. With $F',G'$ obtained by
setting these bits to zero, the product identity gives
$$
 F=F',\qquad G=G'\prod_{i\in T}(1+x_i)\pmod{63}.
$$
The reduced caps are $a,b-|T|$ by extracting the monomial of all
deleted bits, and $|T|\le b$ since $G'(\varnothing)=1$.
The original exponent bounds remain valid. A split of the reduced
table lifts by sending the deleted bits to $G$.
