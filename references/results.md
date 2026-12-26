# Read the results

**别念表了，审稿人识字。** 给读者一个看完表格仍然需要作者解释的发现。

Start with a question someone might change their mind about. Read the caption, labels, notes and evaluation protocol before selecting the numbers. If the only conclusion is that one cell is larger than another, try a different comparison or shorten the passage.

**Choose a fair comparison.** Look first for the same cases under different conditions. Check the split, model, corpus, metric definition and unit of analysis. If two studies changed several of these at once, describe the difference in design. Reserve a ranking for results that support one.

**Locate the uncertainty.** Use the interval or test for the contrast in question when available. An observed difference can be reported directly. Carry uncertainty into the sentence that generalizes it. If there is no appropriate test, avoid a claim of statistical significance.

**Separate calculation from interpretation.** In an approved revision, you can report a quantity reproducible from the sources. Identify the inputs and indicate rounding. If the edit introduces a new research conclusion or explains why the difference arose, keep it outside the manuscript until the evidence supports it and the author confirms it.

The first three examples use published results. The calculations illustrate decisions a writer can make. Use the sources and data of the paper in front of you.

## Which baseline answers the question?

[Liu et al., *Lost at the End*, §4.4 and Appendix Q](https://arxiv.org/abs/2606.16494) considered 254 InfoSeek questions for which the reference passage was already among the first ten results. The authors moved that passage and kept the reader fixed. Converting their rounded accuracies to counts gives the following comparison.

| Position | Reported accuracy | Correct answers inferred from accuracy |
|---|---:|---:|
| Original rank | 47.64% | 121 |
| First | 50.79% | 129 |
| Last | 42.13% | 107 |

“The model performed best when the passage came first and worst when it came last” is visible in the table. A reader deciding whether to improve the ranking needs the original order as the baseline.

> On these 254 questions, the gap between first and last was 22 correct answers. Moving the reference passage from its original rank to first accounted for only eight of them. The other 14 reflect the cost of moving it to the end. The 95% confidence interval for the gain over the original ranking included zero (−0.39 to 6.69 percentage points).

> 在这 254 道题上，参考片段排在首位和末位时，答对的题数相差 22 道。以检索器的原排序为准，将参考片段移到末位少答对了 14 道，提到首位则净增 8 道。后者对应的准确率增幅为 3.15 个百分点，95% 置信区间为 [−0.39，6.69] 个百分点。

Eight is a net difference. The aggregate counts do not identify eight particular questions that were fixed. Moving a known reference passage first also assumes information a deployed reranker may lack. Include that point if the paper estimates deployment gains.

## Which cases account for the difference?

[Ma et al., *Ground Then Rank*, Table 5 and Figure 2](https://aclanthology.org/2026.findings-acl.563/) report that IBA outscored EchoSight by 4.1 points on a subset of E-VQA questions. Where both systems identified the entity correctly, the gap was 88.2 − 79.6 = 8.6 points. Those questions made up 59.3% of the subset.

Weight the difference by the size of the group. Its contribution to the overall gap is approximately 0.593 × 8.6 = 5.1 points. The other groups combined offset about one point. Check that rounded contributions reproduce the total to the precision of the source.

> Questions on which both systems identified the right entity contributed an estimated 5.1 points to IBA's overall lead of 4.1. On the remaining questions, EchoSight recovered about one point overall.

> 两种方法都认对了实体的题目约占六成。按原表折算，这组题对 IBA 总分优势的贡献约为 5.1 分，超过了实际的总分差 4.1 分。其余几组题中，EchoSight 占优，折合总分约为 1 分。

If the reader needs a mechanism, use the paper's example. Both systems found the entry for walleye. One passage describes what anglers use to catch the fish. The other describes what the fish eats as it grows. An entity match leaves the two roles unresolved. One case illustrates this possibility. It cannot apportion the entire difference between passage selection and answer generation.

## Which population is in the denominator?

[Mensink et al., *Encyclopedic VQA*, Table 6](https://arxiv.org/abs/2306.09224) report a section hit rate of 45.6% and conditional answer accuracies of 82.3% on hits and 20.7% on misses. The inverse conditional answers a different question.

| Question | Calculation |
|---|---|
| Among misses, how often was the answer correct? | 20.7% as reported |
| Among all questions, how often did a miss and a correct answer coincide? | 0.544 × 0.207 ≈ 11.26% |
| Among correct answers, how often did retrieval miss? | (0.544 × 0.207) / (0.456 × 0.823 + 0.544 × 0.207) ≈ 23.1% |

> From the rounded rates in Table 6, we estimate that retrieval missed the annotated section for about 23% of the correct answers. A building's completion date, for example, can appear both in the introduction and in the section on its history. A system that retrieved the introduction would count as a miss if only the history section were annotated.

> 根据原表公布的比例推算，在全部正确答案中，约有 23% 对应的问题未命中标注章节。一座建筑的竣工年份既可见于词条开头，也可见于介绍建筑历史的章节。如果只标注后者，系统从词条开头查到年份，仍会被记为检索失败。

This example explains why the estimate cannot identify how often the model relied on memory. If that is the central dispute, examine the retrieved text for alternative support. Present a new check as a proposal until someone has run it.

## Decide when to stop

Read the paragraph with the table beside it. For every number, finish the sentence “Without this number the reader could miss …”. If all you can say is that the number is correct, cut it. Avoid giving the count, percentage and difference for every group.

For example, a hypothetical table already gives the counts of correctly transcribed lines in two newspaper layouts. The text can be this short.

> The two systems differed in line recognition accuracy by two percentage points (Table 3). The entire gap came from multi-column pages, which accounted for just a fifth of the lines. Both the layout analyzer and the recognizer changed, so the experiment leaves their individual contributions unresolved.

> 多栏版面的文字只占总行数的五分之一，两个系统整行识别准确率相差的 2 个百分点却全部来自这部分文字（表 3）。由于版面分析模块和识别器同时更换，两者各自的作用还需单独考察。

The group weight and contribution carry the finding. The reader can look up the raw counts. A purely descriptive table may need no additional prose.
