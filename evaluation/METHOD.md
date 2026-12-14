# How the summaries are evaluated

This folder answers the faculty's feedback on the abstract (6 December 2026): define an evaluation method with ROUGE and a semantic measure such as BERTScore, and identify and document the datasets.

## Datasets

| Dataset | Split used | What it is | Reference summary | Sample |
|---|---|---|---|---|
| CNN/DailyMail 3.0.0 (Hermann et al. 2015; See et al. 2017) | test | News articles | The article's bullet-point highlights, written by the publisher (about 52 words) | 100 articles of at most 6,000 characters, plus 20 articles longer than 6,000 characters |
| XSum (Narayan et al. 2018) | test | BBC news articles | One abstractive sentence (about 21 words) | 100 articles of at most 6,000 characters |

- Both are public research datasets, downloaded from Hugging Face (`abisee/cnn_dailymail`, `EdinburghNLP/xsum`).
- The sample is drawn with a fixed random seed (42) by `make_samples.py`. The list of article ids is in `sample_ids.json`, so the same sample can be redrawn exactly. The article texts are not stored in the repository.
- The 20 long CNN/DailyMail articles exist to make the system cut the text into several parts and merge them, which short articles never do.
- News is not the same as web pages. These sets were chosen because they have human-written reference summaries, which web pages do not. This is a limit, listed below.

## Web pages

20 real pages (`webpages/pages.csv`), text read with the extension's own page reader (`make_web_samples.mjs`, saved to `data/web_pages.jsonl`). Reference summaries of 2 to 4 sentences were prepared with a general-purpose AI language model, different from the evaluated models, and saved before either build summarized the pages. The same model rated coverage and faithfulness from 1 to 5 with build names hidden and order shuffled (not fully blind, because the formats differ).

## Systems compared

| System | What it is | How it was run |
|---|---|---|
| Lead-3 | Extractive: the first three sentences | `baselines.py` |
| TextRank | Extractive: the three most central sentences | `baselines.py` |
| Cloud build | The mid-semester extension: its own pipeline and prompt, model `gemini-3.5-flash-lite`, shipped default settings | `run_cloud.mjs` |
| In-browser build | The final-semester extension: its own pipeline and prompt, model Llama 3.2 1B (4-bit), short-answer mode as on built-in graphics, the whole article read | `run_local.mjs` |

The pipelines and prompts are the shipped ones. Nothing was tuned on these articles. The models are used as they are, without training.

## Metrics

- **ROUGE-1, ROUGE-2, ROUGE-Lsum** (Lin 2004), F1, with stemming, from the `rouge-score` package. Sentences are split before ROUGE-Lsum so that the longest-common-sequence is counted sentence by sentence. List dashes and line breaks are removed from every summary first, so only words are compared.
- **BERTScore F1** (Zhang et al. 2020), `bert-score` package, model `roberta-large`, English, rescaled with the package baseline so that unrelated text scores near 0.
- **Length** in words, because ROUGE rewards longer summaries. The reference length is shown in every table.
- **Confidence interval.** Each mean has a 95 percent bootstrap interval (2,000 resamples of the articles). Two systems whose intervals overlap are not clearly different.
- **Failures.** An article on which a system failed is left out of that system's mean and counted in the "failed" column.

## What the scores can and cannot say

- ROUGE counts shared words. A summary that is correct but worded differently scores low. BERTScore reduces this problem but neither score checks whether a statement is true.
- The reference summaries are one person's version. Another correct summary of the same article would score differently.
- Fine-tuned research models reach ROUGE-1 near 44 on CNN/DailyMail. Those models were trained on this dataset. The systems here are used as they are, so the numbers are not comparable with them.
- 100 articles per set is a small sample, which is why the intervals are shown.
- No human rating was made in this evaluation. The web-page ratings were made by an AI language model.

## Repeat it

```
python evaluation/make_samples.py            draw the sample (downloads the two datasets)
node evaluation/make_web_samples.mjs         read the 20 web pages (pages may have changed since)
node evaluation/run_cloud.mjs                cloud build (needs the Gemini key in the Gemini_API variable)
node evaluation/run_local.mjs                in-browser build, Llama 3.2 1B
python evaluation/baselines.py               Lead-3 and TextRank
python evaluation/score.py                   ROUGE, BERTScore, intervals; writes results/
```

The raw summaries of every system are in `outputs/*.jsonl`, so nobody has to take the tables on trust.
