#let title = "A 23 by 23 double transposal square"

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
#let byline = [#text(size: 12pt, fill: teal, weight: "bold")[#who] #h(8pt) #text(size: 10.5pt, fill: soft)[13 December 2026 #h(5pt) / #h(5pt) Research note, version 1]]
#let disclosure = [#v(1fr)#text(size: 10pt, fill: soft)[*Disclosure.* Published by #who. OpenAI Codex (AI) selected the problems, developed the arguments, wrote the note and code, and ran the checks. This work has not undergone peer review.]]

#let challenge = "https://rec-puzzles.org/challenges/#rp-transposal"
#let lookup = "https://rec-puzzles.org/check/?w="
#let board = json("boards.json").boards.at("23x23")
#let rowwords = board.rows
#let colwords = board.columns
#let idx(i) = text(size: 8pt, fill: soft, font: "DejaVu Sans Mono", if i < 9 {"0"+str(i+1)} else {str(i+1)})
#let entry(w) = link(lookup+w, text(size: 9.1pt, fill: teal, font: "DejaVu Sans Mono", w))
#block(below: 10pt)[#text(size: 23pt, weight: "bold")[A 23 × 23 double transposal square]]
#byline

The #src(challenge)[rec.puzzles Archive] asks whether a double transposal square can exceed order 20. The grid below gives an affirmative answer. Its 23 rows and 23 columns rearrange to 46 words with pairwise distinct letter counts. One is grade 0 and 45 are grade 1 on the archive's list. This establishes a lower bound of 23. The maximum remains undetermined here.

#sub[Grid and row words]
#let header = ([],) + range(23).map(j => idx(j)) + ([],)
#let gridrows = range(23).map(i => {
  let line = board.grid.at(i)
  (idx(i),) + range(23).map(j => text(font: "DejaVu Sans Mono", size: 10pt, fill: ink, upper(line.at(j)))) + (box(inset: (left: 8pt), entry(rowwords.at(i))),)
}).flatten()
#align(center)[
#table(
 columns: (17pt,) + (13.85pt,)*23 + (145pt,),
 rows: (14pt,)*24,
 inset: 0pt,
 align: (x,y) => if x==24 {left+horizon} else {center+horizon},
 fill: (x,y) => if x==0 or x==24 or y==0 {none} else if x==1 or y==1 {rgb("#d4eee7")} else if calc.rem(calc.floor((x - 1)/5) + calc.floor((y - 1)/5),2)==0 {rgb("#eff4f5")} else {rgb("#fafbfc")},
 stroke: none, ..header, ..gridrows)
]
#sub[Column words]
#grid(columns: (1fr,1fr,1fr),column-gutter:5pt,row-gutter:3pt,
 ..range(24).map(i=>{
   let j=calc.rem(i,3)*8+calc.floor(i/3)
   if j < 23 { [#idx(j) #h(2pt)#entry(colwords.at(j))] } else { [] }
 }))
#v(4pt)
#text(size: 10pt, fill: soft)[Select a word to open the archive's Word Check. The highlighted first row and first column are worked examples on page 2. The complete machine-readable certificate is in #raw("boards.json").]
#disclosure

#pagebreak()
#head[How to check and reconstruct the square]
#sub[1. Check the certificate]
In Richard Sabey's 1994 formulation, each line must rearrange to a word. Write $s(w)$ for its letters sorted alphabetically, retaining multiplicities. A certificate consists of a grid and the two ordered lists of words on page 1. For each row or column compare its signature with that of the corresponding word. Require all 46 signatures to be different, including across the two lists.

#shade[
#set text(size: 10pt)
#let sig(w) = w.clusters().sorted().join()
#let col = board.grid.map(line => line.at(0)).join()
#table(columns:(auto,1fr,1fr,1fr),inset:(x:3pt,y:4pt),stroke:none,align:left,
 [],[*Letters in the grid*],[*Rearranged word*],[*Sorted signature*],
 [*R1*],raw(board.grid.at(0)),raw(rowwords.at(0)),raw(sig(rowwords.at(0))),
 [*C1*],raw(col),raw(colwords.at(0)),raw(sig(colwords.at(0))))
]
The offline checker verifies the letters, distinctness and recorded grade range. Dictionary membership is a separate observation. The words were checked against #src("https://rec-puzzles.org/check/")[Word Check] on 13 December 2026. Column 1 is the only grade-0 word in the 23-square. The linked word checks let readers inspect the current classifications.

