# Own test set of web pages (planned, not yet filled)

News datasets are not web pages, so the evaluation also needs a small set of the pages this extension is really used on: documentation, articles, blog posts, product and help pages.

## Protocol

1. Choose 20 pages of different kinds and lengths (at least 5 longer than 6,000 characters). Save the URL, the date, and the page text the extension reads (`node finalsem/project/scripts/dump-page-text.mjs <url>`).
2. The student writes a reference summary of each page, in 2 to 4 sentences, **before** any model summary is generated or read. Use only what the page says. Note the date written in `pages.csv`.
3. Run both builds on the saved page text, then score with `evaluation/score.py` exactly as for the datasets.
4. Rate each model summary by hand from 1 to 5 for **coverage** (are the main points there?) and **faithfulness** (does it say anything the page does not say?). Write a one-line reason for every rating below 4.

## Files

- `pages.csv` is the template: one row per page, with empty columns for the reference summary and the two ratings.
- The reference summaries and ratings are written by the student. They are not generated.

## Status

Not started. Until it is, the report states that the quality numbers come from news datasets only.
