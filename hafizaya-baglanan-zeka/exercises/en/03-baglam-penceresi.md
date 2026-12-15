[← Back to the book](../../README.md) · [All exercises](README.md)

# Chapter 3 — The Context Window: How Big Is Intelligence's Desk?

**Exercises** · 1 tasks

---

Experiment 1 — Count tokens. Count a passage with the model's tokenizer. See the gap
between word count and token count. In Turkish the gap will be larger than in English.

Experiment 2 — Silent cut. Give the model a long document and ask about a detail in the
middle. Then move the same detail to the top and ask again. Compare the two answers. The
difference comes from arrangement, not the window.

Experiment 3 — Noise. Ask the same question with 3 chunks, then with 20. You will see that
20 chunks do not give a better answer, and sometimes spoil it. More context is not better
context.

---

[← 2. How Humans Remember, Why Machines Don't](02-insan-hafizasi.md) · [4. When Words Become Numbers: Embedding Vectors →](04-gomme-vektoru.md) · [Back to index](README.md)
