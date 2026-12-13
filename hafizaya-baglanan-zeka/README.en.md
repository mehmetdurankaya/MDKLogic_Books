<p align="center">
  <img src="assets/cover.jpg" alt="Intelligence That Remembers" width="340">
</p>

# Intelligence That Remembers

*A practical and scientific guide to giving AI memory with RAG*

**Mehmet Duran Kaya**

[Türkçe](README.md) · [English](README.en.md)

## About the book

AI knows everything but remembers nothing once the conversation ends. This book is a hands-on guide to closing that gap yourself: why a model forgets, how text is split and turned into meaning vectors, and how a thirty-line retrieval pipeline gives it memory from the outside. By the end you know how to measure it, cut its cost, make it safe, and ship it with a thirty-day plan. It starts from working code, not from theory.

### Who it is for

- AI enthusiasts who want intuition, not jargon
- Software developers building their own retrieval pipeline
- Computer engineering students bridging coursework and production
- Professionals adding a memory-backed assistant to their workflow

## Details

| | |
|---|---|
| Publisher | MDKLogic |
| Chapters | 18 |
| Sayfa / Pages | 523 |
| Dil / Language | English |
| Format | EPUB, MOBI, AZW3, TXT, PDF, DOCX |
| Yıl / Year | 2026 |
| Web | [mdklogic.com](https://mdklogic.com) |

## Contents

1. Hello, I'm a Language Model — But I Don't Remember You
2. How Humans Remember, Why Machines Don't
3. The Context Window: How Big Is Intelligence's Desk?
4. When Words Become Numbers: Embedding Vectors
5. What Does "Close" Mean? The Measure of Similarity
6. How to Split a Book: The Art of Chunking
7. The Memory's Cupboard: Vector Databases
8. The First Working System: Memory in Thirty Lines
9. Finding the Right Chunk: Retrieval Quality
10. What We Hand the Model: Prompt and Grounding
11. Two Searches at Once: Hybrid Retrieval and Re-ranking
12. "It Works Fine" Is Not Enough: Evaluation
13. Money, Seconds and Scale
14. Privacy, Security and Copyright
15. The Map of Relations: Graph RAG
16. The Remembering Agent: Short and Long-Term Memory
17. Not Only Text: Images, Audio, Tables
18. Building Your Own Memory: A Thirty-Day Roadmap

## Exercises

*Every hands-on exercise in the book, in chapter order.*

### 1. Hello, I'm a Language Model — But I Don't Remember You

Ask any language model you use:

1. "My name is X, what is the weather in Izmir today?" Then, in the same chat, add: "Do you
   remember my name?"
2. Close the chat and open a new one. Ask: "Do you remember my name?"
3. In the second attempt, upload a company process document and ask about an item explicitly
   written in it. Then remove that document and ask the same question again.

What you will see: information is held within one conversation, and lost when it ends. With
the document loaded the answer is accurate; without it, the answer turns into a general
guess.

### 2. How Humans Remember, Why Machines Don't

Experiment 1 — Rewriting. Remember a day fifteen years ago. Write the details: where, with
whom, what you wore, what you talked about. A week later, write the same day again. Compare
the two texts. The differences are proof that your memory is not a "record" but a
"reconstruction."

Experiment 2 — Cue. Bring a word to mind (for example "sea"). For thirty seconds note
whatever comes up around it. Then start with "salt" instead of "sea." You will see that you
entered different branches of the same network. The starting point determines where you go.

Experiment 3 — Context. Ask a friend about their childhood city. Then give them a street
name in that city. In the second case they will tell far more detail. Context opens the
search.

### 3. The Context Window: How Big Is Intelligence's Desk?

Experiment 1 — Count tokens. Count a passage with the model's tokenizer. See the gap
between word count and token count. In Turkish the gap will be larger than in English.

Experiment 2 — Silent cut. Give the model a long document and ask about a detail in the
middle. Then move the same detail to the top and ask again. Compare the two answers. The
difference comes from arrangement, not the window.

Experiment 3 — Noise. Ask the same question with 3 chunks, then with 20. You will see that
20 chunks do not give a better answer, and sometimes spoil it. More context is not better
context.

### 4. When Words Become Numbers: Embedding Vectors

Decision table. Fill four rows for your own project: language, text length, place of running,
cross-lingual need. Then test three candidate models with the same 20 questions. Count which
one puts the right chunk in the top 3. Let measurement make the choice, not popularity.

### 6. How to Split a Book: The Art of Chunking

Order: if your document has headings or clauses, choose structure-based. If not,
sentence-based. Use fixed size only for the first attempt. Try semantic chunking after the
other three have been measured and found insufficient.

### 7. The Memory's Cupboard: Vector Databases

Plan: keep the index in two copies: live and shadow. Build the new copy in the background and
switch over in a single step when it is ready. That way there is no downtime and the door back
stays open.

### 8. The First Working System: Memory in Thirty Lines

The only way to separate RAG errors is to **see the intermediate step**. Looking at the answer
and saying "bad" gets you nowhere. You must look at the retrieved chunks. If the chunk is right
the problem is in generation; if the chunk is wrong the problem is in retrieval.

### 9. Finding the Right Chunk: Retrieval Quality

The order is always the same: first determine which lane it is, then apply that lane's solution.
Applying a solution without determining the lane is like mixing medicines.

### 10. What We Hand the Model: Prompt and Grounding

Accuracy can be high while faithfulness is low. That is, the answer is correct but the source
does not support it. This is the most insidious situation: the system gives the right answer for
the wrong reason. And when the source changes, the answer breaks too.

<sub>9 exercises</sub>

## Get the book

- Print and ebook: coming soon.

- [mdklogic.com](https://mdklogic.com)

## Code

All code in one folder: [`code/`](code/README.md) — **54 Python files**, 9 chapters.

| Chapter | Python | Folder |
|---|---|---|
| 3. The Context Window: How Big Is Intelligence's Desk? | 1 | [`code/en/chapter-03/`](code/en/chapter-03/) |
| 7. The Memory's Cupboard: Vector Databases | 1 | [`code/en/chapter-07/`](code/en/chapter-07/) |
| 8. The First Working System: Memory in Thirty Lines | 8 | [`code/en/chapter-08/`](code/en/chapter-08/) |
| 9. Finding the Right Chunk: Retrieval Quality | 4 | [`code/en/chapter-09/`](code/en/chapter-09/) |
| 10. What We Hand the Model: Prompt and Grounding | 1 | [`code/en/chapter-10/`](code/en/chapter-10/) |
| 11. Two Searches at Once: Hybrid Retrieval and Re-ranking | 6 | [`code/en/chapter-11/`](code/en/chapter-11/) |
| 12. "It Works Fine" Is Not Enough: Evaluation | 2 | [`code/en/chapter-12/`](code/en/chapter-12/) |
| 14. Privacy, Security and Copyright | 3 | [`code/en/chapter-14/`](code/en/chapter-14/) |
| 15. The Map of Relations: Graph RAG | 1 | [`code/en/chapter-15/`](code/en/chapter-15/) |

## Copyright and license

© 2026 Mehmet Duran Kaya. Tüm hakları saklıdır.

Exercises and text are shared so that readers can use them in their own projects; they may not be reproduced for sale.

<p align="center">
  <img src="assets/logo.svg" alt="MDKLogic" width="88">
</p>
<p align="center"><sub>MDKLogic · <a href="https://mdklogic.com">mdklogic.com</a></sub></p>
