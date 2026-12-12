# A 23 × 23 double transposal square

**宋尚儒** · 2026-12-13 · Research note v1 · 未经同行评审

[图版与证明 / Illustrated note](output/pdf/transposal.pdf) · [五个方阵及矩形的数据 / Certificates](boards.json) · [独立验证程序](verify.py) · [23 阶搜索程序](search23.py) · [Typst](note.typ)

## 23 阶方阵的构造

[rec.puzzles 公开挑战第 8 题](https://rec-puzzles.org/challenges/#rp-transposal)给出了一个 20×20 的例子，问能否构造更大的双重换位词方阵。规则是把每一行和每一列的字母分别重新排列成英文单词。任何两条线都不能靠重新排列字母变成同一个词，行和列之间也一样。

**答案是可以。** 这份笔记给出了 23×23 的完整构造。529 个格子组成 46 个字母计数互不相同的词。其中 1 个在原站被列为 0 级，其余 45 个为 1 级。原题使用的标准词表接受这两个等级。这个例子把该档案所列方阵的下界从 20 提高到 23，最大阶数仍未确定。另附 21×21、22×22、22×23 和 22×24 四个例子。

[论文第一页](output/pdf/transposal.pdf)列出了全部格子和对应的单词。第 1 行的字母 `oernetgepcrcpaeallhchio` 可以重排为 `electroencephalographic`，第 1 列的字母 `ofoldhtlocrhaomuirenied` 可以重排为 `dichlorodifluoromethane`。

## 对称方阵的一个反例

同一档案还记录了 Chris Long 对另一类方阵的判定条件。该类方阵要求主对角线两侧对称。他提出的局部条件要求每个词都能给其他每个词分别分配一个共同字母，且各次使用不同的字母位置。

**BAT、CAB、DAB** 满足这个条件，每个词都可以分配 A 和 B。但这三个词中，A、B、C、D、T 共五个字母的出现次数都是奇数。对称方阵的非对角线格子成对出现，所以每种奇数次字母都必须至少占一个对角线格子。三阶方阵只有三个这样的格子，矛盾。

论文第 3 页还给出更强的反例 **LASER、AROSE、WARES、BOWEL、BOWLS**。即使能安排满足奇偶要求的对角线，而且没有只属于某一个词的字母，局部条件仍然不充分。

## Evidence and scope

This construction answers the specific question of exceeding order 20 under the archive's word-list convention. It does not determine the largest possible order or claim a world record. The separate counterexamples disprove the proposed sufficiency condition for regular symmetric squares.

Run `python verify.py` with Python 3.9 or later. No packages or network connection are needed. The checker verifies all cells by comparing each line's full letter multiset with its assigned word, then checks distinct signatures across both directions. It also tests all 84 nonempty subset conditions in the two counterexamples and exhaustively searches for symmetric completions.

The program checks the grades stored in the certificate. Independent dictionary checks are available below. The numbers refer to the listed row words followed by the column words. Each link opens a batch of up to eight words on [Word Check](https://rec-puzzles.org/check/). The recorded observations are dated 13 December 2026. The live site may change.

| Board | Words | Grade 0 | Grade 1 | Live checks in certificate order |
| --- | ---: | ---: | ---: | --- |
| 23x23 | 46 | 1 | 45 | [1–8](https://rec-puzzles.org/check/?w=electroencephalographic,polytetrafluoroethylene,overintellectualisation,hydrochlorofluorocarbon,deinstitutionalizations,hypergammaglobulinaemic,psychoneuroimmunologist,spectrofluorimetrically) · [9–16](https://rec-puzzles.org/check/?w=spectrophotofluorometer,phenoxymethylpenicillin,electroencephalogrammes,dihydroxyphenylalanines,transubstantiationalist,anthropomorphologically,parasympatheticomimetic,reinstitutionalizations) · [17–24](https://rec-puzzles.org/check/?w=counterproductivenesses,disproportionablenesses,hexamethylenetetramines,indistinguishablenesses,undistinguishablenesses,pseudolamellibranchiate,dehydroepiandrosterones,dichlorodifluoromethane) · [25–32](https://rec-puzzles.org/check/?w=polytetrafluorethylenes,carboxymethylcelluloses,magnetohydrodynamically,pentachloronitrobenzene,microspectrophotometric,electroencephalographer,hysterosalpingographies,sulphamethoxypyridazine) · [33–40](https://rec-puzzles.org/check/?w=deoxyribonucleoproteins,nucleotidyltransferases,decompartmentalisations,pneumoencephalographies,pseudolamellibranchiata,tribothermoluminescence,intersubstitutabilities,overindividualistically) · [41–46](https://rec-puzzles.org/check/?w=nonrepresentationalisms,psychoneuroimmunologies,electronystagmographies,phenolsulfonephthaleins,reinstitutionalisations,deinstitutionalisations) |
| 22x22 | 44 | 0 | 44 | [1–8](https://rec-puzzles.org/check/?w=microspectrophotometer,electrophysiologically,counterinterpretations,magnetoencephalography,dihydroxyphenylalanine,tetrahydronaphthalenes,hypogammaglobulinaemia,hypogammaglobulinemias) · [9–16](https://rec-puzzles.org/check/?w=hexachlorocyclohexanes,dehydroisoandrosterone,intercomprehensibility,ultranationalistically,pseudomonocotyledonous,heterotransplantations,honorificabilitudinity,incomprehensiblenesses) · [17–24](https://rec-puzzles.org/check/?w=philoprogenitivenesses,constitutionalizations,microelectrophoretical,omnirepresentativeness,ballistocardiographies,keratoconjunctivitises,spectrophotometrically,chlorotrifluoromethane) · [25–32](https://rec-puzzles.org/check/?w=hexamethylenetetramine,transubstantiationists,antiestablishmentarian,disestablishmentarians,otorhinolaryngological,blepharoconjunctivitis,adrenoleukodystrophies,otorhinolaryngologists) · [33–40](https://rec-puzzles.org/check/?w=polioencephalomyelitis,counterelectrophoresis,deoxyribonucleoprotein,photomorphogenetically,dicyclopentadienyliron,pneumoventriculography,inextinguishablenesses,cineangiocardiographic) · [41–44](https://rec-puzzles.org/check/?w=overcommercializations,adenylpyrophosphatases,encephalomyocarditises,pentamethylenediamines) |
| 21x21 | 42 | 0 | 42 | [1–8](https://rec-puzzles.org/check/?w=counterreconnaissance,constitutionalisation,echocardiographically,dichlorophenoxyacetic,heterobasidiomycetous,electrodiagnostically,ballistocardiographic,heterotransplantation) · [9–16](https://rec-puzzles.org/check/?w=countercountermeasure,cyclodehydrogenations,hexamethylenediamines,esophagogastrostomies,disproportionableness,cytospectrophotometry,barothermohygrographs,disindustrialisations) · [17–24](https://rec-puzzles.org/check/?w=antimaterialistically,electrocorticogrammes,anemometrographically,chromophotolithograph,echoencephalographies,electrochromatography,establishmentarianism,hexachlorocyclohexane) · [25–32](https://rec-puzzles.org/check/?w=antisupernaturalistic,hydrodesulphurisation,compartmentalisations,electronystagmography,adrenocorticosteroids,anatomicopathological,electromyographically,cineangiocardiography) · [33–40](https://rec-puzzles.org/check/?w=electrocorticographic,dehydrocorticosterone,hemangioendotheliomas,adrenocorticotrophins,chorioepitheliomatous,electrophoretogrammes,adenylpyrophosphatase,consubstantiationists) · [41–42](https://rec-puzzles.org/check/?w=distinguishablenesses,bioelectrogenetically) |
| 22x23 | 45 | 1 | 44 | [1–8](https://rec-puzzles.org/check/?w=electronystagmographies,dehydroepiandrosterones,nonrepresentationalisms,disproportionablenesses,intersubstitutabilities,tribothermoluminescence,parasympatheticomimetic,pneumoencephalographies) · [9–16](https://rec-puzzles.org/check/?w=anthropomorphologically,psychopharmacotherapies,decompartmentalisations,sulphamethoxypyridazine,dacryocystorhinostomies,hysterosalpingographies,spectrofluorimetrically,hypergammaglobulinaemic) · [17–24](https://rec-puzzles.org/check/?w=magnetohydrodynamically,antiestablishmentarians,overintellectualization,decompartmentalizations,overintellectualisation,dichlorodifluoromethane,establishmentarianisms,ballistocardiographies) · [25–32](https://rec-puzzles.org/check/?w=omnirepresentativeness,morphodifferentiations,microelectrophoretical,adenylpyrophosphatases,pseudoenthusiastically,pneumoventriculography,ultranationalistically,counterelectrophoresis) · [33–40](https://rec-puzzles.org/check/?w=electronystagmographic,hypogammaglobulinemias,disestablishmentarians,mercaptobenzothiazoles,hypogammaglobulinaemia,immunohistochemistries,dihydroxyphenylalanine,counterinterpretations) · [41–45](https://rec-puzzles.org/check/?w=electrophysiologically,decompartmentalization,decompartmentalisation,microspectrophotometry,dehydroepiandrosterone) |
| 22x24 | 46 | 0 | 46 | [1–8](https://rec-puzzles.org/check/?w=transubstantiationalists,pseudointernationalistic,microspectrophotometries,magnetoencephalographies,spectrophotofluorometric,trimethylenetrinitramine,electroretinographically,echoencephalographically) · [9–16](https://rec-puzzles.org/check/?w=magnetothermoelectricity,tetraiodophenolphthalein,dihydroxycholecalciferol,electrocardiographically,electroencephalographers,polytetrafluoroethylenes,laryngotracheobronchitis,phosphatidylethanolamine) · [17–24](https://rec-puzzles.org/check/?w=psychoneuroimmunologists,meningoencephalomyelitis,electroencephalographies,psychoneuroendocrinology,pseudohypoparathyroidism,psychoneuroimmunological,pentamethylenediamines,encephalomyocarditises) · [25–32](https://rec-puzzles.org/check/?w=phenolsulphonphthalein,cineangiocardiographic,pseudoenthusiastically,honorificabilitudinity,phonocardiographically,stereophotomicrography,intercomprehensibility,electroencephalogramme) · [33–40](https://rec-puzzles.org/check/?w=chlorotrifluoromethane,counterelectrophoresis,dehydroisoandrosterone,anticonstitutionalists,electronystagmographic,pneumoencephalographic,otorhinolaryngologists,neuropharmacologically) · [41–46](https://rec-puzzles.org/check/?w=electroencephalographs,polytetrafluorethylene,hexamethylenetetramine,spectrophotometrically,electrophysiologically,microspectrophotometry) |

[Word Check for both counterexamples](https://rec-puzzles.org/check/?w=bat,cab,dab,laser,arose,wares,bowel,bowls)

## Replaying the order-23 search

The optional search script uses python-flint 0.9.0 and OR-Tools 9.15.6755 with a local copy of the [Questrel list](https://rec-puzzles.org/grawlix/wordlists/questrel-wordlist.txt). Its expected SHA-256 is `6f53a4435b66404241b643587a5fbac52755dd3a2fcf45776271b156ee6eae6c`. The script checks that digest. Changes to the upstream list do not affect the offline certificate.

~~~sh
python search23.py questrel-wordlist.txt --scan
~~~

The program filters by parity, seeks a balanced partition by lattice reduction, and uses a constraint solver to fill the grid. The recorded run found a solution at the 395th parity-compatible choice. Without `--scan` it starts with the published choice of 46 words. The solver may return a different valid grid.

**贡献说明 / Disclosure** · 宋尚儒发起并发布本研究。OpenAI Codex（AI）完成选题、构造、证明、写作和核验。

Published by 宋尚儒. OpenAI Codex (AI) selected the problems, found the constructions and counterexamples, wrote the note and programs, and ran the checks. This work has not been peer reviewed.
