# Judging summary quality

*Purpose: this chapter sets out how the quality of the summaries is measured, names the datasets, and reports the first measurement, made on the cloud build.*

## Why this chapter exists

The faculty asked for a way to measure summary quality with ROUGE and a meaning-based score such as BERTScore, and for the datasets to be named and documented (see the table in the previous chapter on the feedback). This chapter does that and reports what was measured. The scripts and every raw summary are in the `evaluation/` folder of the repository, so the numbers can be repeated and checked.

## The datasets

| Dataset | Split | What it is | Reference summary | Sample used |
|---|---|---|---|---|
| CNN/DailyMail 3.0.0 (Hermann and others, 2015; See and others, 2017) | test | News articles | The publisher's bullet-point highlights, about 52 words | 100 articles of at most 6,000 characters, and 20 articles longer than 6,000 characters |
| XSum (Narayan and others, 2018) | test | BBC news articles | One abstractive sentence, about 21 words | 100 articles of at most 6,000 characters |

Both are public research datasets, taken from Hugging Face (`abisee/cnn_dailymail` and `EdinburghNLP/xsum`). The sample is drawn with a fixed random seed (42), and the list of article ids is saved in `evaluation/sample_ids.json`, so anyone can draw the same 220 articles again. The article texts themselves are not stored in the repository. The 20 long articles exist so that the system has to cut the text into several parts and merge them, which short articles never need.

These datasets were chosen because they come with summaries written by people, which web pages do not. They are news, not the web pages the extension is made for. That is the main limit of this evaluation and it is repeated at the end of the chapter.

## What was compared

| System | What it is |
|---|---|
| Lead-3 | Extractive. The first three sentences of the article. |
| TextRank | Extractive. The three most central sentences, ranked by a graph of shared words. |
| Cloud build | The mid-semester extension as it ships: its own splitting, merging and prompt, with the cloud model `gemini-3.5-flash-lite`. |

The pipeline and prompt were not changed for this test, and nothing was tuned on these articles. The cloud model produced a page overview and a list of bullet points for each article, which is the format shown to the user.

## The measures

- **ROUGE-1, ROUGE-2 and ROUGE-Lsum** (Lin, 2004), reported as F1 with word stemming. They count shared single words, shared word pairs, and the longest shared run of words, sentence by sentence. List dashes and line breaks are removed from every summary first, so only the words are compared.
- **Length.** ROUGE rewards longer summaries, so the average words per summary and the summary's share of the article are shown next to every score.
- **Confidence interval.** Every score is the average over the articles, with a 95 percent interval in brackets, found by resampling the articles 2,000 times. When two intervals overlap, the two systems are not clearly different.
- **BERTScore** (Zhang and others, 2020), F1, with the `roberta-large` model in English, rescaled with its baseline so that unrelated text scores near 0. It compares the meaning of words through a language model, so a correct rewording is not punished as much as by ROUGE.
- **Spot check of facts.** Neither ROUGE nor BERTScore checks whether a statement is true. A small number of summaries were therefore read against their articles by hand. This is a reading by the project, not a rating by independent people.

## Results

All 220 articles were summarized by the cloud build, with no failures. The scores are on a 0 to 100 scale.

**CNN/DailyMail, 100 articles** (reference summaries average 52 words)

| System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words | Share of article |
|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 40.1 [38.1, 42.4] | 17.5 [15.5, 19.6] | 35.8 [33.6, 38.1] | 24.9 [22.4, 27.5] | 75 | 15% |
| TextRank (extractive) | 33.1 [30.9, 35.5] | 12.6 [10.8, 14.5] | 29.4 [27.1, 31.7] | 18.8 [16.3, 21.3] | 99 | 19% |
| Cloud build, Gemini 3.5 Flash-Lite (abstractive) | 32.4 [30.8, 33.9] | 13.5 [12.2, 14.8] | 30.1 [28.6, 31.5] | 20.9 [19.0, 22.9] | 151 | 30% |

**CNN/DailyMail, 20 long articles** (reference summaries average 66 words)

