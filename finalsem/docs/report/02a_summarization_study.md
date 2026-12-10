# Summarization study and the faculty feedback

*Purpose: this chapter answers the faculty's feedback on the project abstract. It studies how text summarization works, compares extractive and abstractive methods, and states which kind this project uses and why.*

## What the faculty asked

The abstract was evaluated on 6 December 2026. It was accepted, with the grade Fair, and the faculty asked for three improvements before the project approach is finalized:

| # | Faculty comment | What was done | Where to read it |
|---|---|---|---|
| 1 | Conduct a literature study covering summarization fundamentals, extractive versus abstractive techniques, and the distinction between them. | A literature study, in this chapter. | This chapter |
| 2 | Define a summary-quality evaluation methodology using metrics such as ROUGE variants and a semantic-quality measure such as BERTScore. | A written method with ROUGE-1, ROUGE-2, ROUGE-Lsum and BERTScore, and a script that runs it. | The chapter "Judging summary quality" |
| 3 | Identify and document the datasets used for developing and evaluating the summarization model. | Two public datasets, CNN/DailyMail and XSum, drawn with a fixed random seed, with the list of article ids saved in the repository. | The chapter "Judging summary quality" |

The study was written after the feedback, not before the build. The mid-semester report carries the same study and the first measurement, made on the cloud version. This report repeats the measurement on the in-browser version and compares the two.

## What summarization is

Summarizing means shortening a text while keeping its most important points. A good summary has four qualities: it covers the main points, it is short, it says nothing that the text does not say (it is faithful), and it reads well. These pull against each other. A shorter summary leaves out more, and a summary written in new words has more chances to get a fact wrong.

Research on automatic summarization splits the methods into two families, extractive and abstractive.

## Extractive summarization

An extractive method does not write anything. It picks the most important sentences of the text and shows them as they are.

- **Lead baseline.** News articles put the key facts first, so the first three sentences ("Lead-3") are already a strong summary of a news article. Every newer method is compared with this baseline (See, Liu and Manning, 2017).
- **Graph methods.** TextRank (Mihalcea and Tarau, 2004) treats each sentence as a point, joins sentences that share words, and ranks them the way a search engine ranks pages: a sentence is important if many important sentences are similar to it. The top sentences are shown in their original order.
- **Learned selection.** Later work trained a neural network to decide which sentences to keep, using a pretrained language encoder (Liu and Lapata, 2019).

Extractive methods are simple and cheap. They cannot invent a fact, because every word came from the text. Their weaknesses are that the result can read in a choppy way, that sentences may repeat each other, and that a sentence cannot be shortened, so a summary of a long page is still made of long sentences.

## Abstractive summarization

An abstractive method writes new sentences, the way a person would summarize in their own words.

- **Neural sequence models.** The first models read the text and wrote a short version word by word. Rush, Chopra and Weston (2015) did this for single sentences, and Nallapati and others (2016) for whole news articles.
- **Copying and writing together.** The pointer-generator network (See, Liu and Manning, 2017) can copy a word from the text when it needs an exact name or number and write a new word otherwise. It was built to reduce wrong facts and repeated sentences.
- **Pretrained models.** BART (Lewis and others, 2020) and PEGASUS (Zhang and others, 2020) first learn from very large amounts of text and are then trained on summaries. They improved the scores on the standard datasets.
- **Large language models used by instruction.** A large language model needs no training for summarizing. It is given the text and an instruction such as "summarize this in three sentences" (a "prompt"). Goyal, Li and Durrett (2022) found that readers preferred such summaries over those of models trained for the task, even though the automatic scores were lower. Zhang and others (2023) compared many large models on news articles and found that readers rated the summaries of the best instruction-following models as about as good as those written by freelance writers.

Abstractive summaries are shorter and read better. Their main weakness is faithfulness: a model can state something the text does not say. Maynez and others (2020) measured this and found that a large share of abstractive summaries contain statements that are not supported by the source.

## The two families side by side

| | Extractive | Abstractive |
|---|---|---|
| What it produces | Sentences copied from the text | New sentences written by the model |
| Can it state something the text does not say? | No, every word came from the text | Yes, this is the main risk |
| Readability | Can be choppy and repeat itself | Usually smooth and shorter |
| Compression | Limited to whole sentences | Can compress and rephrase |
| Effort | No training, cheap to run | A model is needed (trained, or a large model used by instruction) |
| Typical weakness | Misses points spread over many sentences | Invented or distorted details |

## Long texts

A model can read only a limited amount of text at one time, and it pays less attention to the middle of a long input (Liu and others, 2023). The usual answer is to summarize in stages: cut the text into parts, summarize each part, then summarize the part summaries. Wu and others (2021) used this recursive method to summarize whole books. The extension does the same on a smaller scale: parts of about 6,000 characters, one summary per part, then a merge step. This matters more for the small model of this version, which has a smaller input limit than the cloud model of the earlier version.

## How summaries are judged

Reading every summary by hand is slow, so automatic scores are used, always against a reference summary written by a person.

