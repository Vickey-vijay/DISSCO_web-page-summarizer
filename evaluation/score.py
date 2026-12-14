"""Scores every system's summaries against the human reference summaries.

Metrics
  ROUGE-1, ROUGE-2, ROUGE-Lsum  F1, with stemming (rouge-score). Word overlap with the reference.
  BERTScore F1                  roberta-large, English, rescaled with the baseline (bert-score). Meaning
                                overlap: it compares contextual word vectors instead of exact words.
  Length                        mean words per summary (ROUGE rewards longer summaries, so it is shown).
Each mean comes with a 95 percent bootstrap confidence interval (2,000 resamples of the articles).

Systems are read from evaluation/outputs/*.jsonl. Articles where a system failed are left out of that
system's mean and counted in the "failed" column.

Run:  python evaluation/score.py            (needs a graphics card or patience for BERTScore)
Writes evaluation/results/scores.json, per_article.csv and RESULTS.md.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from rouge_score import rouge_scorer

HERE = Path(__file__).resolve().parent
OUT = HERE / "outputs"
RES = HERE / "results"
RES.mkdir(exist_ok=True)

SYSTEMS = [
    ("lead3", "Lead-3 (extractive)"),
    ("textrank", "TextRank (extractive)"),
    ("cloud", "Cloud build: Gemini 3.5 Flash-Lite (abstractive)"),
    ("local-llama", "In-browser build: Llama 3.2 1B (abstractive)"),
    ("local-smollm", "In-browser Fast option: SmolLM2 360M (abstractive)"),
]
SETS = [("cnn_dm", "CNN/DailyMail, 100 articles"), ("cnn_dm_long", "CNN/DailyMail, 20 long articles (over 6,000 characters)"), ("xsum", "XSum, 100 articles"), ("web", "Real web pages, 20 pages")]


def split_sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    return [p for p in re.split(r"(?<=[.!?])\s+", text) if p]


def clean(text):
    """Remove list dashes and line breaks from a summary so that only the words are compared."""
    text = re.sub(r"^\s*[-*•]\s*", "", text, flags=re.M)
    return re.sub(r"\s+", " ", text).strip()


def lsum_form(text):
    return "\n".join(split_sentences(clean(text)))


def boot_ci(values, n=2000, seed=7):
    v = np.asarray(values, dtype=float)
    if len(v) == 0:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    means = [v[rng.integers(0, len(v), len(v))].mean() for _ in range(n)]
    return (float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5)))


def main():
    refs = {}
    art_words = {}
    lines = []
    for name in ("samples.jsonl", "web_pages.jsonl"):
        if (HERE / "data" / name).exists():
            lines += [l for l in (HERE / "data" / name).read_text(encoding="utf-8").split("\n") if l.strip()]
    for line in lines:
        r = json.loads(line)
        refs[(r["set"], r["id"])] = r["reference"]
        art_words[(r["set"], r["id"])] = len(r["article"].split())

    scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeLsum"], use_stemmer=True)
    recs = []  # one row per (system, article)
    failed = {}
    for key, label in SYSTEMS:
        f = OUT / f"{key}.jsonl"
        if not f.exists():
            continue
        last = {}  # a run that was resumed may hold an error line followed by a good one: keep the last line per article
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip():
                o = json.loads(line)
                last[(o["set"], o["id"])] = o
        for o in last.values():
            k = (o["set"], o["id"])
            if k not in refs:
                continue
            if o.get("error") or not o.get("summary"):
                failed[(key, o["set"])] = failed.get((key, o["set"]), 0) + 1
                continue
            pred, ref = lsum_form(o["summary"]), lsum_form(refs[k])
            s = scorer.score(ref, pred)
            recs.append({
                "system": key, "set": o["set"], "id": o["id"],
                "rouge1": s["rouge1"].fmeasure, "rouge2": s["rouge2"].fmeasure, "rougeLsum": s["rougeLsum"].fmeasure,
                "words": len(clean(o["summary"]).split()), "art_words": art_words[k], "ref_words": len(clean(refs[k]).split()),
                "pred": clean(o["summary"]), "ref": clean(refs[k]),
            })
    df = pd.DataFrame(recs)
    if df.empty:
        sys.exit("No summaries found in evaluation/outputs.")

    if "--no-bert" not in sys.argv:
        from bert_score import score as bert_score
        import torch
        device = "cuda" if torch.cuda.is_available() else "cpu"
        print("BERTScore on", device, "for", len(df), "summaries")
        _, _, f1 = bert_score(df["pred"].tolist(), df["ref"].tolist(), lang="en", model_type="roberta-large", rescale_with_baseline=True, batch_size=8, device=device)
        df["bertscore"] = f1.numpy()

    df.drop(columns=["pred", "ref"]).to_csv(RES / "per_article.csv", index=False)

    metrics = ["rouge1", "rouge2", "rougeLsum"] + (["bertscore"] if "bertscore" in df else [])
    table = {}
    for key, label in SYSTEMS:
        for sk, sl in SETS:
            sub = df[(df.system == key) & (df.set == sk)]
            if sub.empty:
                continue
            row = {"n": int(len(sub)), "failed": failed.get((key, sk), 0), "words": float(sub.words.mean()), "compression": float((sub.words / sub.art_words).mean()), "ref_words": float(sub.ref_words.mean())}
            for m in metrics:
                lo, hi = boot_ci(sub[m])
                row[m] = {"mean": float(sub[m].mean()), "lo": lo, "hi": hi}
            table.setdefault(sk, {})[key] = row
    (RES / "scores.json").write_text(json.dumps(table, indent=1), encoding="utf-8")

    names = {"rouge1": "ROUGE-1", "rouge2": "ROUGE-2", "rougeLsum": "ROUGE-Lsum", "bertscore": "BERTScore"}
    md = ["# Evaluation results", "",
          "Scores are F1 on a 0 to 100 scale (BERTScore is rescaled with its baseline, so unrelated text scores near 0). "
          "The bracket is the 95 percent bootstrap interval of the mean. Method: see METHOD.md.", ""]
    for sk, sl in SETS:
        if sk not in table:
            continue
        md += [f"## {sl}", "", "| System | n (failed) | " + " | ".join(names[m] for m in metrics) + " | Words (reference " + f"{next(iter(table[sk].values()))['ref_words']:.0f}) | Summary length as share of article |",
               "|---|---|" + "---|" * len(metrics) + "---|---|"]
        for key, label in SYSTEMS:
            if key not in table[sk]:
                continue
            r = table[sk][key]
            cells = [f"{100 * r[m]['mean']:.1f} [{100 * r[m]['lo']:.1f}, {100 * r[m]['hi']:.1f}]" for m in metrics]
            md.append(f"| {label} | {r['n']} ({r['failed']}) | " + " | ".join(cells) + f" | {r['words']:.0f} | {100 * r['compression']:.0f}% |")
        md.append("")
    (RES / "RESULTS.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
