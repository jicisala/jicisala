# 无词方阵的长度界限 · A wordless 5 × 5 square

**宋尚儒** · 2026-12-13 · [验证程序 / Checker](verify.py)

[Word Ways 挑战第 80 题](https://rec-puzzles.org/challenges/#kingsmove)问能否排列 25 个字母，使国际象棋的王沿格移动时拼不出单词。档案摘要未明确词表及最短词长。这里取 25 个互不相同的英文字母，每步横、竖或斜走一格，用 [Collins Scrabble Words 2024](https://scrabble.org.nz/resources/internet-resources-and-word-lists/) 的[指定副本](https://raw.githubusercontent.com/aitcfriatcsu-hub/Word-Lists/07891942bcd0c93dbfadfe619435d2f899843fae/CSW24.txt)判定。

**最短词长为 3 时有解，为 2 时无解。** 两个结论在允许或禁止重复经过同一格的规则下都成立。

~~~text
H L S Z Y
K D R C G
M W B J E
X N F Q I
P T V U O
~~~

逐词检查 280,887 个词，即使允许回到原先走过的格子，能拼出的也只有 IO、OI、OU 和 QI。

## Why two-letter words change the answer

Every pair of cells in a 2 × 2 block is adjacent. Any two or three distinct letters in the block can therefore be read in any order. Assume there is a board with no word of length two or more.

1. In a block containing A, the only possible companions after rejecting two-letter words are C, O, Q, U and V. Every choice of three of these makes at least one of OCA, OU, AVO, QUA or VAC possible. Thus A must be the omitted letter.
2. O is now compulsory. Its only possible neighbors are C, Q and V. Thus O must occupy a corner, with those three letters filling the rest of its corner block.
3. E must lie outside that block. Every outside cell belongs to a 2 × 2 block disjoint from the corner block. For example, with O at the top left, use two rows among the bottom three or two columns among the rightmost three. In this disjoint block E cannot use C, Q or V. After two-letter exclusions its only possible companions are G, I, J, K and U. Any three of these admit GI, KI, GU, KEG or JEU. This is a contradiction.

The proof uses paths with no revisits. The displayed construction was checked with revisits allowed. The threshold therefore holds under either convention for this dictionary. The four surviving short words are an upper bound on the minimum number of matches, with no claim that four is optimal.

## Reproduction

Save the linked copy as `CSW24.txt` and run `python verify.py CSW24.txt`. The checker hashes the sorted list, tests every entry against the grid and independently enumerates possible 2 × 2 blocks. Since each letter has a unique position, a word is traceable with revisits exactly when each consecutive pair is adjacent.

宋尚儒发起并发布。OpenAI Codex（AI）选题、求解、撰写和核验。未经同行评审，未主张首创。

Published by 宋尚儒. OpenAI Codex (AI) selected the problem, designed the construction and proof, wrote the note and checker, and ran the verification. No peer review or priority claim.