- **ROUGE** (Lin, 2004) counts how many words, or runs of words, the summary shares with the reference. ROUGE-1 counts single words, ROUGE-2 counts pairs of neighbouring words, and ROUGE-L uses the longest run of words in the same order (the "Lsum" form works sentence by sentence). The scores are reported as F1, a balance between recall (how much of the reference is found) and precision (how much of the summary is in the reference).
- **BERTScore** (Zhang and others, 2020) compares the meaning of words instead of the exact spelling. Each word is turned into a vector by a language model, and words in the summary are matched with the closest words in the reference. A summary that uses different words with the same meaning still scores well.
- **Limits.** ROUGE rewards exact words and also rewards length, so a longer summary tends to score higher. BERTScore handles rewording better but does not check facts. Neither score tells whether a statement is true. For that reason this project reports the length of every summary next to the scores, and reads samples by hand.

## Which kind of summarizer this project is

The extension is **abstractive and uses a large language model by instruction**. It trains no model. It sends each part of the page text to a model with a written prompt (in this version a small model, Llama 3.2 1B, that runs inside the browser; the earlier version used the cloud model Gemini) and merges the answers.

| Question | Answer and reason |
|---|---|
| Why abstractive? | A web page is not always a news story with its key facts first. A person wants a short, readable overview, which sentence selection cannot give for a long page. |
| Why no training? | There is no training set of web pages with summaries, and training needs time and hardware that the project does not have. A model used by instruction works on any page. |
| What is the risk? | Invented or distorted details (Maynez and others, 2020). The prompt tells the model to use only the page text, and the quality method below measures the result. |
| Why still look at extractive methods? | They are the fair comparison. If the model does not beat "copy the first three sentences" on a measure, that must be reported. The method below includes Lead-3 and TextRank for this reason. |

## What this changed in the project

- The split-and-merge design was chosen earlier for a practical reason, the model's input limit. This study shows that it is a recognized method (Wu and others, 2021).
- The project now has a written way to measure summary quality, a fixed sample of public articles, two extractive baselines, and a script that repeats the whole measurement.
- The report states plainly that the models are used as they are. They were not trained or tuned by the project.
- The same sample and the same scoring were used for the cloud version (mid-semester) and the in-browser version (final semester), so the two results can be compared directly.

## References for this chapter

1. Hermann, K. M., Kočiský, T., Grefenstette, E., Espeholt, L., Kay, W., Suleyman, M., & Blunsom, P. (2015). Teaching machines to read and comprehend. *Advances in Neural Information Processing Systems 28*. arXiv:1506.03340.
2. Mihalcea, R., & Tarau, P. (2004). TextRank: Bringing order into text. *Proceedings of EMNLP 2004*, pp. 404–411.
3. Lin, C.-Y. (2004). ROUGE: A package for automatic evaluation of summaries. *Text Summarization Branches Out*, pp. 74–81.
4. Rush, A. M., Chopra, S., & Weston, J. (2015). A neural attention model for abstractive sentence summarization. *Proceedings of EMNLP 2015*, pp. 379–389.
5. Nallapati, R., Zhou, B., dos Santos, C., Gulçehre, Ç., & Xiang, B. (2016). Abstractive text summarization using sequence-to-sequence RNNs and beyond. *Proceedings of CoNLL 2016*, pp. 280–290.
6. See, A., Liu, P. J., & Manning, C. D. (2017). Get to the point: Summarization with pointer-generator networks. *Proceedings of ACL 2017*, pp. 1073–1083.
7. Narayan, S., Cohen, S. B., & Lapata, M. (2018). Don't give me the details, just the summary! Topic-aware convolutional neural networks for extreme summarization. *Proceedings of EMNLP 2018*, pp. 1797–1807.
8. Liu, Y., & Lapata, M. (2019). Text summarization with pretrained encoders. *Proceedings of EMNLP-IJCNLP 2019*, pp. 3730–3740.
9. Lewis, M., Liu, Y., Goyal, N., Ghazvininejad, M., Mohamed, A., Levy, O., Stoyanov, V., & Zettlemoyer, L. (2020). BART: Denoising sequence-to-sequence pre-training for natural language generation, translation, and comprehension. *Proceedings of ACL 2020*, pp. 7871–7880.
10. Zhang, J., Zhao, Y., Saleh, M., & Liu, P. J. (2020). PEGASUS: Pre-training with extracted gap-sentences for abstractive summarization. *ICML 2020*. arXiv:1912.08777.
11. Zhang, T., Kishore, V., Wu, F., Weinberger, K. Q., & Artzi, Y. (2020). BERTScore: Evaluating text generation with BERT. *ICLR 2020*. arXiv:1904.09675.
12. Maynez, J., Narayan, S., Bohnet, B., & McDonald, R. (2020). On faithfulness and factuality in abstractive summarization. *Proceedings of ACL 2020*, pp. 1906–1919.
13. Wu, J., Ouyang, L., Ziegler, D. M., Stiennon, N., Lowe, R., Leike, J., & Christiano, P. (2021). Recursively summarizing books with human feedback. arXiv:2109.10862.
14. Goyal, T., Li, J. J., & Durrett, G. (2022). News summarization and evaluation in the era of GPT-3. arXiv:2209.12356.
15. Zhang, T., Ladhak, F., Durmus, E., Liang, P., McKeown, K., & Hashimoto, T. B. (2023). Benchmarking large language models for news summarization. arXiv:2301.13848.
16. Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2023). Lost in the middle: How language models use long contexts. arXiv:2307.03172.

## What this means in plain words

There are two ways to make a summary: pick the best sentences, or write new ones. This project writes new ones with a ready-made model, so it needs a way to check that the summaries are good and that they do not invent facts. The next chapter sets out that check and reports what it found.
