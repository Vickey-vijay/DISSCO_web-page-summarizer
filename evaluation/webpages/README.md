# Own test set of web pages

News datasets are not web pages, so the evaluation also has a small set of pages of the kind the extension is used on: documentation, articles, blog posts, fact sheets, help and product pages.

## How it was built

1. 20 pages of different kinds and lengths (more than half longer than 6,000 characters). Pages that showed a bot check or gave almost no text were left out.
2. `node evaluation/make_web_samples.mjs` reads each page with the extension's own page reader into `evaluation/data/` (not stored in git).
3. A reference summary of each page, 2 to 4 sentences, was prepared with a general-purpose AI language model, different from the evaluated models, and saved **before** any evaluated model summarized the pages. No person wrote them by hand.
4. Both builds ran on the page text, then `evaluation/score.py` scored them like the datasets.
5. The same AI model rated each summary from 1 to 5 for **coverage** and **faithfulness**, with build names hidden and order shuffled. The formats differ, so this was not fully blind.

## Files

- `pages.csv`: one row per page with the address, date, reference summary, the ratings and a reason for every rating below 4.

## Limits

Small set; references and ratings are not from independent people.
