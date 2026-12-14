# How the summaries are scored, in simple words

Read this before the viva. It assumes no background. Read it from the top; each part uses the one before it.

![How a summary gets its score](../../../docs/diagrams/evaluation-flow.png)

## 1. The one problem

The faculty asked: "How do you know the summary is good?" Saying "it looks fine" is not an answer. We need a number that anyone can calculate again and get the same result.

So we do what a teacher does with an answer sheet:

1. Take a page.
2. Have a **model answer** for it. This is called the **reference summary**.
3. Let the system write its own summary.
4. Compare the two and give marks.

ROUGE and BERTScore are two ways of giving those marks.

## 2. ROUGE: counting shared words

ROUGE asks: how many words of the model answer also appear in the system's summary?

Example:

- Reference: "The car is fast." (4 words)
- System: "The automobile is quick." (4 words)

Shared words: "the" and "is". So 2 of 4.

- **Precision**: of the words the system wrote, how many are right? 2 of 4 = 50.
- **Recall**: of the words in the reference, how many did the system get? 2 of 4 = 50.
- **F1**: one number that balances the two. Here it is 50.

Notice the problem. The two sentences mean the same, but only "the" and "is" matched.

Three kinds are reported:

| Name | What it counts | Simple meaning |
|---|---|---|
| ROUGE-1 | single words | are the same words there? |
| ROUGE-2 | pairs of words next to each other | is the same phrasing there? |
| ROUGE-Lsum | the longest run of words in the same order | do the sentences follow the same order? |

**Length matters.** If the reference has 50 words and the system writes 150, most of the extra words match nothing. Precision falls, so F1 falls, even when the content is correct. This is why every table also shows the number of words.

## 3. BERTScore: comparing meaning

BERT is a language model that has read a very large amount of text. For every word it gives a list of numbers that stands for the meaning of that word **in that sentence**. Words with close meanings get close numbers.

BERTScore matches each word of one summary with the closest word in the other, using those numbers. So "car" and "automobile" count as almost the same, and "fast" and "quick" too.

- The model used is `roberta-large`, an improved version of BERT.
- Raw values are crowded near the top (even unrelated text scores high), so they are **rescaled** to push unrelated text down towards 0.
- Because of the rescaling the numbers look small. A score of 26 is **not** "26 percent correct". Use it only to compare one system with another on the same pages.

Measured with the same settings, against the reference "The car is fast.":

| System sentence | BERTScore | What it shows |
|---|---|---|
| The automobile is quick. | 79.6 | same meaning, scored high (ROUGE-1 gave only 50) |
| The car is not fast. | 88.2 | **opposite** meaning, scored even higher |
| Bananas grow in warm countries. | 40.0 | unrelated; very short sentences do not fall all the way to 0 |

**What BERTScore cannot do:** it does not check whether a statement is true. The second row is the proof. Remember this example: if the panel asks about limits, say it.

## 4. The things we compare against

A score alone means nothing. Is 36 good? We only know by comparing.

| Name | What it does | Why it is there |
|---|---|---|
| Lead-3 | copies the first three sentences | the easiest possible method; we should know if we beat it |
| TextRank | picks the three most central sentences | a classic method that also only copies |

Both are **extractive**: they copy sentences. The project is **abstractive**: it writes new sentences.

## 5. The interval in brackets

"36.0 [34.0, 38.1]" means the average is 36.0, and with a different set of similar articles it would probably fall between 34.0 and 38.1.

**Rule:** if the brackets of two systems overlap, do not say one is better. Say "they are not clearly different".

## 6. The three kinds of test text

| Set | What it is | Who wrote the reference |
|---|---|---|
| CNN/DailyMail | news articles, 100 short and 20 long | the news publisher |
| XSum | BBC news, 100 articles, one-sentence reference | the dataset makers took the article's opening summary line |
| Web pages | 20 real pages: documentation, essays, fact sheets, help pages | prepared with an AI language model, before either build summarized the pages |

Be ready for this about the web pages: **no person wrote those references by hand.** Say it openly. It is a limit, because a reference written by one language model may favour summaries written in a similar style. The news sets do not have this problem, so lean on them.

## 7. Your results on real web pages

| System | ROUGE-1 | BERTScore | Coverage (1 to 5) | Faithfulness (1 to 5) |
|---|---|---|---|---|
| Lead-3 | 31.8 | 15.4 | not rated | not rated |
| Cloud build (mid-semester) | 33.5 | 20.3 | 4.5 | 4.8 |
| In-browser build (final semester) | 35.6 | 27.1 | 2.7 | 3.1 |

- **Coverage:** are the main points there? **Faithfulness:** does it say only what the page says?
- For the mid-semester, talk about the cloud build. Its ROUGE and BERTScore are a little above Lead-3, but the intervals overlap, so say "not clearly different". In the reading it was faithful.
- The last row is the lesson to remember: the highest scores, but serious errors on 7 of 20 pages. **A score is not a truth check.**

## 8. Questions to practise

**What is ROUGE?** It counts the words the summary shares with a reference summary.

**What is BERTScore?** It compares the meaning of the words, using a language model, so rewording is not punished as much.

**Why both?** ROUGE is simple and widely used but sees only exact words. BERTScore sees meaning. Neither checks facts.

**Why are your scores low?** ROUGE values on news for ready-made models are not near 100: even a correct summary uses different words. Models trained on CNN/DailyMail reach about 44 on ROUGE-1. Our models were not trained on it.

**What is a reference summary?** The model answer we compare with.

**Which is your best result?** Say the one in the report's table, and say on which set. Never say the system is "better" where the brackets overlap.

**Say it in one breath:** "We compare each summary with a reference using ROUGE for shared words and BERTScore for shared meaning, we compare against two simple copying methods, and we print the length and the interval so the numbers are read fairly."
