# How a model picks its next word

## Concept

The introduction showed that a model answers from what it is given. This lesson looks at how it turns that text into an answer. You will use this picture in every lesson that follows.

A **large language model** (LLM) does one thing: given some text, it predicts what comes next. It adds one small piece, reads the whole text again, and adds the next. A chat, a summary and a translation are all built from that single step.

Two ideas follow, and the whole course rests on them:

- **The prompt is the only thing you control at run time.** The text you send decides which continuations are likely. Prompt engineering is choosing that text on purpose.
- **The model offers a list of options, not one answer.** Settings such as temperature decide how to choose from the list.

```text
"After sunset, the pool looks"  ──►  model  ──►  warm    71%
                                                 calm    26%
                                                 purple   4%
pick one, add it to the text, and repeat
```

## Theory

**Tokens.** Models read and write **tokens**: chunks that turn up often in writing: whole short words, word endings, punctuation. Limits are counted in tokens. The **context window** is how many tokens the model can consider at once, prompt and answer together.

**From scores to probabilities.** For every token it knows, the model produces a score, called a **logit**. A higher score means a better fit. The **softmax** function turns scores into probabilities that add up to 1:

```text
power of a token       = e^(score / temperature)
probability of a token = its power ÷ the sum of all powers
```

**Temperature** divides the scores before that step. Take three tokens with scores 2, 1 and −1:

| Temperature | warm (2) | calm (1) | purple (−1) | Effect |
|---|---|---|---|---|
| 0.5 | 88% | 12% | 0.2% | Sharper: the favourite dominates |
| 1 | 71% | 26% | 4% | The model's own probabilities |
| 2 | 55% | 33% | 12% | Flatter: unlikely tokens get a chance |

Dividing by zero is impossible, so programs treat temperature 0 as a special case: always take the top token. This is **greedy decoding**. Use it when you want the same answer each time, such as sorting text into groups. Use a higher value when you want variety. Temperature does not make a model more truthful: a confident wrong answer at temperature 0 is just a wrong answer that repeats.

(The percentages are rounded.)

**Cutting off the tail.** Thousands of tokens each have a tiny chance, and together they add up. Two settings remove them before the choice:

- **top_k** keeps the k most likely tokens. With `top_k` 1 there is no choice left, so temperature has no effect.
- **top_p** keeps the smallest group of top tokens whose probabilities reach p. The group is small when the model is sure and large when it is not. This is **nucleus sampling**, from [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751).

After either cut, the remaining probabilities are rescaled to add up to 1. Programs differ in the order they apply these settings, so change one at a time.

**Length.** Ollama's `num_predict` is the most tokens an answer can have. It is a hard stop, not a request: the model does not know about it, so an answer can end in the middle of a sentence. To get a short answer, ask for one in the prompt.

**Chat models.** `llama3.2` is trained further to follow instructions, and Ollama wraps your text in a chat format before the model sees it. So "After sunset, the pool looks" may get a comment or a question back, not a plain continuation. Underneath, it is still predicting the next token.

**Running it locally.** [Ollama](https://ollama.com/download) is a free program that runs models on your own computer. There is no account and no charge, and your text stays on your machine. `ChatOllama`, from the `langchain-ollama` package, connects Python to it.

## Check questions

```question
id: what-an-llm-does
prompt: What does a large language model do at each step?
options:
  - It looks up the answer in a database
  - It predicts the next token from all the text so far
  - It writes the whole answer at once, then checks it
answer: It predicts the next token from all the text so far
explanation: >-
  The model adds one token, then reads everything again, including what it has just written. Longer answers are that
  step repeated.
```

```question
id: temperature-zero-truth
prompt: A model gives a wrong date at temperature 0.8. Will temperature 0 fix it?
options:
  - Yes, temperature 0 makes the model accurate
  - Not necessarily, because temperature 0 only makes it take its most likely token each time
  - Yes, because temperature 0 makes it check its facts
answer: Not necessarily, because temperature 0 only makes it take its most likely token each time
explanation: >-
  If the wrong date is the model's most likely answer, temperature 0 gives that wrong date every time. Temperature
  controls variety, not truth.
```

```question
id: top-k-one
prompt: With top_k set to 1, what changes when you raise the temperature from 0.5 to 2?
options:
  - The answers become more varied
  - Nothing, because only one token is left to choose
  - The answers become longer
answer: Nothing, because only one token is left to choose
explanation: >-
  top_k 1 keeps only the most likely token. Temperature changes how the probability is shared, but there is nothing
  left to share it with.
```

```question
id: cut-off-answer
prompt: An answer stops in the middle of a sentence. What is the likely cause, and what is the better fix for a short answer?
answer: It reached num_predict, the limit on tokens. Ask for a short answer in the prompt, and keep the limit as a safety stop.
explanation: >-
  The model does not know about the limit, so it cannot plan to finish in time. An instruction such as "in at most two
  sentences" changes what it writes.
```

## Hands-on

Open **Your code**. In `main.py`, `make_model` is written for you. Write four functions, and read `test_main.py` first, because the tests are the specification:

- `complete(model, prompt)` sends the prompt and returns clean text. A blank prompt raises an error.
- `softmax(scores, temperature)` is the formula above, with temperature 0 as its special case. If large scores cause an `OverflowError`, subtract the highest score from every score first: the result is the same.
- `keep_top_k(probabilities, k)` and `keep_top_p(probabilities, p)` cut the list, then rescale it.

Run the tests. They use a fake model with answers written in advance, so they need no Ollama.

**Then try a real model.** If you have not done it yet, run `npm run local-model` in `course/`: it gets Ollama and the model ready (a download of about 2 GB, once). Your code is saved in `course/.workshop/tracks/python/playgrounds/01/`. In a terminal, from `course/`:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/01
python main.py
```

On Windows, activate with `.venv\Scripts\activate`. The program asks the same question twice at temperature 0 and twice at 1.2. Compare the pairs. A connection error means Ollama is not running: run `npm run local-model` again.

## Recap and next

You built the step between a model's scores and its words, and saw what temperature, `top_k` and `top_p` really change. **Next:** lesson 2 covers zero-shot prompts, where the instruction does all the work.
