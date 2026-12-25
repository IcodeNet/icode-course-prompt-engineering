# One-shot and few-shot prompts

## Concept

A clear instruction cannot carry every rule. Some things are easier to show than to describe. A **one-shot prompt** includes one worked example before the real question. A **few-shot prompt** includes several, usually between two and eight.

Picture a hotel that sorts messages into three queues: `fix`, `bring` and `answer`. "Is the air conditioning meant to make that noise?" looks like a question for `answer`. This hotel sends it to `fix`, because something is broken. One example makes that rule clear.

```text
instruction
example 1:  message ──► queue
example 2:  message ──► queue
new message ──► ?      the model continues the pattern
```

## Theory

**In-context learning.** This is the effect from the introduction, now in use: the model picks up the pattern from the prompt alone. It is called **in-context learning**, and was made famous by the GPT-3 paper, [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165). Nothing in the model changes: its **weights** (the numbers it learned in training) stay the same, and the next request starts from zero. That is why the examples travel with every request, and why each one costs reading time and space.

This is different from **fine-tuning**, which trains the model further and does change its weights.

**What examples teach.** They show at least three things: which labels exist, what typical inputs look like, and the exact format of a reply. In [Rethinking the Role of Demonstrations](https://arxiv.org/abs/2202.12837), researchers replaced the labels in the examples with random ones, and results on many classification tasks barely fell. For those models and tasks, the labels, inputs and format mattered more than each correct pairing. Do not take that as permission to be careless: when your rule is private, as in this hotel, the pairing is the only place it is written.

**Examples can mislead.** [Calibrate Before Use](https://arxiv.org/abs/2102.09690) found that models lean towards answers that appear near the end of the prompt, among other biases. A good set is therefore:

- **Balanced:** the same number for each label. Five `fix` and one `bring` suggests that `fix` is usually right.
- **Mixed in order:** `fix, bring, answer, fix, bring, answer`, not all of one label at the end.
- **Close to the border:** pick cases that people get wrong. Easy examples teach little.
- **Consistent:** if one label ends with a full stop, the replies will vary too.

**Examples as a conversation.** For a chat model, write each example as a human message followed by an AI message. The model sees a conversation in which it has already answered correctly several times, and carries on.

**How many?** Start with none, then one for each label, then two. Stop when the results stop improving. Lesson 9 shows how to measure that.

**Keep test cases out.** Never put a message in the examples and then test on it. The model can copy the answer, and the score means nothing.

## Check questions

```question
id: weights-unchanged
prompt: What happens to the model's weights when you send a few-shot prompt?
options:
  - They are updated by the examples
  - Nothing, because the pattern exists only in that prompt
  - They are updated until Ollama restarts
answer: Nothing, because the pattern exists only in that prompt
explanation: >-
  In-context learning happens while the model reads. The next request knows nothing about it, so the examples are sent
  every time. Changing the weights is fine-tuning.
```

```question
id: unbalanced-examples
prompt: Your prompt has five fix examples, then one bring example. What is the risk?
options:
  - None, more examples are always better
  - The model may favour some labels because of how often, or how late, they appear
  - The model refuses to answer
answer: The model may favour some labels because of how often, or how late, they appear
explanation: >-
  The mix and the order are part of the pattern. The same number for each label, in turn, removes both signals.
```

```question
id: best-extra-example
prompt: You have room for one more example. Which helps most?
options:
  - A message like one you already have
  - A message that people often put in the wrong queue
  - The longest message you can find
answer: A message that people often put in the wrong queue
explanation: >-
  Cases near the border show where the rule lies. A repeat of an easy case adds reading time and no information.
```

```question
id: test-case-in-examples
prompt: Why must a test case never also be an example in the prompt?
answer: The model can copy the answer it has just read, so passing the test says nothing about new messages.
explanation: >-
  This is called leakage. It makes a prompt look better than it is, and you find out only with real messages.
```

## Hands-on

`EXAMPLES`, `labels_of` and the parser from lesson 2 are written for you. Write three functions:

- `balanced(examples, per_label)` picks the same number for each label, taking the labels in turn. With `0` it returns an empty list, which gives you a zero-shot prompt.
- `build_messages(text, examples, labels)` builds the conversation: system message, examples as human and AI pairs, then the new text.
- `classify(model, text, examples, labels)` sends it and parses the reply.

Then run `python main.py` with Ollama. It prints a zero-shot and a few-shot label for each message. **Experiment:** put all the `answer` examples last, or change one label to a wrong one. Does the result move?

## Recap and next

You turned examples into a conversation, balanced them, and saw why order and choice matter. **Next:** lesson 4 covers chain-of-thought, for problems that need steps.
