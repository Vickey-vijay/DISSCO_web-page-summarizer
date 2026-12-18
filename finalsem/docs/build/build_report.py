"""Builds the final-semester report (.docx + PDF) and the KT document (.docx + PDF) from the
Markdown chapters in finalsem/docs/report/ and finalsem/docs/kt/, using the same converter as the
mid-semester documents (midsem/docs/build/md2docx.py, imported and not edited).

Run:  python -I finalsem/docs/build/build_report.py [report|kt|all]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MID = HERE.parents[2] / "midsem" / "docs" / "build"
sys.path.insert(0, str(MID))
import md2docx  # noqa: E402
import word_tools  # noqa: E402

DOCS = HERE.parent
COMMON = dict(
    title="AI-Powered Web Page Summarizer",
    subtitle="A Chrome Extension with a Cloud Engine (V1) and an In-Browser Local Model (V2)",
    student_name="[Insert Student Name]",
    bits_id="[Insert BITS ID]",
    degree="[Insert Degree Program]",
    date_line="[Insert Month and Year]",
)

PROGRESS = {
    "completed": [
        ("Version 1 (mid-semester)", [
            "Chrome extension with the cloud engine, text extraction, chunking, merging, popup and options, tested and delivered.",
        ]),
        ("Version 2: in-browser model", [
            "Graphics-card check, model choice, first-run download with progress, caching, offline use, and the offscreen page that runs the model.",
            "Short answers and shortened reading of long pages on built-in graphics, a Quality setting, and plain-English errors with retries.",
        ]),
        ("Response to the abstract review", [
            "Summarization study, evaluation method, ROUGE and BERTScore on 220 articles from two public datasets, and a test on 20 real web pages.",
        ]),
        ("Testing and documents", [
            "93 unit tests, 31 browser scenarios with a pretend model, 15 script checks, and real-model runs on two graphics chips.",
            "Final report, knowledge-transfer document and presentation.",
        ]),
    ],
    "remaining": [
        ("Not yet done", [
            "Run on the client's own laptop and measure the real speed there.",
            "A rating of the summaries by people.",
        ]),
    ],
}

REPORT = dict(
    COMMON,
    report_kind="Final-Semester Report (Version 2)",
    short_title="AI-Powered Web Page Summarizer - Final-Semester Report",
    cover_rows=[("Student Name", "[Insert Student Name]"), ("BITS ID", "[Insert BITS ID]"), ("Degree Program", "[Insert Degree Program]"), ("Project Carried Out At", "[Insert Organization Name & Location]")],
    progress=PROGRESS,
    base_dir=str(DOCS),
    chapters=sorted(str(p.relative_to(DOCS)) for p in (DOCS / "report").glob("*.md") if not p.name.endswith("_full.md")),
)

KT = dict(
    COMMON,
    report_kind="Knowledge Transfer Document (Version 2)",
    short_title="Page Summarizer - Knowledge Transfer (V2)",
    cover_rows=[("Prepared for", "[Insert Student Name]"), ("BITS ID", "[Insert BITS ID]")],
    front_matter=False,
    base_dir=str(DOCS),
    chapters=sorted(str(p.relative_to(DOCS)) for p in (DOCS / "kt").glob("*.md") if not p.name.endswith("_full.md")),
)


def build(name, cfg, out_name):
    out = DOCS / out_name
    info = md2docx.build_document(cfg, out)
    print(f"[{name}] built {out.name}: {info}")
    stats = word_tools.refresh_and_export(out, out.with_suffix(".pdf"))
    print(f"[{name}] Word says: {stats['pages']} pages, {stats['words']} words, PDF {stats['pdf_bytes'] / 1024:.0f} KB")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("report", "all"):
        build("report", REPORT, "FinalSem_Report.docx")
    if what in ("kt", "all"):
        build("kt", KT, "KT_Document.docx")
