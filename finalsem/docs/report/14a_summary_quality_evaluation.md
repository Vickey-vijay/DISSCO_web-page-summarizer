# Judging summary quality

*Purpose: this chapter sets out how the quality of the summaries is measured, names the datasets, and reports the measurement for both builds, the cloud build of the mid-semester and the in-browser build of the final semester.*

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
| Cloud build | The mid-semester extension as it shipped: its own splitting, merging and prompt, with the cloud model `gemini-3.5-flash-lite`. |
| In-browser build | The final-semester extension: its own splitting, merging and prompt, with Llama 3.2 1B (4-bit) running on the graphics card. Answers are kept short, as they are on built-in graphics, and the whole article is read. |

Both pipelines and prompts are the shipped ones. Nothing was tuned on these articles. The in-browser run used the real model in a hidden Chromium on the RTX 3050 laptop and took a few seconds per article.

## The measures

- **ROUGE-1, ROUGE-2 and ROUGE-Lsum** (Lin, 2004), reported as F1 with word stemming. They count shared single words, shared word pairs, and the longest shared run of words, sentence by sentence. List dashes and line breaks are removed from every summary first, so only the words are compared.
- **Length.** ROUGE rewards longer summaries, so the average words per summary and the summary's share of the article are shown next to every score.
- **Confidence interval.** Every score is the average over the articles, with a 95 percent interval in brackets, found by resampling the articles 2,000 times. When two intervals overlap, the two systems are not clearly different.
- **BERTScore** (Zhang and others, 2020), F1, with the `roberta-large` model in English, rescaled with its baseline so that unrelated text scores near 0. It compares the meaning of words through a language model, so a correct rewording is not punished as much as by ROUGE.
- **Spot check of facts.** Neither ROUGE nor BERTScore checks whether a statement is true. A small number of summaries were therefore read against their articles by hand. This is a reading by the project, not a rating by independent people.

## Results

All 220 articles were summarized by both builds, with no failures. The scores are on a 0 to 100 scale.

**CNN/DailyMail, 100 articles** (reference summaries average 52 words)

| System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words | Share of article |
|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 40.1 [38.1, 42.4] | 17.5 [15.5, 19.6] | 35.8 [33.6, 38.1] | 24.9 [22.4, 27.5] | 75 | 15% |
| TextRank (extractive) | 33.1 [30.9, 35.5] | 12.6 [10.8, 14.5] | 29.4 [27.1, 31.7] | 18.8 [16.3, 21.3] | 99 | 19% |
| Cloud build, Gemini 3.5 Flash-Lite (abstractive) | 32.4 [30.8, 33.9] | 13.5 [12.2, 14.8] | 30.1 [28.6, 31.5] | 20.9 [19.0, 22.9] | 151 | 30% |
| In-browser build, Llama 3.2 1B (abstractive) | 36.0 [34.2, 38.0] | 12.7 [11.2, 14.4] | 32.7 [30.9, 34.7] | 26.2 [23.9, 28.6] | 46 | 9% |

**CNN/DailyMail, 20 long articles** (reference summaries average 66 words)

| System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words | Share of article |
|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 34.6 [29.5, 39.3] | 12.8 [8.8, 17.2] | 30.1 [25.2, 34.8] | 16.5 [10.7, 22.2] | 80 | 6% |
| TextRank (extractive) | 32.6 [28.8, 36.3] | 10.8 [7.4, 14.7] | 28.0 [24.6, 31.7] | 14.1 [9.5, 19.0] | 127 | 10% |
| Cloud build, Gemini 3.5 Flash-Lite (abstractive) | 33.0 [28.6, 37.5] | 12.1 [9.3, 15.0] | 29.4 [25.4, 33.5] | 17.8 [13.8, 22.0] | 156 | 12% |
| In-browser build, Llama 3.2 1B (abstractive) | 33.2 [28.7, 38.0] | 9.7 [6.5, 13.3] | 30.1 [26.1, 34.4] | 18.2 [13.2, 23.2] | 83 | 7% |

**XSum, 100 articles** (reference summaries average 21 words)

| System | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words | Share of article |
|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 18.4 [17.0, 19.8] | 2.6 [2.0, 3.4] | 14.6 [13.4, 15.6] | 16.7 [14.8, 18.5] | 59 | 27% |
| TextRank (extractive) | 16.3 [15.1, 17.4] | 2.8 [2.3, 3.4] | 13.2 [12.2, 14.2] | 12.3 [10.7, 13.9] | 91 | 36% |
| Cloud build, Gemini 3.5 Flash-Lite (abstractive) | 15.7 [14.7, 16.8] | 4.5 [3.9, 5.2] | 13.4 [12.5, 14.4] | 14.5 [12.5, 16.4] | 137 | 54% |
| In-browser build, Llama 3.2 1B (abstractive) | 21.0 [19.4, 22.7] | 4.0 [2.9, 5.1] | 16.6 [15.3, 18.0] | 22.6 [20.5, 24.6] | 43 | 18% |

