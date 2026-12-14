<p align="center">
  <img src="assets/cover-en.jpg" alt="The Data Detective" width="340">
</p>

# The Data Detective

*Uncovering the Truth Behind the Numbers*

**Mehmet Duran Kaya**

[English](README.en.md) · [Türkçe](README.md)

## About the book

Every day data hands you a claim: "the average salary", "the best-selling product", "30% more effective". This book teaches you to look behind those claims. It starts with a detective's five questions, then shows when an average lies, why the shape of a distribution says more than its mean, how well a sample represents a population, why correlation is not causation, and which tricks make charts mislead. Every chapter ends with a working Python laboratory: with pandas, numpy, matplotlib, scipy and statsmodels you take the same steps yourself. What stays with you is not a formula but a habit: ask the question before you look at the number.

### Who it is for

- Adults learning data literacy from scratch
- Students and teachers: a bridge between the classroom and real life
- Developers who want to put statistics to work with pandas and scipy
- Decision makers who need to know whether a report can be trusted

## Colophon

| | |
|---|---|
| Publisher | MDKLogic |
| Chapters | 15 |
| Pages | 214 |
| Language | English |
| Formats | EPUB, MOBI, AZW3, TXT, PDF, DOCX |
| Year | 2026 |
| Web | [mdklogic.com](https://mdklogic.com) |

## Contents

1. Who Is a Data Detective?
2. Getting to Know Data
3. The Average Lie
4. Distributions: The Shape of Data
5. Probability: The Language of Uncertainty
6. From Sample to Population
7. Hypothesis Testing: Chance or Real?
8. Correlation: Those Who Walk Together
9. Regression: The Claim of Explanation
10. The Illusion of Causation
11. How Do Charts Lie?
12. Dirty Data, Missing Evidence
13. A/B Testing and Experimental Design
14. Writing the Report and Reproducibility
15. Data Ethics and the Detective's Responsibility

**Back matter:** Afterword: Staying a Detective · Bibliography and Further Reading · Lab Index

## Exercises

*Every practice exercise in the book, in chapter order.*

### 1. Who Is a Data Detective?

1. Write down three numerical claims you saw in the past week (an ad, a news story, social
   media). Answer at least two of the five questions for each.
2. You see a "best seller" label on a supermarket shelf. Guess which measurement the label
   uses. What would you look at to confirm your guess?
3. Look at the step counter on your phone. How well does that number represent your "daily
   movement"? Which movements are not counted?

**Thinking task.** Defend the sentence "data doesn't lie" to a friend. Then refute the same
sentence. Write both sides. Which side was harder to write? Throughout this book we will look
for that harder side.

### 2. Getting to Know Data

1. Pick three numbers an app on your phone shows you. For each, what is "its column's" type,
   unit, and scope? Write them down.
2. Turn a grocery receipt into a table: columns `item`, `quantity`, `unit_price`, `total`. Then
   run the check `total = quantity × unit_price`. Is there a row that fails?
3. Take the sentence "The average internet speed in our country is 40 Mbps." What type of data
   does that number come from, what is its unit, what is its scope? Which of the five questions
   can be answered?

**Thinking task.** A friend tells you "we ran a survey of 5,000 people." When you ask "how many
questions did we ask?" the answer is "20." In that dataset, are there 5,000 observations or 20
variables? Write both and explain in one sentence what each one means.

### 3. The Average Lie

1. Note the rents on five apartment listings in your neighborhood. Compute the mean and the
   median. Is there a gap? If so, why?
2. Total the prices of 10 products in a grocery store. Is your basket total the same as the
   "average price" of those same products? Why not?
3. Critique the sentence "our users spend an average of 42 minutes a day in the app." Which
   three pieces of extra information would you want?

**Thinking task.** A friend says "I exercised an average of 3 hours this month." Does that
number tell you how regularly they exercised? If not, which two numbers would you want instead?
Write your answer in one sentence.

### 4. Distributions: The Shape of Data

1. Write down your daily step counts for the past week. Compute the mean, median, and IQR. Do
   weekends differ from weekdays? Does the histogram come out bimodal?
2. Note the prices of 20 products on a grocery shelf. How much does the mean change when you
   remove the most and least expensive items? Which measure is more robust?
3. How would you explain "p99 latency is 200 ms" to a friend who knows no statistics? Write it
   in two sentences.

**Thinking task.** On an exam the class mean is 70, the median is 70, but the distribution comes
out bimodal: one group around 45, another around 90. If the teacher writes only "average 70" on
this class, what have they hidden? How could they use that information?

### 5. Probability: The Language of Uncertainty

1. Roll a die 20 times. Write down the share of 6s. How far is it from the expected value? Then
   roll 200 times. Did the gap shrink?
2. At a family clinic a flu test is 80 percent sensitive. During flu season 20 percent of the
   population has flu. If the test is positive, what is the chance the person actually has flu?
   Repeat the calculation outside flu season, when only 1 percent have it.
3. Compute the expected value of a lottery ticket. Interpret the result in one sentence: is this an
   investment or an entertainment expense?

**Thinking task.** You saw a newspaper headline: "This food raises cancer risk by 18 percent."
Which three numbers would you want in order to read that sentence correctly? Write them down and,
for each, answer "why that number" in one sentence.

### 6. From Sample to Population

1. How would you build a sample to ask a friend "how do people in this city like their coffee"?
   Write it in three steps.
2. Find the result of a "reader poll" on a news site. How many people took part? What was the
   sampling method? Which population can you generalize the result to?
3. In a sample of 400, the margin of error for a proportion near 50 percent is about ±5 percent.
   What is it for a sample of 1,600? (Hint: square root.)

**Thinking task.** A university says "90 percent of our students are satisfied." The survey was run
at the graduation ceremony. In what sentence would you report this result? What can you say about
students who didn't graduate?

### 7. Hypothesis Testing: Chance or Real?

1. A friend says "the new coffee machine is better, we asked 12 people and 9 liked it." Is that a
   hypothesis test? What's missing?
2. In an employee survey two departments came out at 3.8 and 4.0 (out of 5), p = 0.04. Would you
   decide? What extra information would you want?
3. In the sentence "this drug reduces hair loss by 20 percent, p < 0.001," which number is missing?
   Why does it matter?

**Thinking task.** A newspaper says "people who drink two coffees a day live longer, p = 0.01."
Even if that result is correct, which three alternative explanations remain possible? Write them
down. (In Chapter 10 you'll see the full list.)

### 8. Correlation: Those Who Walk Together

1. Note your sleep duration over the last 10 days and your energy level the next day (1-10). What
   correlation comes out? Can you trust that number with 10 observations?
2. If you see two curves moving together in a newspaper chart, which three explanations would you
   consider, in order?
3. Explain the sentence "zero correlation does not mean independence" with an example. Your example
   should involve a non-linear relationship.

**Thinking task.** A friend says "children who read books are more successful, so I should make my
child read." At which point is this inference sound, and at which point does it break? Write it in
two sentences.

### 9. Regression: The Claim of Explanation

1. Think about your own spending. If you tried to explain your monthly spending with one variable,
   which would it be? What would the second variable be?
2. Someone says "R² = 0.95, so the model is perfect." Ask them three questions.
3. Why is a model that predicts the price of a 100-square-meter house unreliable for a
   400-square-meter villa? Explain in one sentence.

**Thinking task.** A model says "as the number of employees rises, company profit rises" (positive
coefficient, R² = 0.7). Can this be used as management advice? Which two alternative explanations
are possible?

### 10. The Illusion of Causation

1. Take these three sentences and write three alternative explanations for each: "people who
   exercise are happier," "people who attend expensive schools earn more," "early risers are more
   productive."
2. Find an example of survivorship bias (from your own life or from the news). Who is the invisible
   group?
3. Look for Simpson's paradox in a newspaper story. If you can't find one, construct an example.

**Thinking task.** A friend says "I take a cold shower every morning and I never get sick, so it
works." Is that proof? Which comparison group is missing? How would you ask that question without
hurting their feelings?

### 11. How Do Charts Lie?

1. Pick a news chart you saw in the last week. Write down its axis start, unit, and source. If any of
   the three is missing, redraw the chart.
2. Produce two different charts from the same data: one that says "there's a crisis," another that
   says "everything's fine." Let both be honest. How did you do it?
3. Find a pie chart. How many slices does it have? What would be gained by turning it into a bar
   chart?

**Thinking task.** A presentation has a chart showing "user satisfaction rose from 82 percent to 84
percent." The chart makes the 2-point difference look like a giant leap. Would you point this out to
the presenter? With what sentence — both accurate and kind?

### 12. Dirty Data, Missing Evidence

1. In the contact list on your own phone, how many people have no surname, and how many have numbers
   written with a country code? Is there an inconsistency?
2. In a survey file, write two advantages and one disadvantage of coding missing values as "unknown"
   instead of deleting those rows.
3. There are 5 rows in the age column with 0 instead of 999. What might that mean? Which two checks
   would you use to decide?

**Thinking task.** A friend says "I filled the missing data with the mean, so there's no missing data
now." Ask them this: *can you tell the filled values apart from the real ones?* If they can't, which
analysis comes out wrong?

### 13. A/B Testing and Experimental Design

1. A friend changes the font on their website and says "conversion rose 8 percent." Which four
   questions would you ask, in order?
2. Design an A/B test in your own life: are you more productive in the morning or the evening? How
   would you randomize? How many days are enough?
3. Write down the three problems in the sentence "the test ran for two days and came out significant."

**Thinking task.** A team says "we ran the test, it wasn't significant, so we didn't ship the change."
Do you think that decision is right? Which two extra pieces of information would change your mind?

### 14. Writing the Report and Reproducibility

1. Write the "limitations" section for a news story you read in the last month. Add three limitations
   the story didn't have.
2. Explain to a friend in two sentences what a "data hash" is.
3. Rewrite "sales rose 12 percent" so that it includes uncertainty. Invent the interval but justify its
   width.

**Thinking task.** A manager tells you "shorten the report, cut the limitations section, it's
confusing." What do you do? How would you explain the business value of keeping the limitations?

### 15. Data Ethics and the Detective's Responsibility

1. Think about the public information on your own social media account. Could someone who doesn't know
   you identify you from it? Which three pieces of information would be enough?
2. If a municipality's open data portal has "neighborhood + date + consumption," which additional
   variable would raise the risk?
3. Do you agree with the sentence "the model isn't discriminatory, the data is"? Defend or refute it in
   two sentences.

**Closing task.** Pick the single reflex from this book that stayed with you. Squeeze it into one
sentence and write it in your phone's notes. Then use that reflex on the next news story you see. The
book ends there — the detective work begins there.

<sub>15 exercises</sub>

## Code

All the code: [`code/`](code/README.md) — **96 Python files**, 15 chapters, in two languages.

| Chapter | Python | Folder |
|---|---|---|
| The Detective's Kit: Installing Python | 2 | [`code/chapter-00/`](code/chapter-00/) |
| 1. Who Is a Data Detective? | 2 | [`code/chapter-01/`](code/chapter-01/) |
| 2. Getting to Know Data | 4 | [`code/chapter-02/`](code/chapter-02/) |
| 3. The Average Lie | 3 | [`code/chapter-03/`](code/chapter-03/) |
| 4. Distributions: The Shape of Data | 4 | [`code/chapter-04/`](code/chapter-04/) |
| 5. Probability: The Language of Uncertainty | 2 | [`code/chapter-05/`](code/chapter-05/) |
| 6. From Sample to Population | 2 | [`code/chapter-06/`](code/chapter-06/) |
| 7. Hypothesis Testing: Chance or Real? | 3 | [`code/chapter-07/`](code/chapter-07/) |
| 8. Correlation: Those Who Walk Together | 4 | [`code/chapter-08/`](code/chapter-08/) |
| 9. Regression: The Claim of Explanation | 4 | [`code/chapter-09/`](code/chapter-09/) |
| 10. The Illusion of Causation | 2 | [`code/chapter-10/`](code/chapter-10/) |
| 11. How Do Charts Lie? | 2 | [`code/chapter-11/`](code/chapter-11/) |
| 12. Dirty Data, Missing Evidence | 6 | [`code/chapter-12/`](code/chapter-12/) |
| 13. A/B Testing and Experimental Design | 4 | [`code/chapter-13/`](code/chapter-13/) |
| 14. Writing the Report and Reproducibility | 2 | [`code/chapter-14/`](code/chapter-14/) |
| 15. Data Ethics and the Detective's Responsibility | 2 | [`code/chapter-15/`](code/chapter-15/) |

## Copyright and licence

© 2026 Mehmet Duran Kaya. All rights reserved.

The exercises, code and text are shared so that readers of the book can use them in their own projects; they may not be copied and sold.

<p align="center">
  <img src="assets/logo.svg" alt="MDKLogic" width="88">
</p>
<p align="center"><sub>MDKLogic · <a href="https://mdklogic.com">mdklogic.com</a></sub></p>
