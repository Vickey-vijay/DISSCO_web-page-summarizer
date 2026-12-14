# Response to the faculty feedback on the abstract

Abstract evaluated on 6 December 2026. Result: accepted by the faculty, grade Fair.

## What the faculty wrote

- **Overall comment:** "Summarization Literature Review: conduct a literature study covering summarization fundamentals, extractive versus abstractive techniques, and the distinction between them before finalizing the project approach."
- **Improvement areas:** "Evaluation Methodology: define a summary-quality evaluation methodology using appropriate metrics such as ROUGE variants and semantic-quality measures such as BERTScore. Dataset Definition: identify and document the datasets to be used for developing and evaluating the summarization model."

## What was done

| Faculty point | Response | Where |
|---|---|---|
| Literature study, extractive versus abstractive | A sourced study of summarization fundamentals, both families, long-text handling, evaluation measures, and where this project sits (abstractive, a ready-made model used by instruction, split and merge for long pages). 16 references, details checked against the publishers' pages. | `midsem/docs/report/02a_summarization_study.md`, `finalsem/docs/report/02a_summarization_study.md` |
| Evaluation methodology | ROUGE-1, ROUGE-2, ROUGE-Lsum (F1, stemming), summary length and share of the article, 95 percent bootstrap intervals, a hand check of facts on a sample. BERTScore (roberta-large, rescaled) run on the same summaries. | `evaluation/METHOD.md`, `evaluation/score.py`, chapter "Judging summary quality" in both reports |
| Datasets | CNN/DailyMail 3.0.0 and XSum, test splits, 100 articles each plus 20 long CNN/DailyMail articles, fixed seed 42, ids saved. 20 real web pages, with reference summaries prepared with an AI language model before either build ran. | `evaluation/make_samples.py`, `evaluation/make_web_samples.mjs`, `evaluation/sample_ids.json`, `evaluation/webpages/` |

## Dataset table

| Dataset | Source | Split | Domain | Reference | Sample | Why suitable |
|---|---|---|---|---|---|---|
| CNN/DailyMail 3.0.0 | Hugging Face `abisee/cnn_dailymail` (Hermann et al. 2015; See et al. 2017) | test | News | Publisher highlights, about 52 words | 100 plus 20 long | Standard benchmark, suits comparison with extractive methods |
| XSum | Hugging Face `EdinburghNLP/xsum` (Narayan et al. 2018) | test | BBC news | One abstractive sentence, about 21 words | 100 | Tests writing in new words |

## Results so far (ROUGE F1 and BERTScore F1, 0 to 100, means; intervals are in `evaluation/results/RESULTS.md`)

| Set | System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words |
|---|---|---|---|---|---|---|
| CNN/DailyMail (100) | Lead-3 | 40.1 | 17.5 | 35.8 | 24.9 | 75 |
| CNN/DailyMail (100) | TextRank | 33.1 | 12.6 | 29.4 | 18.8 | 99 |
| CNN/DailyMail (100) | Cloud build (Gemini) | 32.4 | 13.5 | 30.1 | 20.9 | 151 |
| CNN/DailyMail (100) | In-browser build (Llama 3.2 1B) | 36.0 | 12.7 | 32.7 | 26.2 | 46 |
| CNN/DailyMail long (20) | Lead-3 | 34.6 | 12.8 | 30.1 | 16.5 | 80 |
| CNN/DailyMail long (20) | TextRank | 32.6 | 10.8 | 28.0 | 14.1 | 127 |
| CNN/DailyMail long (20) | Cloud build (Gemini) | 33.0 | 12.1 | 29.4 | 17.8 | 156 |
| CNN/DailyMail long (20) | In-browser build (Llama 3.2 1B) | 33.2 | 9.7 | 30.1 | 18.2 | 83 |
| XSum (100) | Lead-3 | 18.4 | 2.6 | 14.6 | 16.7 | 59 |
| XSum (100) | TextRank | 16.3 | 2.8 | 13.2 | 12.3 | 91 |
| XSum (100) | Cloud build (Gemini) | 15.7 | 4.5 | 13.4 | 14.5 | 137 |
| XSum (100) | In-browser build (Llama 3.2 1B) | 21.0 | 4.0 | 16.6 | 22.6 | 43 |
| Web pages (20) | Lead-3 | 31.8 | 8.3 | 27.0 | 15.4 | 64 |
| Web pages (20) | TextRank | 25.5 | 5.8 | 20.4 | 2.2 | 178 |
| Web pages (20) | Cloud build (Gemini) | 33.5 | 10.4 | 28.8 | 20.3 | 150 |
| Web pages (20) | In-browser build (Llama 3.2 1B) | 35.6 | 9.6 | 31.0 | 27.1 | 74 |

- No system failed (220 of 220 articles and 20 of 20 web pages for both builds).
- Web pages: references and ratings were prepared with an AI language model, not by people. Coverage and faithfulness out of 5: cloud build 4.5 and 4.8, in-browser build 2.7 and 3.1. The in-browser build has the highest BERTScore but made a serious error on 7 of 20 pages, so the scores do not measure truth.
- The cloud build writes about three times the reference length, which lowers its ROUGE. The in-browser build writes short answers. The two builds are not a like-for-like test of the models.
- BERTScore: the in-browser build is highest on XSum (22.6 against 16.7 for Lead-3 and 14.5 for the cloud build). On CNN/DailyMail it (26.2) is not clearly different from Lead-3 (24.9), and both are above the cloud build (20.9).
- Lead-3 is the strongest on CNN/DailyMail word overlap. On XSum the in-browser build is highest on ROUGE-1 and both abstractive builds are higher than the extractive baselines on ROUGE-2.
- Facts: seven summaries were read against their articles by the project. Five were fully supported, one was vague, one slightly garbled a detail. Too few for a rate.

## Still planned

- **A rating by people** of coverage and faithfulness, on the web pages and a larger sample.

## How to explain it at the viva

1. The faculty asked for three things and all three are answered: study, method, datasets.
2. The project is abstractive and uses ready-made models. It does not train them.
3. On news, copying the first three sentences is hard to beat on word overlap. Say it before the panel does.
4. Length changes ROUGE. That is why length is printed beside every score.
5. On real web pages the cloud build is the more faithful of the two. Say that the references and ratings there were prepared with an AI language model, and that a rating by people is still to be done.
