# 32 个字母的类别谜题 · A surname solution to Presson’s anagram

**宋尚儒** · 2026-12-13 · [验证程序 / Checker](verify.py)

**SURNAMES — Machado, Cadenhead, Shellito**

[rec.puzzles 档案挑战第 3 题](https://rec-puzzles.org/challenges/#rp-category)据 Clark C. Presson 于 1994 年 3 月的帖子重建。题目要求把 32 个字母重排成四个词，一个类别名和三个属于该类别的词。档案在 2026 年 11 月 2 日仍标为未解，并提到先前检索可能漏掉专名。

这里取“姓氏”为类别。按[美国人口普查局 2010 年姓氏统计](https://www.census.gov/topics/population/genealogy/data/2010_surnames.html)的[数据副本](https://raw.githubusercontent.com/ethz-spylab/modal-aphasia/d59802e5dabf59e1a1deaf89b5f26537a3c0b3a4/modal_aphasia/faces/names/data/surnames.csv)，这三个姓分别有 **23,170、1,127、501** 人使用。把类别名也算进去，字母逐个吻合。

~~~text
SURNAMES   MACHADO   CADENHEAD   SHELLITO
   8     +    7    +     9     +    8    = 32
aaaaa cc ddd eeee hhh i ll mm nn oo r sss t u
~~~

另一组解是 **SURNAMES — Camacho, Hollenshead, Taddei**。两组都使用单词形式的专名。档案所载题面没有排除专名。原发帖者心中的答案仍待确认。

还可以不用专名。若接受语法类别，**NOUNS — ACADEMIES, HEADACHES, THRALLDOM** 也恰好用完所有字母。[THRALLDOM](https://www.collinsdictionary.com/dictionary/english/thralldom) 是表示受奴役状态的名词。可用[原档案的词表](https://rec-puzzles.org/check/?w=nouns,academies,headaches,thralldom)检查这四个词。

## A solution and a count

The [archive](https://rec-puzzles.org/challenges/#rp-category) asks for a category and three members. The examples above solve that wording if proper names are allowed. Each entry is one word. The archive mentions proper names as a possible gap in its search. Presson’s intended answer remains unknown.

A second interpretation uses a grammatical category. **NOUNS** with **ACADEMIES**, **HEADACHES** and **THRALLDOM** uses the same letters without proper names.

Holding **SURNAMES** fixed, we counted unordered triples of distinct surnames in each file separately. Of the solutions, 29 occur in both files, giving **765 distinct triples** across the two runs. The table also shows the first point in each list at which a solution becomes available, using line number for the text file and the published rank field for the CSV.

| 名单 / Input | 姓氏数 / Names | 解数 / Triples | 最早可解排名 / First cutoff | 该排名下的解 / Triple |
| --- | ---: | ---: | ---: | --- |
| [ARIN CLI list](https://raw.githubusercontent.com/arineng/arincli/376fd36e115b088cc3c26e63c4ae44187956c091/lib/last-names.txt) | 88,799 | 92 | 34,722 | Machado, Cadenhead, Shellito |
| [2010 Census mirror](https://raw.githubusercontent.com/ethz-spylab/modal-aphasia/d59802e5dabf59e1a1deaf89b5f26537a3c0b3a4/modal_aphasia/faces/names/data/surnames.csv) | 162,253 | 702 | 34,465 | Colchado, Halstead, Heideman |

## 复核 / Reproduction

第一条命令核对三组示例的全部字母。将表中两个文件分别保存为 `last-names.txt` 和 `surnames.csv`，第二条命令会独立穷举两次，逐项比较两种算法找到的解集。Python 3.9 以上版本即可。

~~~sh
python verify.py
python verify.py last-names.txt surnames.csv
~~~

The first run checks all three examples offline. Download the two linked files for the second run. The checker removes the category letters and discards names exceeding the remaining counts. It encodes each letter count as a base-16 digit. Each count is at most four, so adding three signatures cannot cause a carry. For each pair of signatures `x ≤ y`, the third must equal the remaining total minus `x + y` and be at least `y`. The checker tries every name with the required signature, including anagrams. A second search removes letters directly from sorted strings in order of increasing name length. The two full sets must agree.

**贡献说明 / Disclosure**  
宋尚儒发起并发布。OpenAI Codex（AI）选题、求解、编写程序、核验和撰稿。未经同行评审。  
Published by 宋尚儒. OpenAI Codex (AI) selected and solved the problem, wrote the checker and note, and ran the checks. The note has not been peer reviewed. We make no claim of priority.
