# Revise in English

Start with a passage the author wrote, edited or explicitly endorsed. Compare it with a similar passage from the field. Notice what readers are expected to know, who performs the actions and where the authors put their citations. If the only prose comes from an AI draft, use a trial edit to learn which choices the author wants to keep.

## Give the reader a useful title

For a survey that compares how systems find information, *A Survey of Knowledge Retrieval for Encyclopedic Visual Question Answering* tells a reader what the review covers. *From Seeing to Knowing* leaves them to guess. If the article also covers datasets, evaluation and answer generation in depth, a broader title may fit.

Use the names of the alternatives as headings when they carry the argument. “Passage retrieval” and “Article and section retrieval” tell readers where to find each method. A heading such as “Does attention help?” earns its place when the section resolves a disagreement between studies.

## Let the abstract reflect the genre

An opening example can work well in the introduction and take up a third of the abstract. Ask what the example establishes. Give the abstract that idea in a sentence and save the example for the reader who needs it.

For a narrative survey, a compact abstract might read as follows.

> Many questions about an image require information about a particular person, place or species. We survey methods for retrieving this information from illustrated encyclopedias. Some systems search a collection of passages directly. Others first identify candidate articles and then select sections within them. We describe the datasets used to evaluate these methods and examine how the choice of retrieval unit affects answer accuracy.

This abstract makes the organizing distinction concrete. The reader can now anticipate which methods will be compared. A count of papers belongs here if the review design makes that count informative.

For an empirical paper, write the result the reader would look for in the main table. Consider a hypothetical study of optical character recognition in historical newspapers.

> We evaluated both systems on the same 400 pages. Correcting page skew reduced the character error rate from 8% to 5% in the older scans. The error rate on recent scans was 2% under both conditions.

These numbers illustrate the writing decision. Use only the actual design, estimates and relevant uncertainty from the study at hand. If scans of different ages also came from different archives, the comparison alone cannot establish why the effect differed.

## Give the verb a specific job

> The proposed framework facilitates the effective utilization of the retrieved material for the purpose of answer prediction.

Find out what the system does. If the source describes a reader that extracts a span, write that.

> The reader extracts an answer span from the highest ranked passage.

If the reader instead receives several passages and generates an answer, write that.

> The model receives the five highest ranked passages and generates an answer to the question.

The difference matters. “Material” obscures both the unit of retrieval and the number of passages. Check the source before choosing either version. If all you know is that the model uses retrieved text, say just that.

## Build a paragraph around a decision

Suppose the draft describes one method per paragraph and ends each with a generic limitation. Bring two methods together where their behavior diverges.

> A system that selects a single article discards every passage outside it. If two species look alike, the question may help distinguish them only after the system has read about their habitats. Retaining several candidate articles lets the system use that information when it selects a passage.

In a manuscript, cite the papers at the design choices they document. Keep the species example conditional unless it is a reported case. The paragraph can end at the consequence. It needs no closing declaration about the importance of robust retrieval.

## Match the strength of the claim

Check who did the work before keeping “we” from an AI draft. Use it for the authors' own work where customary. Use a named study or an adjacent citation for someone else's finding. A survey author can say “we estimate” when calculating a quantity from published data. “We observed” would suggest access to observations the authors may never have seen.

Cut a hedge by recovering its scope. “On questions with a correct article in the candidate set, reranking raised top-one recall” tells the reader where the comparison applies. Keep “may” in a proposed explanation when the study did not test it. Resist the urge to vary “passage” with “material,” “content” and “context” when the referent stays the same.

## Translate the relation between ideas

Chinese often leaves the subject implicit across sentences. Restore it in English when the action changes hands. A sentence beginning “再根据问题重排” needs enough context to determine whether a person, a retrieval model or a separate reranker performs the operation.

“未命中标注章节的问题中，有 20.7% 得到了正确回答” becomes “The model answered 20.7% of the questions correctly when retrieval missed the annotated section.” To put the denominator beyond doubt, use “Of the questions for which retrieval missed the annotated section, the model answered 20.7% correctly.”

Read the English on its own before comparing it with the source. Remove traces of the original word order, then restore any conditions, negative findings or attribution lost in the rewrite.
