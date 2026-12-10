"""Draws the fixed evaluation samples from two public summarization datasets.

Datasets (both public, English news with human-written reference summaries):
  CNN/DailyMail 3.0.0, test split  (Hermann et al. 2015; See et al. 2017 version)  reference = the article's highlights
  XSum, test split                 (Narayan et al. 2018)                            reference = one abstractive sentence

Sample: 100 articles from each, drawn with a fixed random seed (42). For CNN/DailyMail, 20 more articles
longer than 6,000 characters are drawn so that the split-and-merge step is exercised.
The article texts are NOT saved in the repository (evaluation/data is ignored by git); only the list of ids
(sample_ids.json) is, so anyone can redraw exactly the same sample with this script.

Run:  python evaluation/make_samples.py
"""
import json
import random
from pathlib import Path

import pandas as pd
from huggingface_hub import hf_hub_download

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
DATA.mkdir(exist_ok=True)
SEED = 42
N = 100
N_LONG = 20
LONG_CHARS = 6000


def load_parquet(repo, filename, revision=None):
    path = hf_hub_download(repo_id=repo, filename=filename, repo_type="dataset", revision=revision)
    return pd.read_parquet(path)


def cnn_dm():
    return load_parquet("abisee/cnn_dailymail", "3.0.0/test-00000-of-00001.parquet")


def xsum():
    # The dataset has a loading script; its parquet copy lives on the 'refs/convert/parquet' branch.
    return load_parquet("EdinburghNLP/xsum", "default/test/0000.parquet", revision="refs/convert/parquet")


def main():
    rng = random.Random(SEED)
    rows, ids = [], {"seed": SEED}

    df = cnn_dm()
    idx = list(range(len(df)))
    rng.shuffle(idx)
    short_pool = [i for i in idx if len(df.iloc[i]["article"]) <= LONG_CHARS]
    long_pool = [i for i in idx if len(df.iloc[i]["article"]) > LONG_CHARS]
    pick = {"cnn_dm": short_pool[:N], "cnn_dm_long": long_pool[:N_LONG]}
    for name, chosen in pick.items():
        ids[name] = [df.iloc[i]["id"] for i in chosen]
        for i in chosen:
            r = df.iloc[i]
            rows.append({"set": name, "id": r["id"], "article": r["article"], "reference": r["highlights"].replace("\n", " ")})

    df = xsum()
    idx = list(range(len(df)))
    rng.shuffle(idx)
    chosen = [i for i in idx if len(df.iloc[i]["document"]) <= LONG_CHARS][:N]
    ids["xsum"] = [str(df.iloc[i]["id"]) for i in chosen]
    for i in chosen:
        r = df.iloc[i]
        rows.append({"set": "xsum", "id": str(r["id"]), "article": r["document"], "reference": r["summary"]})

    with open(DATA / "samples.jsonl", "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    (HERE / "sample_ids.json").write_text(json.dumps(ids, indent=1), encoding="utf-8")
    print({k: len(v) for k, v in ids.items() if k != "seed"}, "rows", len(rows))


if __name__ == "__main__":
    main()
