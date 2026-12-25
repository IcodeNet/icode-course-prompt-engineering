# Zero-shot prompts

## Concept

Lesson 1 showed that the prompt decides which words are likely. It did not say what to write. Start with the simplest prompt: a clear instruction.

A **zero-shot prompt** gives an instruction and no examples. "Shot" is the research word for an example, so zero-shot means zero examples. The model relies on what it learned in training to understand the task.

It is where every prompt starts: it is short, it is fast, and it tells you how much the model can already do. You add more only when it is not enough.

```text
task  +  allowed answers  +  output format  +  the input   ──►  model  ──►  text  ──►  your parser  ──►  a label
```

## Theory

**Why it works.** Training data is full of tasks described in words: exam questions, forms, instructions. Further training on instructions and good responses teaches the model that a request is followed by an answer. Your instruction makes the matching kind of continuation likely.

**Four parts of a clear instruction.**

| Part | Question it answers | Weak | Stronger |
|---|---|---|---|
| Task | What should be done? | "Look at this review" | "Classify the hotel review" |
| Options | Which answers are allowed? | "Say how the guest felt" | "Choose exactly one label: positive, negative, mixed" |
| Format | What should the reply look like? | (nothing) | "Reply with the label only" |
| Input | What is it about? | Text mixed into the instruction | "Review: ..." on its own line |

Anything you leave out, the model decides for you. If you do not name the labels, one reply says "good", another "The guest was happy!", and your program cannot compare them.

**Say what to do, not only what to avoid.** "Reply with the label only" describes the answer you want. "Do not explain" leaves the rest open, and puts the idea of explaining into the text.

**The reply is still only text.** A prompt makes a format likely. It does not guarantee it. You asked for one word and may get `Negative.`, `**Negative**` or a friendly paragraph. So a prompt that feeds a program always has a **parser** beside it: code that reads the reply, accepts harmless differences and refuses the rest.

What the parser does when it is unsure matters most. "It is positive, not negative" names two labels, so guessing is wrong. Returning `None` lets your program try again or ask a person. A wrong label that looks right is worse than no label.

This parser has a limit. It looks for label words and does not understand "not", so "It is not positive" still gives `positive`. Asking for the label only makes such replies rare, and lesson 9 shows how to find out how rare.

**When zero-shot is not enough.** Expect trouble when your labels have a private meaning ("priority 2"), when the format is unusual, or when the task takes several steps. Lesson 3 adds examples for the first two. Lesson 4 adds reasoning for the third.

## Check questions

```question
id: meaning-of-zero-shot
prompt: What does "zero-shot" mean?
options:
  - The model has had no training
  - The prompt contains no examples of the task
  - The model gets only one attempt
answer: The prompt contains no examples of the task
explanation: >-
  A shot is an example. The model is trained on a huge amount of text, but this prompt shows it no worked example.
```

```question
id: name-the-options
prompt: Why list the allowed labels in the prompt?
options:
  - It makes the model run faster
  - Without them the model chooses its own wording, which a program cannot compare
  - Ollama requires a list
answer: Without them the model chooses its own wording, which a program cannot compare
explanation: >-
  "good", "happy" and "positive" mean the same to a person and are three different strings to a program.
```

```question
id: two-labels-in-a-reply
prompt: The reply is "It is positive, not negative." What should the parser return, and why?
options:
  - positive, because it comes first
  - negative, because it comes last
  - None, because two labels are named and guessing could be wrong
answer: None, because two labels are named and guessing could be wrong
explanation: >-
  A rule such as "take the first" fails on "Not positive, negative". When the reply is unclear, say so, and let the
  program decide what to do next.
```

```question
id: why-a-parser
prompt: The prompt says "Reply with the label only". Why is a parser still needed?
answer: The instruction makes that format likely but cannot guarantee it, so code has to check the reply before the program uses it.
explanation: >-
  A model produces likely text, not checked data. Full stops, capital letters and extra sentences are all common.
```

## Hands-on

Write three functions in `main.py`:

- `build_prompt(review, labels)` returns the four parts, separated by blank lines. The docstring gives the exact wording.
- `parse_label(reply, labels)` returns the one label that the reply names, or `None`. For whole words, a regular expression with `\b` (a word boundary) helps.
- `classify(model, review, labels)` joins the two.

Run the tests, then try `python main.py` with Ollama running, as in lesson 1. **Experiment:** remove "Reply with the label only." from your prompt and run it again. How do the replies change, and does your parser still cope?

## Recap and next

You wrote an instruction with a task, options, format and input, and a parser that refuses to guess. **Next:** lesson 3 covers one-shot and few-shot prompts, where examples show what words cannot.
