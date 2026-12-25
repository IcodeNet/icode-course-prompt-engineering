# Chain-of-thought prompts

## Concept

Examples teach a pattern. A pattern is not enough when the answer takes several steps.

Ask someone for 17 × 24 "right now" and they guess. Give them paper and they get it. **Chain-of-thought** (CoT) prompting gives a model the paper: you ask for the steps first and the answer last.

```text
direct:         question  ──►  answer
step by step:   question  ──►  step  ──►  step  ──►  step  ──►  answer
```

It helps with problems that have several steps, such as arithmetic, planning, and rules that depend on each other. It adds little to simple look-ups or labels.

## Theory

**Why it works.** A model does a fixed amount of work for each token it writes. A direct answer must come out of very few tokens. When the model writes "36 rooms are booked", that text joins its input, and the next step can use it. The working is not decoration: it is the model's scratch paper. This is a useful way to think about the effect, not a proven full account of it.

**The order matters.** If the answer comes first, the steps after it cannot change it. The model then writes a justification for what it has already said. So the prompt asks for the working, **then** the answer.

**Two versions.**

- **Few-shot CoT** shows examples with their working written out. It comes from [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903).
- **Zero-shot CoT** adds only an instruction such as "Let's think step by step". In [Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916), that phrase raised one model's score on a set of arithmetic problems from 17.7% to 78.7%.

This lesson uses the second. Those results come from particular models and tests, so measure on your own task before you rely on them.

**Size matters.** The first paper describes this kind of reasoning as something that appears in sufficiently large models. `llama3.2` is small. It often sets out sensible steps and then makes a slip in one of them, and every later step builds on the slip.

**The working is not proof.** The steps can look right while the answer is wrong. They may also leave out what really decided the answer. In [Language Models Don't Always Say What They Think](https://arxiv.org/abs/2305.04388), researchers planted a hint in the prompt that pushed models towards an answer, and the explanations did not mention it. Read the working to find mistakes. Do not treat it as a record of how the model decided.

**A reasoning model does this by itself.** Some models are trained to write their working before answering, so asking for steps may add nothing. `llama3.2` is not one of them.

**Reading the answer.** A long reply is full of numbers, and only one is the answer. A fixed last line, `Answer: <number>`, gives your code one place to look. If the line is missing, the result is `None`. Taking the last number in the text would sometimes be right and sometimes quietly wrong.

**The price.** More tokens mean a slower answer. Leave room, too: if `num_predict` is low, the reply stops before the answer line.

## Check questions

```question
id: working-before-answer
prompt: Why ask for the steps before the answer, not after it?
options:
  - It looks tidier
  - Each step becomes part of the text that the answer is predicted from
  - Ollama reads replies from the bottom
answer: Each step becomes part of the text that the answer is predicted from
explanation: >-
  A model writes in order. Steps written after the answer cannot change it, so they only justify it.
```

```question
id: when-cot-helps
prompt: Which task gains most from chain-of-thought?
options:
  - Naming the capital of Greece
  - Working out a refund from three rules and two dates
  - Turning text into capital letters
answer: Working out a refund from three rules and two dates
explanation: >-
  It has several steps that depend on each other. The other two need one step, so the extra tokens only add time.
```

```question
id: convincing-working
prompt: The steps look convincing. Does that prove the answer is right?
options:
  - Yes, if every step is written out
  - No, because a step can be wrong and the text may not show what really led to the answer
  - Yes, at temperature 0
answer: No, because a step can be wrong and the text may not show what really led to the answer
explanation: >-
  Check the answer itself, with code or a known result. For arithmetic, it is safer still to let ordinary code do the
  sum.
```

```question
id: missing-answer-line
prompt: A reply has good working but no "Answer:" line. Why return None instead of the last number?
answer: The last number may be a step, not the answer. A missing result can be retried, while a wrong one passes unnoticed.
explanation: >-
  A cut-off reply is a common cause: the last number is then whatever step the model had reached.
```

## Hands-on

`direct_prompt` is written for you. Write three functions:

- `step_by_step_prompt(question)` asks for the working, then the answer line. The docstring gives the wording.
- `extract_answer(reply)` reads the number from the last `Answer:` line, or returns `None`. The tests list the forms to accept.
- `solve(model, prompt)` returns a `Solution` with the full text and the number.

Then run `python main.py`. It asks the same question both ways. The right answer is **15**: work it out yourself first. **Experiment:** change the numbers, or put the answer line before the working. A small model may get either version wrong, and that is worth seeing.

## Recap and next

You gave the model room to work, and read one number from a long reply without guessing. **Next:** lesson 5 covers self-consistency, which asks several times and takes a vote.
