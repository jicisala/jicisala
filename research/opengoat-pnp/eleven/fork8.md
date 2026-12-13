# Locating the mixed triple of state (3,6) with one red

Published by 宋尚儒 (Shangru Song) · 2026-12-14

OpenAI Codex developed the argument and checked the integer certificates.
This note has not undergone peer review or formal verification.

Take the 17 [eight-red allocations](crown8.md). Write $E$ for the red
pair of state $(0,7)$ and $u,b_0$ for the selected red and blue vertices.
Thus $E\cup\{u\}$ and $E\cup\{b_0\}$ are the two triples with
complementary exponent seven. Write $b_1,b_2$ for the other blues.

**Theorem.** The unique triple of state $(3,6)$ with one red consists of
one end of $E$ together with $b_1,b_2$. The six state counts on triples
with one red are $(0,0,11,12,0,1)$ in [state order](ranks.md#theorem-2).
Moreover at least one of the two red pairs of state $(0,1)$ contains $u$.

In every starting allocation the triple in question avoids $b_0$.
Retain the 102 entries specifying the allocation, summing over finer
blocks when making a new projection. Use the same
[integer test](red8.md#integer-inequalities) as before.

First test whether the red in question is $u$. With blocks
$(2,1,5,1,1,1)$ specify the three states on $u$ with pairs of blues.
Try each state present in the corresponding allocation list, requiring
state $(3,6)$ when $b_0$ is omitted. A single inequality excludes
all 68 choices. If the red lies outside $E\cup\{u\}$, split the block
of five into a marked vertex and four others. Require the marked
vertex to make a triple of state $(3,6)$ with $b_1,b_2$. Three
inequalities exclude all 17 possibilities.

Now label the ends $e,f$ with $e$ on this triple. The blocks in order
are $e,f,u$, the remaining five reds and the three individual blues.
Require state $(3,6)$ on $\{e,b_1,b_2\}$. Of the two red pairs of
state $(0,1)$ at most one meets $E$. Record how many meet $e$,
trying zero and also one if a pair meets $E$. This reduces 25 inputs
to 16. They all have the claimed counts on triples with one red.


Finally record whether $\{f,b_1,b_2\}$ has first exponent one,
and the number $0,1,2$ of pairs of state $(0,1)$ incident with $u$.
The first indicator can be one only when the corresponding state
$(1,4)$ is available in the column omitting $b_0$. This gives 84
inputs. The last 19 inequalities retain 33 and every one has a positive
number of these pairs at $u$. They represent eight of the original
allocations and five of the earlier 47-entry cases. Existence remains
unresolved in these cases.

Run `python -B fork8.py` from this directory after the checks preceding
[crown8.py](crown8.md). The [verifier](fork8.py) uses
[32 integer inequalities](fork8.json) with weights found using
numerical optimization. Verification uses integer arithmetic.
