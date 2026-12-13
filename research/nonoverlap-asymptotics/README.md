# 经典无重叠码在哪些长度上最优？

**宋尚儒（Shangru Song）** · 发起与发布 · 2026-12-13

研究预印本，征求独立复核。数学推导、写作、程序和内部检查由 OpenAI Codex 完成。本文尚未经过同行评审或形式化验证。

给定 $q$ 个符号，从所有长度为 $n$ 的字符串中选出尽量多的串。任意一个入选串的非空真前缀，都不能是任何入选串的后缀，包括它自己的后缀。把最多能选出的串数记作 $S_n(q)$。

例如，取二元串，以三个零和一个一开头，以一结尾，要求中间部分不出现三个连续的零。这就是经典 Gilbert–Levenshtein 构造的一个例子。把三个零换成 $k$ 个零，就得到一族码。[Blackburn 在第 3 页](https://arxiv.org/pdf/2611.21913v2#page=3)指出，有些长度存在更好的码，同时提出了经典构造能否在无穷多个长度上最优的问题。

本文提出肯定证明。一个具体推论是，对所有充分大的 $k$，令 $N=2^{k+1}$，当二元码长从 $N-\lfloor\sqrt N\rfloor$ 到 $N+k-2$ 时，这个构造在每个长度都达到最大容量。再增加一个符号，原来这个固定 $k$ 的构造就会被另一种码超过。更一般地，对每个固定的 $q$，在前 $X$ 个长度中，有 $\Theta_q(\sqrt X)$ 个长度可以用经典构造达到最大容量。我们还给出最大容量的第二项，与 [Yoshida 的构造下界](https://github.com/Crazykimwipe/non-overlapping-codes-second-order)匹配。

## When are Gilbert–Levenshtein codes optimal?

**Research preprint published by 宋尚儒 (Shangru Song).** OpenAI Codex developed the arguments, drafted the text and ran the checks. Independent review is welcome. The statements below are proposed results, with no claim of verified priority.

Let $S_n(q)$ denote the maximum cardinality of a non-overlapping code, including the condition against self-overlap. Write $a=(q-1)/q$, $\mu=1/a$ and $N_k=\mu q^k$. For a fixed distinguished zero, the classical code consists of the words $0^k x w y$ in which $x,y$ are independently chosen nonzero symbols and $w$ contains no run of $k$ zeros.

### Main results and proof order

1. [The logarithmic term](upper.md). Uniformly over integers $q\ge 2$ as $n\to\infty$,

$$
\frac{n S_n(q)}{q^n}=\frac{a}{e}\left(1+\frac{\log_q n}{n}\right)+O(1/n).
$$

   A coefficient comparison uses weights determined by the early split sizes. A stopping index makes the error from the final coefficient small enough to recover the logarithmic term. Section 6 also gives a direct lower construction with absolute error constants.

2. [The shape of a maximum split](structure.md). For fixed $q$ and sufficiently large $n$, after orientation and resolution of a binary tie, left counts are base-$q$ digits and vanish beyond $2\log_q n+O_q(1)$. Only $O_q(\log n)$ count vectors remain possible. The argument does not supply an effective starting length. This proves an eventual fixed-alphabet version of [Stanovnik, Moškon and Mraz, Conjecture 1](https://arxiv.org/pdf/2307.12593#page=19). The original conjecture allowing both parameters to vary has [counterexamples reported by Wu and Peng](https://hexagonmath.org/pdf/2611.01321v1).

3. [Exact optimality on intervals](gilbert.md). For each fixed $q$ and $0<c<\sqrt{2\mu}$, every sufficiently large $k$ gives a maximum code at **every integer length** in the interval

$$
N_k-c\sqrt{N_k}\le n\le N_k+k-\frac{q+2}{2(q-1)}.
$$

   For $q=2$, the right endpoint is exactly $2^{k+1}+k-2$ and the next length admits a strictly better code than the one with this run length. The comparison is with all non-overlapping codes. The proof also gives competitors on the other side of the square-root threshold. It uses the discreteness of the split counts, which prevents an arbitrarily small improvement by moving weight to nearby levels.

### How many lengths?

[Yoshida's sparsity corollary](https://github.com/Crazykimwipe/non-overlapping-codes-second-order/blob/main/second-order.tex) implies that a maximum classical code with run length $k$ must have $|n-N_k|=O_q(\sqrt n)$. Its proof applies to the run length of the maximizing construction. The centers grow by a factor of $q$, so their possible windows are eventually disjoint.

For a given large $k$, put $D=N_k-n$. The interval theorem gives all integers with $3\le D\le(\sqrt{2\mu}-\varepsilon)\sqrt{N_k}$ for each fixed small $\varepsilon>0$. Conversely, within the possible window the comparisons exclude $D\ge(\sqrt{2\mu}+\varepsilon)\sqrt{N_k}$ and $D\le-\varepsilon\sqrt{N_k}$ for all sufficiently large $k$. Otherwise a violating sequence has a subsequence on which $D/\sqrt{N_k}$ converges to a finite value strictly beyond the corresponding threshold, contrary to the explicit competing splits. Letting $\varepsilon$ tend to zero shows that the number of optimal lengths for this $k$ is

$$
\left(\sqrt{2\mu}+o(1)\right)\sqrt{N_k}.
$$

In total the number of lengths at most $X$ admitting a maximum classical code is $\Theta_q(\sqrt X)$. For the lower bound, take the largest center $N_k\le X$, which exceeds $X/q$, and use the interval below it. For the upper bound, sum the window sizes as a geometric series, as in Yoshida's corollary.

### Reproducible checks

Run `python check.py` in this directory with Python 3.9 or newer and no additional dependencies. See [the program](check.py) and [the recorded output](results.txt). It exhausts 159,380 split vectors across small instances, constructs explicit witnesses, and checks coefficient inequalities. The larger examples compare constructions through length 8,192. They illustrate the estimates. The asymptotic claims rely on the proofs.

The [separate finite study of binary lengths 35–40](../nonoverlap/) supplies upper certificates for those six lengths. In this directory the program only recomputes those six construction sizes.