#sub[2. Find two balanced lists]
The starting pool came from the first 583,228 lines of the #src("https://rec-puzzles.org/grawlix/wordlists/questrel-wordlist.txt")[Questrel list]. Filtering for lowercase 23-letter words gave 56 entries and 55 signatures. Adding #emph[reinstitutionalisations] and #emph[deinstitutionalisations] brought the number of signatures to 57. The candidate pool is only a search aid.

Let $v_i$ be a word's letter-count vector. Row and column totals must agree, so every coordinate of the combined total must be even. Keeping both added words, we screened sets of 11 omissions by splitting the sorted indices into groups of five and six and matching the parities. For each surviving set of 46 words with half-total $t$, we applied LLL lattice basis reduction to the integer rows
$ (2e_i, 100 v_i, 0) quad (1<=i<=46), quad (-bold(1), -100t, 2). $
Here $e_i$ is a coordinate vector and $bold(1)$ has length 46. A reduced row with first 46 entries $plus.minus 1$, zero middle block and last entry $plus.minus 2$ yields a candidate split by signs. We check the two totals directly. LLL need not find a split even if one exists.

#sub[3. Place the letters]
For each cell introduce a binary variable for each letter present in both assigned words. Exactly one is selected per cell. For each letter in each line, its selected variables sum to its multiplicity in that line's word. OR-Tools CP-SAT found a feasible assignment. The certificate is independent of the solver. A fresh run can give another valid grid.

#sub[Companion constructions]
The same data file also contains squares of orders 21 and 22 and rectangles of sizes $22 times 23$ and $22 times 24$. All their words were checked at grades 0 or 1. The archive's 2 November 2026 account reports an order-20 example and mentions unsuccessful work on order 21. These constructions address existence only.

#pagebreak()
#head[Two counterexamples for symmetric squares]
The #src(challenge)[same archive entry] reproduces Chris Long's proposed criterion for a different problem. A regular transposal square must be symmetric about its main diagonal, with one prescribed anagram class per row. Each example below uses distinct letters within every word, so no convention for repeated letters is needed.

#sub[The local test]
For each word $w$ and every subset $S$ of the other words, require that at least $|S|$ letters in $w$ occur in their union. The condition is necessary here. In a symmetric square, row $w$ has one cell shared with each of these other rows, and its letters cannot repeat. Sufficiency fails.

#shade[
#key[Three words] #h(12pt) #text(font: "DejaVu Sans Mono", size: 13pt)[BAT    CAB    DAB]

Each word shares both A and B with every other word, so all subsets of size one or two pass. The total counts of A, B, C, D and T are 3, 3, 1, 1 and 1. All five counts are odd.
]
Off-diagonal cells occur in equal-letter pairs. Each letter with odd total count must therefore occupy at least one diagonal cell, but only three cells are available. This is a smallest-order counterexample. For order two the test gives a common letter for the off-diagonal pair and the two remaining letters fill the diagonal. Order one is immediate.

#sub[Even a feasible diagonal parity pattern is insufficient]
#shade[
#text(font: "DejaVu Sans Mono", size: 12.5pt)[LASER    AROSE    WARES    BOWEL    BOWLS]
]
Call the first three words the upper group and the last two the lower group. Each upper word can assign A and R to the other two upper words and E and S to BOWEL and BOWLS, respectively. Each lower word can assign L, O and W to the three upper words in order and B to the other lower word. Distinct representatives for each row prove all the local inequalities.

The odd-count letters are A, R, L, O and W, each occurring three times. E and S each occur four times, and B twice. A tentative diagonal R, A, W, L, O uses one letter from each word and meets the parity condition. No letter is confined to a single word.

#key[Contradiction.] Every diagonal position is needed for the five odd letters, so B must occupy the symmetric pair joining BOWEL and BOWLS. Each of L, O and W occurs in exactly one upper word and in both lower words. If any one of those three letters were on an upper diagonal, its two remaining copies would need the same lower pair already occupied by B. Thus all three would have to lie on just two lower diagonal cells. This is impossible.

#sub[Verification and scope]
The #src(lookup+"bat,cab,dab,laser,arose,wares,bowel,bowls")[eight example words] were all recorded as grade 0. The companion #raw("verify.py") tests all 9 and 75 nonempty subset conditions respectively and independently exhausts the choices for unordered pairs of rows. The counterexamples disprove sufficiency. They do not characterize all feasible lists.
