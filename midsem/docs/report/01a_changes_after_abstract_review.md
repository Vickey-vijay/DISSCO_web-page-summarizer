# Changes made after the abstract review

*Purpose: this chapter records what the faculty asked for when the abstract was evaluated, what was done about it in this report, what is still planned, and what changed in the project because of it.*

## The faculty's comments

The abstract was evaluated on 6 December 2026. It was accepted by the faculty with the grade Fair. The faculty wrote:

- **Literature study:** "Conduct a literature study covering summarization fundamentals, extractive versus abstractive techniques, and the distinction between them before finalizing the project approach."
- **Evaluation methodology:** "Define a summary-quality evaluation methodology using appropriate metrics such as ROUGE variants and semantic-quality measures such as BERTScore."
- **Dataset definition:** "Identify and document the datasets to be used for developing and evaluating the summarization model."

## What was done

| Faculty comment | What was done | Where in this report |
|---|---|---|
| Literature study | A study of summarization basics, extractive methods (Lead-3, TextRank), abstractive methods (neural models, BART, PEGASUS, large language models used by instruction), long texts, and the measures ROUGE and BERTScore. It states where this project sits: abstractive, with a ready-made model used by instruction, and the page cut into parts and merged. 16 references. | Chapter "Summarization study and the faculty feedback" |
| Evaluation methodology | ROUGE-1, ROUGE-2 and ROUGE-Lsum as F1 with stemming, summary length, a 95 percent bootstrap interval on every average, and a hand check of facts on a small sample. BERTScore with the `roberta-large` model measures closeness of meaning. | Chapter "Judging summary quality" |
| Datasets | Two public datasets, sampled with a fixed seed so the sample can be drawn again. | Table below and the same chapter |

### The datasets

| Dataset | Source | Split | Domain | Reference summary | Sample used |
|---|---|---|---|---|---|
| CNN/DailyMail 3.0.0 | Hugging Face `abisee/cnn_dailymail` (Hermann and others, 2015; See and others, 2017) | test | News | Publisher highlights, about 52 words | 100 articles, plus 20 articles longer than 6,000 characters |
| XSum | Hugging Face `EdinburghNLP/xsum` (Narayan and others, 2018) | test | BBC news | One sentence, about 21 words | 100 articles |

### What was measured on the cloud build

The cloud build of this report was run, with its shipped prompt and settings, on all 220 articles. Nothing failed. The two extractive baselines were scored on the same articles. Scores are ROUGE F1 and BERTScore F1 on a 0 to 100 scale. BERTScore (`roberta-large`, rescaled) compares meaning rather than exact words; its values look low and are for comparing systems.

| Set (n) | System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words |
|---|---|---|---|---|---|---|
| CNN/DailyMail (100) | Lead-3 (extractive) | 40.1 | 17.5 | 35.8 | 24.9 | 75 |
| CNN/DailyMail (100) | TextRank (extractive) | 33.1 | 12.6 | 29.4 | 18.8 | 99 |
| CNN/DailyMail (100) | Cloud build, Gemini (abstractive) | 32.4 | 13.5 | 30.1 | 20.9 | 151 |
| CNN/DailyMail, long (20) | Lead-3 (extractive) | 34.6 | 12.8 | 30.1 | 16.5 | 80 |
| CNN/DailyMail, long (20) | TextRank (extractive) | 32.6 | 10.8 | 28.0 | 14.1 | 127 |
| CNN/DailyMail, long (20) | Cloud build, Gemini (abstractive) | 33.0 | 12.1 | 29.4 | 17.8 | 156 |
| XSum (100) | Lead-3 (extractive) | 18.4 | 2.6 | 14.6 | 16.7 | 59 |
| XSum (100) | TextRank (extractive) | 16.3 | 2.8 | 13.2 | 12.3 | 91 |
| XSum (100) | Cloud build, Gemini (abstractive) | 15.7 | 4.5 | 13.4 | 14.5 | 137 |

- Copying the first three sentences scores higher than the cloud build on news (ROUGE-1 40.1 and BERTScore 24.9 on CNN/DailyMail, against 32.4 and 20.9).
- The cloud build writes about three times as many words as the reference summaries, because it gives an overview with bullet points. ROUGE penalizes the extra length, so these scores say little about how good its content is.
- On XSum, whose reference is one sentence in new words, the cloud build has the highest ROUGE-2 (4.5 against 2.6 for Lead-3).
- Three cloud summaries were read against their articles by hand, and all statements in them were supported. Three is too few to give a rate.
- Limits: the articles are news, not web pages; one reference is one person's version; the samples are small, and the intervals in the chapter "Judging summary quality" show how much the averages could move.

## What is still planned

- **A larger check of facts.** Neither ROUGE nor BERTScore checks whether a statement is true, so more summaries need to be read against their articles.
- **A test on real web pages.** A template for 20 saved pages with reference summaries written by the student is ready and empty. Until it is filled, the quality figures come from news only.
- **The in-browser build** will be measured with the same sample and the same scoring for the final semester.

## What changed in the project because of the review

- The evaluation scripts and the sample list were added to the repository (the `evaluation/` folder). They run the cloud build's own pipeline without changing it.
- Two chapters were added to this report (the study, and the quality measurement), and viva questions on the study and the results were added to the knowledge-transfer document.
- **The extension itself did not change.** Its code, prompt and settings are the ones submitted before the review. The review changed how the project is studied and measured, not how it summarizes.

## What this means in plain words

The faculty wanted the project to show that its summaries are good and to explain what kind of summarizer it is. The report now explains the kind (abstractive, using a ready-made model), measures the cloud build against two simple baselines on two public datasets, and says clearly what is not yet measured.
