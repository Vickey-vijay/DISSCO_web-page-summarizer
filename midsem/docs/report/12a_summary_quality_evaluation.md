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

These datasets were chosen because they come with summaries written by people, which web pages do not. They are news, not the web pages the extension is made for. For that reason a set of real web pages was added; it is reported further down.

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

## Test on real web pages

The datasets above are news. The extension is used on other pages, so 20 real pages were also tested: developer and product documentation, a book chapter, tutorials, encyclopedia and science articles, essays and blog posts, health and ocean fact sheets, and help and product pages. They run from about 1,500 to 28,000 characters, and more than half are longer than 6,000. Pages that showed a bot check or gave almost no text were left out. The text was read from each page with the extension's own page reader, and the addresses and date are listed in `evaluation/webpages/pages.csv`.

**How the reference summaries were made.** No ready-made references exist for these pages. They were prepared with a general-purpose AI language model, different from the models being evaluated, from the full page text. Each is 2 to 4 sentences (56 words on average) and uses only what the page says. They were written and saved in the repository before either build summarized the pages. No person wrote them by hand, so they are weaker evidence than the publisher-written references of the two datasets, and they may favour summaries written in a similar style.

**How coverage and faithfulness were rated.** The same AI model also read each model summary against its page and gave two marks from 1 to 5: coverage (are the main points there?) and faithfulness (does it say only what the page says?). The build names were hidden and the order shuffled, but the format often shows which build wrote a summary, so the rating was not fully blind. It is not a rating by independent people. A reason for every mark below 4 is in `pages.csv`.

**Web pages, 20 pages** (reference summaries average 56 words)

| System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words | Share of page |
|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 31.8 [27.2, 36.3] | 8.3 [5.1, 11.7] | 27.0 [22.6, 31.5] | 15.4 [9.7, 20.6] | 64 | 7% |
| TextRank (extractive) | 25.5 [20.6, 30.6] | 5.8 [3.3, 8.7] | 20.4 [16.3, 24.7] | 2.2 [-6.9, 11.0] | 178 | 15% |
| Cloud build, Gemini 3.5 Flash-Lite (abstractive) | 33.5 [30.8, 36.4] | 10.4 [8.5, 12.6] | 28.8 [25.8, 32.1] | 20.3 [17.1, 23.4] | 150 | 16% |

| Rating, mean of 20 pages (1 to 5) | Coverage | Faithfulness | Summaries rated 4 or 5 for faithfulness |
|---|---|---|---|
| Cloud build | 4.5 | 4.8 | 20 of 20 |

- On ROUGE and BERTScore the cloud build has a higher average than Lead-3, but the intervals overlap, so the two are not clearly different. It is above TextRank.
- TextRank does badly here. It picks long stretches of page text, such as code and lists, and averages 178 words.
- In the reading, no cloud summary was found to say anything seriously wrong. The lower marks were for points left out.

## Limits of this evaluation

- The two large sets are news. The web-page set is small (20 pages), and its references and ratings were prepared with an AI language model and not by independent people.
- One reference summary is one person's version. A correct summary in other words scores low on ROUGE.
- BERTScore compares meaning, but it does not check facts, and it is also affected by summary length.
- 100 articles per set, 20 for the long articles, is a small sample. The intervals show how much the averages could move.
- The models are used as they are. Nothing was trained or tuned on these articles. Fine-tuned research systems reach a ROUGE-1 of about 44 on CNN/DailyMail, but they were trained on that dataset, so those figures are not a fair comparison.
- The fact check covers a handful of summaries and is not a measurement.

## What this means in plain words

The project has a written, repeatable way to measure summary quality, two public datasets with the sample documented, and a set of 20 real web pages. On news, a simple "first three sentences" summary scores higher than the cloud build on both measures, partly because the cloud build writes much longer summaries than the references. On real web pages the cloud build is not clearly different from it on the automatic scores, and in the reading it covered the pages well and stayed faithful.
