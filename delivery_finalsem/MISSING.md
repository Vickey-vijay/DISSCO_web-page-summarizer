# Still missing or placeholder (final-semester delivery)

## Placeholders to fill with the client's own details
- Student name, BITS ID, degree program, course number and title, organization name and location, month and year (report cover, certificate, KT cover, deck title/closing, abstract).
- Mentor name, designation, place, date and signature lines on the certificate page (4 x `[Insert]`); abstract supervisor and email fields.
- Acknowledgements section of the report is an `[Insert Acknowledgements ...]` placeholder.

## "[to be measured]" items
- 17 in the report and 3 in the KT. Examples: nothing has been measured on the client's laptop (Iris Xe, 16 GB, Chrome 156; facts known from photos only); the real speed there, memory use of the loaded model, and the setup time on that laptop are open. One row of the network table (`*.hf.co`) is not explained in the repository.

## Page count against target
- Final report: 293 pages (about 83,700 words, about 100 figures) - far above the 30-50 target. KT: 70 pages. Deck: 26 slides. Abstract: 6 pages. Cutting the report means dropping chapters/figures (a decision for Vickey).

## The real-web-page test and evaluation
- The 20 real-page reference summaries and the coverage/faithfulness ratings were written by a general-purpose language model, not by the client or any person. The report, deck (slide 22) and viva answers say so. No human rating of summaries exists; this is weaker evidence than the dataset references.
- The in-browser build was scored reading whole pages; on built-in graphics the shipped extension shortens long pages, so results there could differ.

## Tests (re-run 18 Dec 2026)
- Unit tests: 93 of 93 pass. Browser scenarios (pretend model): 31 of 31 pass. These match the counts in the documents. The 15 Windows script checks were not re-run today.
- Real-model runs were done on the developer laptop only (NVIDIA and Intel); none on the client's laptop. A manual check in real Chrome (`MANUAL_SMOKE_TEST`) is not recorded.

## Other
- The deck was rebuilt (24 to 26 slides: two new slides with ROUGE/BERTScore and the real-web-page results). The abstract file is the current abstract (same content as `abstract\Abstract_Jeffy_PageSummarizer_V2.docx`).
- No tags moved. Nothing sent to anyone.
