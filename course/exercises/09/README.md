# Measuring a prompt

## Concept

Every lesson so far gave advice. None of it proved that one prompt is better than another.

You have two prompts. You try each on one message, and the second looks better. Is it? One example cannot tell you. It may be luck, and the new prompt may have broken a message you did not try.

An **evaluation** (or **eval**) answers the question with evidence: a fixed set of messages with known answers, a score for each prompt, and a list of what each got wrong.

```text
              ┌─►  prompt A  ─►  score + mistakes ┐
same cases ───┤                                    ├─►  compare  ─►  keep, or switch
              └─►  prompt B  ─►  score + mistakes ┘
```

This lesson turns everything before it from advice into something you can check.

## Theory

**The cases.** A set of cases with trusted answers is called a **golden set**. A useful one:

- is labelled by a person who knows the rule, before looking at what the model says;
- has the same number of each label, or the average hides the rare ones;
- includes hard cases, such as "Do the balcony doors usually refuse to lock?", which is a question in form and a repair in fact;
- shares nothing with the examples in the prompt. A shared case is **leakage**, and the function `leaked` looks for it.

**The score.** **Accuracy** is right answers divided by all answers. An unclear reply (`None`) counts as wrong, because your program could not use it.

**A baseline.** A score needs something to compare it with. Always saying `answer` scores 33% here without reading a word. A prompt that scores 40% is hardly better than that.

**Look past the average.** "75%" can mean that every label does fairly well, or that two are perfect and one is hopeless. The score for each label shows which. Then **read the mistakes**. They tell you what to change: a missing rule, a poor example, or a case that people would argue about too.

**Small sets are noisy.** With 12 cases, one case is worth 8 percentage points. A one-case gap can easily be chance. So `worth_switching` asks for a lead of at least two. That is a simple rule for a small set, not a statistical test. For decisions that matter, collect more cases: a hundred is far better than twelve.

**Do not tune to the test.** If you keep changing the prompt until it passes these 12 cases, you have written a prompt for 12 messages. Keep a second set that you look at only at the end.

**Change one thing at a time.** If you change the examples, the wording and the model together, you cannot tell which one helped.

**Use the simplest prompt that passes.** Longer prompts cost time on every call. If zero-shot scores the same as few-shot, keep zero-shot.

| Try, in this order | When |
|---|---|
| Zero-shot (lesson 2) | Always first |
| Few-shot (lesson 3) | The rule is private or the format is unusual |
| Chain-of-thought (lesson 4) | The task has several steps |
| Self-consistency (lesson 5) | A mistake costs more than the wait |
| A larger model | The simpler steps have stopped helping |

**When there is no single right answer.** A summary has many good versions. Check what code can check (length, invented numbers), then have people score a sample. Some teams ask a second model to score, which needs its own testing against people.

## Check questions

```question
id: need-a-baseline
prompt: A prompt scores 40% on three equally common labels. Is that good?
options:
  - Yes, it is nearly half
  - Not really, because always giving the same label scores 33%
  - It cannot be judged
answer: Not really, because always giving the same label scores 33%
explanation: >-
  The baseline is what you get with no skill at all. Judge a score by how far it is above that, not above zero.
```

```question
id: one-case-better
prompt: On 12 cases, the new prompt gets one more right. What should you do?
options:
  - Switch at once
  - Treat it as no clear difference, and collect more cases
  - Delete the case the old prompt got wrong
answer: Treat it as no clear difference, and collect more cases
explanation: >-
  One case is 8 percentage points here, which sounds like a lot and can easily be chance. More cases make a real
  difference visible.
```

```question
id: average-hides
prompt: A strategy scores 67% overall. The scores by label are fix 100%, bring 100%, answer 0%. What do you know now?
options:
  - It is good enough for every message
  - It never handles answer messages correctly, which the average hid
  - The cases are wrong
answer: It never handles answer messages correctly, which the average hid
explanation: >-
  Guests with questions would always reach the wrong queue. Look at the labels one by one, then read the mistakes.
```

```question
id: tuning-to-the-test
prompt: You change the prompt twenty times until it passes all 12 cases. Why is the score no longer trustworthy?
answer: The prompt has been fitted to those 12 messages, so the score does not show how it does on new ones. Check it on a second set that you have not used.
explanation: >-
  Each change was chosen because it helped on these cases. A set you have never tuned on gives an honest score.
```

## Hands-on

`prompt_strategy` and the 12 cases in `cases.json` are written for you. Write four functions:

- `leaked(cases, examples)` finds test cases that are also examples.
- `evaluate(name, strategy, cases)` returns a `Report` with every mistake.
- `score_by_label(report, cases)` gives the score for each label.
- `worth_switching(current, candidate, min_extra_right)` decides whether the lead is big enough.

Then run `python main.py`. It compares zero-shot and few-shot on your own computer. Write down which wins **before** you run it. **Experiment:** add four cases of your own, or try another model that you have pulled: `COURSE_CHAT_MODEL=llama3.1:8b python main.py` (on Windows PowerShell, set `$env:COURSE_CHAT_MODEL` first).

## Recap and next

You can now show that a prompt is better, or find out that it is not. **Next:** the recap brings the nine lessons together.
