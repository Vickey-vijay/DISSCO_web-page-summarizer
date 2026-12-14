# Evaluation results

Scores are F1 on a 0 to 100 scale (BERTScore is rescaled with its baseline, so unrelated text scores near 0). The bracket is the 95 percent bootstrap interval of the mean. Method: see METHOD.md.

## CNN/DailyMail, 100 articles

| System | n (failed) | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words (reference 52) | Summary length as share of article |
|---|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 100 (0) | 40.1 [38.1, 42.4] | 17.5 [15.5, 19.6] | 35.8 [33.6, 38.1] | 24.9 [22.4, 27.5] | 75 | 15% |
| TextRank (extractive) | 100 (0) | 33.1 [30.9, 35.5] | 12.6 [10.8, 14.5] | 29.4 [27.1, 31.7] | 18.8 [16.3, 21.3] | 99 | 19% |
| Cloud build: Gemini 3.5 Flash-Lite (abstractive) | 100 (0) | 32.4 [30.8, 33.9] | 13.5 [12.2, 14.8] | 30.1 [28.6, 31.5] | 20.9 [19.0, 22.9] | 151 | 30% |
| In-browser build: Llama 3.2 1B (abstractive) | 100 (0) | 36.0 [34.2, 38.0] | 12.7 [11.2, 14.4] | 32.7 [30.9, 34.7] | 26.2 [23.9, 28.6] | 46 | 9% |

## CNN/DailyMail, 20 long articles (over 6,000 characters)

| System | n (failed) | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words (reference 66) | Summary length as share of article |
|---|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 20 (0) | 34.6 [29.5, 39.3] | 12.8 [8.8, 17.2] | 30.1 [25.2, 34.8] | 16.5 [10.7, 22.2] | 80 | 6% |
| TextRank (extractive) | 20 (0) | 32.6 [28.8, 36.3] | 10.8 [7.4, 14.7] | 28.0 [24.6, 31.7] | 14.1 [9.5, 19.0] | 127 | 10% |
| Cloud build: Gemini 3.5 Flash-Lite (abstractive) | 20 (0) | 33.0 [28.6, 37.5] | 12.1 [9.3, 15.0] | 29.4 [25.4, 33.5] | 17.8 [13.8, 22.0] | 156 | 12% |
| In-browser build: Llama 3.2 1B (abstractive) | 20 (0) | 33.2 [28.7, 38.0] | 9.7 [6.5, 13.3] | 30.1 [26.1, 34.4] | 18.2 [13.2, 23.2] | 83 | 7% |

## XSum, 100 articles

| System | n (failed) | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words (reference 21) | Summary length as share of article |
|---|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 100 (0) | 18.4 [17.0, 19.8] | 2.6 [2.0, 3.4] | 14.6 [13.4, 15.6] | 16.7 [14.8, 18.5] | 59 | 27% |
| TextRank (extractive) | 100 (0) | 16.3 [15.1, 17.4] | 2.8 [2.3, 3.4] | 13.2 [12.2, 14.2] | 12.3 [10.7, 13.9] | 91 | 36% |
| Cloud build: Gemini 3.5 Flash-Lite (abstractive) | 100 (0) | 15.7 [14.7, 16.8] | 4.5 [3.9, 5.2] | 13.4 [12.5, 14.4] | 14.5 [12.5, 16.4] | 137 | 54% |
| In-browser build: Llama 3.2 1B (abstractive) | 100 (0) | 21.0 [19.4, 22.7] | 4.0 [2.9, 5.1] | 16.6 [15.3, 18.0] | 22.6 [20.5, 24.6] | 43 | 18% |

## Real web pages, 20 pages

| System | n (failed) | ROUGE-1 | ROUGE-2 | ROUGE-Lsum | BERTScore | Words (reference 56) | Summary length as share of article |
|---|---|---|---|---|---|---|---|
| Lead-3 (extractive) | 20 (0) | 31.8 [27.2, 36.3] | 8.3 [5.1, 11.7] | 27.0 [22.6, 31.5] | 15.4 [9.7, 20.6] | 64 | 7% |
| TextRank (extractive) | 20 (0) | 25.5 [20.6, 30.6] | 5.8 [3.3, 8.7] | 20.4 [16.3, 24.7] | 2.2 [-6.9, 11.0] | 178 | 15% |
| Cloud build: Gemini 3.5 Flash-Lite (abstractive) | 20 (0) | 33.5 [30.8, 36.4] | 10.4 [8.5, 12.6] | 28.8 [25.8, 32.1] | 20.3 [17.1, 23.4] | 150 | 16% |
| In-browser build: Llama 3.2 1B (abstractive) | 20 (0) | 35.6 [32.2, 39.3] | 9.6 [7.0, 12.4] | 31.0 [28.0, 34.3] | 27.1 [23.9, 30.7] | 74 | 7% |
