"""Two simple extractive baselines, so the project's abstractive summaries have something to be compared with.

  lead3     the first three sentences of the article
  textrank  the three most central sentences (graph ranking over word overlap, Mihalcea and Tarau 2004),
            printed in the order they appear in the article

Writes evaluation/outputs/lead3.jsonl and textrank.jsonl in the same format as the model runs.
Run:  python evaluation/baselines.py
"""
import json
import math
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
STOP = set("a an the and or but of to in on at for with by from as is are was were be been it its this that these those he she they we you i his her their our your not no do does did has have had will would can could may might".split())


def sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'‘“(])", text)
    return [p for p in parts if len(p.split()) >= 3]


def words(sentence):
    return [w for w in re.findall(r"[a-z0-9]+", sentence.lower()) if w not in STOP]


def textrank(sents, k=3, d=0.85, iters=50):
    n = len(sents)
    if n <= k:
        return list(range(n))
    toks = [set(words(s)) for s in sents]
    w = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j and toks[i] and toks[j]:
                common = len(toks[i] & toks[j])
                if common:
                    w[i, j] = common / (math.log(len(toks[i]) + 1) + math.log(len(toks[j]) + 1))
    row = w.sum(axis=1)
    row[row == 0] = 1
    m = w / row[:, None]
    r = np.ones(n) / n
    for _ in range(iters):
        r = (1 - d) / n + d * m.T @ r
    return sorted(np.argsort(-r)[:k].tolist())


def main():
    files = [HERE / "data" / name for name in ("samples.jsonl", "web_pages.jsonl")]
    rows = [json.loads(l) for f in files if f.exists() for l in f.read_text(encoding="utf-8").split("\n") if l.strip()]
    (HERE / "outputs").mkdir(exist_ok=True)
    with open(HERE / "outputs" / "lead3.jsonl", "w", encoding="utf-8") as f3, open(HERE / "outputs" / "textrank.jsonl", "w", encoding="utf-8") as ft:
        for r in rows:
            s = sentences(r["article"])
            f3.write(json.dumps({"set": r["set"], "id": r["id"], "summary": " ".join(s[:3])}, ensure_ascii=False) + "\n")
            ft.write(json.dumps({"set": r["set"], "id": r["id"], "summary": " ".join(s[i] for i in textrank(s))}, ensure_ascii=False) + "\n")
    print("wrote lead3.jsonl and textrank.jsonl for", len(rows), "articles")


if __name__ == "__main__":
    main()