The raw summaries are in `evaluation/outputs/`, and the full table is in `evaluation/results/RESULTS.md`.

## How to read the results

- **Length changes the scores.** The in-browser build writes short answers (43 to 83 words), close to the reference length. The cloud build writes an overview with bullet points of 137 to 156 words. ROUGE F1 favours the length that is close to the reference, so most of the gap between the two builds comes from how long each one writes, not from one model understanding the page better. The two builds are not a like-for-like test of the two models.
- **Copying the first three sentences is hard to beat on news.** On CNN/DailyMail Lead-3 has the highest ROUGE-1 (40.1) and ROUGE-2 (17.5). The in-browser build comes next on ROUGE-1 (36.0) and is clearly above the cloud build (32.4), where the intervals do not overlap.
- **On XSum the abstractive builds do better where it counts.** The XSum reference is one sentence in new words. The in-browser build has the highest ROUGE-1 (21.0) and ROUGE-Lsum (16.6). Both abstractive builds have a higher ROUGE-2 (4.0 and 4.5) than the extractive baselines (2.6 and 2.8). Intervals on ROUGE-1 for the in-browser build and Lead-3 overlap a little, so that gap is small.
- **Meaning (BERTScore).** On CNN/DailyMail the in-browser build has the highest value (26.2), but its interval overlaps with Lead-3 (24.9), so the two are not clearly different; it is clearly above the cloud build (20.9). On XSum it is clearly the highest (22.6, against 16.7 for Lead-3 and 14.5 for the cloud build). BERTScore values are rescaled and look low; they are for comparing systems, not a percentage of correctness.
- **Long articles.** For the 20 long articles all intervals overlap. Both builds cut these articles into parts (the cloud build 1 or 2, the in-browser build 2) and merged the summaries without failure.
- **Facts.** Seven summaries were read against their articles: four from the in-browser build (two XSum, two CNN/DailyMail) and three from the cloud build. All three cloud summaries were supported by the article. Of the four in-browser summaries, two were correct, one was correct but vague (it called the person "the actress" without naming her and repeated itself), and one slightly garbled a detail (it said a husband's holiday was delayed, when the holiday was the couple's). This shows the risk that the study describes for abstractive summaries. It is too small a sample to give a rate.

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
| In-browser build, Llama 3.2 1B (abstractive) | 35.6 [32.2, 39.3] | 9.6 [7.0, 12.4] | 31.0 [28.0, 34.3] | 27.1 [23.9, 30.7] | 74 | 7% |

| Rating, mean of 20 pages (1 to 5) | Coverage | Faithfulness | Rated 4 or 5 for faithfulness | Rated 1 or 2 for faithfulness |
|---|---|---|---|---|
| Cloud build | 4.5 | 4.8 | 20 of 20 | 0 of 20 |
| In-browser build | 2.7 | 3.1 | 8 of 20 | 7 of 20 |

- On BERTScore the in-browser build is highest (27.1), above the cloud build (20.3) and Lead-3 (15.4). The gap to the cloud build is narrow. On ROUGE-1 its interval overlaps with the cloud build and Lead-3, so no clear difference.
- The reading says the opposite of what the scores suggest. The cloud build was rated far higher for both coverage and faithfulness.
- Seven in-browser summaries contained a serious error. For example, one said the page's point did not apply to programming languages, which the page argues it does; another said a refactoring had greatly improved the code, although the page concludes it was a mistake.
- So a short summary can match a reference well in words and meaning and still state something false. The automatic scores must not be read as a measure of truth.
- The in-browser build read each whole page here. On built-in graphics the shipped extension shortens very long pages, so its results on the longest pages could differ there.
- TextRank does badly here. It picks long stretches of page text, such as code and lists, and averages 178 words.

## Limits of this evaluation

- The two large sets are news. The web-page set is small (20 pages), and its references and ratings were prepared with an AI language model and not by independent people.
- One reference summary is one person's version. A correct summary in other words scores low on ROUGE.
- BERTScore compares meaning, but it does not check facts, and it is also affected by summary length.
- 100 articles per set, 20 for the long articles, is a small sample. The intervals show how much the averages could move.
- The models are used as they are. Nothing was trained or tuned on these articles. Fine-tuned research systems reach a ROUGE-1 of about 44 on CNN/DailyMail, but they were trained on that dataset, so those figures are not a fair comparison.
- The fact check covers a handful of summaries and is not a measurement.

## What this means in plain words

On news articles, the in-browser model's short summaries score about the same as "the first three sentences" on CNN/DailyMail and clearly higher on the one-sentence XSum references. On real web pages it also has the highest BERTScore, but reading the summaries shows it makes serious errors on about one page in three, while the cloud build did not. The cloud build is the more reliable of the two for content; the in-browser build's advantage is that the page text stays on the computer.