| System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words | Share of article |
|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 34.6 [29.5, 39.3] | 12.8 [8.8, 17.2] | 30.1 [25.2, 34.8] | 16.5 [10.7, 22.2] | 80 | 6% |
| TextRank (extractive) | 32.6 [28.8, 36.3] | 10.8 [7.4, 14.7] | 28.0 [24.6, 31.7] | 14.1 [9.5, 19.0] | 127 | 10% |
| Cloud build, Gemini 3.5 Flash-Lite (abstractive) | 33.0 [28.6, 37.5] | 12.1 [9.3, 15.0] | 29.4 [25.4, 33.5] | 17.8 [13.8, 22.0] | 156 | 12% |

**XSum, 100 articles** (reference summaries average 21 words)

| System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words | Share of article |
|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 18.4 [17.0, 19.8] | 2.6 [2.0, 3.4] | 14.6 [13.4, 15.6] | 16.7 [14.8, 18.5] | 59 | 27% |
| TextRank (extractive) | 16.3 [15.1, 17.4] | 2.8 [2.3, 3.4] | 13.2 [12.2, 14.2] | 12.3 [10.7, 13.9] | 91 | 36% |
| Cloud build, Gemini 3.5 Flash-Lite (abstractive) | 15.7 [14.7, 16.8] | 4.5 [3.9, 5.2] | 13.4 [12.5, 14.4] | 14.5 [12.5, 16.4] | 137 | 54% |

The raw summaries are in `evaluation/outputs/`, and the full table is in `evaluation/results/RESULTS.md`.

## How to read the results

- **The cloud build writes much more than the reference.** It averages 137 to 156 words, about three times the 52 words of a CNN/DailyMail reference and six times the 21 words of an XSum reference. It was built to give a readable overview with bullet points, not a three-line abstract. ROUGE F1 drops when a summary is much longer than the reference, so the low-looking scores mostly show this difference in length and format and say little about how good the content is.
- **Copying the first three sentences is hard to beat on news.** On CNN/DailyMail, Lead-3 has the highest ROUGE-1 (40.1) and ROUGE-2 (17.5). News puts the key facts first, which suits this method. The cloud build is lower on ROUGE-1 (32.4) and about equal on ROUGE-2 with TextRank (13.5 against 12.6).
- **On XSum the abstractive summary has the edge on word pairs.** The XSum reference is one sentence in new words, so copying sentences cannot match it. The cloud build has the highest ROUGE-2 (4.5 against 2.6 for Lead-3), while its ROUGE-1 is lower because of its length.
- **Meaning (BERTScore).** On CNN/DailyMail the cloud build scores 20.9, below Lead-3 (24.9) and above TextRank (18.8). On XSum it scores 14.5, below Lead-3 (16.7). So the meaning-based score agrees with ROUGE: the longer overview does not match the short references better. BERTScore values are rescaled and look low; they are for comparing systems, not a percentage of correctness.
- **Long articles.** For the 20 long articles the intervals are wide and overlap, so no system is clearly better. The cloud build used 1 or 2 parts for these articles and merged them without failure.
- **Facts.** Three cloud summaries (one XSum article and two CNN/DailyMail articles) were read against their articles. All statements in them were supported by the article. Three is too few to say how often the cloud model gets a fact wrong, and the published research says it does happen (Maynez and others, 2020).

## Limits of this evaluation

- The articles are news. A web page of documentation, a blog post or a product page is different, and the scores may not carry over. A small set of real pages with references written by the student is prepared (`evaluation/webpages/`) but not yet filled in.
- One reference summary is one person's version. A correct summary in other words scores low on ROUGE.
- BERTScore compares meaning, but it does not check facts, and it is also affected by summary length.
- 100 articles per set, 20 for the long articles, is a small sample. The intervals show how much the averages could move.
- The models are used as they are. Nothing was trained or tuned on these articles. Fine-tuned research systems reach a ROUGE-1 of about 44 on CNN/DailyMail, but they were trained on that dataset, so those figures are not a fair comparison.
- The fact check covers a handful of summaries and is not a measurement.

## What this means in plain words

The project now has a written, repeatable way to measure summary quality, two public datasets with the sample documented, and a first result with both ROUGE and BERTScore. On news, a simple "first three sentences" summary scores higher than the cloud build on both measures, partly because the cloud build writes much longer summaries than the references. A test on real web pages is the next step.
