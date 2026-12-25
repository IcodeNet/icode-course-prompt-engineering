# Start here: the goal, the ideas and the path

## Concept

A language model knows a great deal about the world and nothing about your work. It has never seen your prices, your rules or your customers. It also forgets: every request starts from nothing.

So one question decides whether an AI product works: **what do you put in front of the model, and how do you know it was enough?** This course teaches you to answer it.

**The goal.** By the end, you can take a vague task, turn it into a reliable request to a model, check what comes back, and show with numbers that it works. You also know *why* each technique works, so you can choose one and are not left to copy recipes.

**How it runs.** The examples follow an invented hotel, because its problems are easy to picture: sorting messages, answering guests, reading reviews. Everything runs on your own computer with a free model. You build each technique yourself in a few short functions, then try it.

```text
Start here     what the model sees, and why it matters
Lesson 1       how a model picks its next word
Lessons 2-5    techniques: instructions, examples,
               reasoning, voting
Lessons 6-8    real tasks: templates, grounded answers,
               roles, code
Lesson 9       measuring: which prompt is better?
Recap          the whole picture
```

Lessons 2 to 5 are about how to ask, and lesson 3 is where in-context learning does the work. Lesson 7 is context engineering in use: you choose the facts that the model sees.

**What you need to know first:** simple Python (functions, lists, dictionaries and small classes). You need no machine learning. Lessons 1 and 5 use a little maths, and each explains it with a worked table.

**New to Icode Workshop?** Watch how it works before you go on: the [short video](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-90s.mp4) (1 minute 24 seconds) or the [full tour](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-3min.mp4) (3 minutes 20 seconds). Both show how to read a lesson, run the tests, reset your code and compare it with the solution. They are filmed in another iCode course, so the lessons look different and the buttons are the same. The voice is AI-generated, and [captions](https://github.com/IcodeNet/Icode-workshop/tree/main/docs/video) are available.

The next page explains the three ideas behind the answer: prompt engineering, in-context learning and context engineering.

## Theory

**The main terms.** Three terms come up all the time. They sound alike, and they answer different questions.

**Prompt engineering: how do I ask?** A **prompt** is the text you send to a model. Prompt engineering is writing and testing that text so that the answers are good, and stay good. "Tell me about this review" and "Choose one label: positive, negative or mixed" can use the same model and give very different results.

**In-context learning: how does the model pick up my task?** Show a model a few worked examples in the prompt, and it continues the pattern, although nobody has retrained it. This is **in-context learning**: learning from what is in front of it. The learning is temporary. The model itself does not change, and the next request knows nothing about it. It became widely known with the GPT-3 paper, [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165). It is the reason that prompts can teach at all.

**Context engineering: what should the model see?** The **context** is everything the model reads for one request. Your instruction is only one part of it:

```text
┌──────────── the context ──────────────┐
│ instructions   who you are, the rules │
│ examples       worked answers         │
│ facts          the hotel's own guide  │
│ history        the talk so far        │
│ tool results   what a program found   │
│ the question   what the guest asks    │
└───────────────────┬───────────────────┘
                    ▼
                the answer
```

**Context engineering** is choosing what goes in, what stays out and in what order, for every request. A perfect instruction cannot help if the breakfast time is missing.

| | The question it answers | In the hotel |
|---|---|---|
| Prompt engineering | How do I ask? | "Answer in one sentence. If you do not know, say so." |
| In-context learning | How does the model pick up my task? | Three sorted messages, then a new one |
| Context engineering | What should the model see? | The guide's breakfast section, and not the staff rota |

They work together. In-context learning is an *effect*: it lets examples in a prompt teach. Prompt engineering is writing one part of the context well. Context engineering is the wider job. Anthropic, the company that makes the Claude models, describes it as the natural next step after prompt engineering, in [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

**Why not send everything?** There are three reasons:

- **Space.** A model reads a limited number of tokens at once (a token is a small piece of text, and lesson 1 explains it). The limit is the **context window**.
- **Time.** More text takes longer to read, and paid services charge for it.
- **Attention.** More is not always better. In [Lost in the Middle](https://arxiv.org/abs/2307.03172), models used a fact best when it was near the start or the end of a long text, and noticeably less well when it was in the middle.

So the aim is not the most context. It is the **smallest context that contains what the task needs**.

**Where this course fits.** An AI engineer builds products on top of models. They rarely train one. The job is to give the model the right context, connect it to data and tools, test the result and keep it running safely. This course is the base for the rest of the path:

| Step on the path | What it adds |
|---|---|
| [Homer AI](https://github.com/IcodeNet/homer-ai) | What is inside a model. Useful before this course, not required |
| **This course** | Asking well, choosing the context, checking and measuring |
| [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course) | Agents: models that use tools, remember and act |
| [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals) | Testing an agent: golden sets (cases with trusted answers), model judges and traces |
| [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs) | Finding the right context among many documents, in the cloud |

An agent reads its instructions, examples, facts and tool results as context, again and again. If you can build one good context, you can understand an agent. If you cannot, an agent only makes the problem harder to see.

**Definitions to keep.** Come back to this table whenever a lesson uses one of these words.

| Term | Definition | Taught in |
|---|---|---|
| Prompt | The text you send to a model to get an answer | Here |
| Prompt engineering | Planning, writing and testing prompts so that a model's answers reach a set goal, arrive in the format you need, and follow the reasoning steps that the task calls for | Every lesson |
| In-context learning | A model picking up a task from what is in the prompt, for that one request, with no retraining | Here and lesson 3 |
| Context engineering | Choosing everything a model reads for one request: what goes in, what stays out, and in what order | Here and lesson 7 |
| Token | A small piece of text, often a word or part of one, that a model reads and writes as a unit | Lesson 1 |
| Temperature | A setting that decides how often a model picks a less likely next token. Low is steady, high is varied | Lesson 1 |
| Zero-shot prompt | An instruction with no worked examples | Lesson 2 |
| One-shot and few-shot prompts | An instruction with one worked example, or with several | Lesson 3 |
| Chain-of-thought prompt | A request for the working first and the answer last | Lesson 4 |
| Self-consistency | Asking the same question several times and keeping the answer that most replies reach | Lesson 5 |
| Prompt template | A prompt with named gaps that a program fills in each time | Lesson 6 |
| Grounding | Giving a model the facts and telling it to answer only from them | Lesson 7 |
| Role | A description of who the model should act as, which sets the style of its answers | Lesson 8 |
| Evaluation | Scoring a prompt on a fixed set of cases with known answers | Lesson 9 |

**What this course does not promise.** No prompt makes a model always right. You will learn to make good answers likely, to notice bad ones, and to put firm limits in code, where they belong.

## Check questions

```question
id: three-terms
prompt: A guest assistant writes politely but gives the wrong breakfast time, because nobody gave it the hotel's guide. What needs fixing first?
options:
  - The wording of the instruction
  - The context, because the fact it needs is missing
  - The model, because it needs more training
answer: The context, because the fact it needs is missing
explanation: >-
  Better wording cannot supply a fact that the model has never seen. Decide what the model must see first, and then
  improve how you ask.
```

```question
id: in-context-learning-lasts
prompt: You show a model three sorted messages, and it sorts the fourth correctly. You then send a new request without the examples. What does the model remember?
options:
  - The pattern from the three examples
  - Nothing, because the learning lasted only for that one request
  - Only the last example
answer: Nothing, because the learning lasted only for that one request
explanation: >-
  In-context learning happens while the model reads. The model itself is unchanged, so the examples have to be sent
  again each time they are needed.
```

```question
id: more-context
prompt: Why not put every document you have into the context?
options:
  - The model refuses more than one document
  - It costs space and time, and a fact in the middle of a long text is easier for the model to miss
  - Documents can only be used for training
answer: It costs space and time, and a fact in the middle of a long text is easier for the model to miss
explanation: >-
  Aim for the smallest context that contains what the task needs. Finding those parts among many documents is a skill of
  its own, called retrieval, and later courses on the path cover it.
```

```question
id: prompt-inside-context
prompt: In your own words, how do prompt engineering and context engineering relate?
answer: Prompt engineering is about how to word the request. Context engineering is about everything the model reads for that request, and the wording is one part of it.
explanation: >-
  Both are needed. A clear question without the facts gets a guess, and the right facts with an unclear question get an
  answer to something else.
```

## Hands-on

Your first job is to build a context that fits. `Piece` (a named part of the context) and `estimate_tokens` are written for you. Write two functions in `main.py`, and read `test_main.py` first, because the tests are the specification:

- `choose_pieces(pieces, limit)` keeps every required piece, then adds the optional ones that still fit, in the order given. The most useful piece comes first, so the order is your decision about what matters. The limit counts the texts only. The headings and the question add a few tokens, so a real program leaves some room.
- `build_context(pieces, limit)` turns the chosen pieces into one text, each under its own heading.

Press **Run tests**. A starter fails with "Not implemented" until you write the function, so red at the start is normal. **Compare** shows your code beside the solution when you are stuck.

**Then see why it matters.** This part uses a real model, through [Ollama](https://ollama.com/download), a free program that runs models on your own computer. Leave the terminal that runs `npm start` open. Open a second one, and go to the `course` folder in it. The first command gets Ollama and the model ready, and shows what to install if something is missing:

```sh
npm run local-model
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/00
python main.py
```

On Windows, activate with `.venv\Scripts\activate`. The program asks when breakfast finishes, first with no context and then with yours. The first answer has to be a guess or a refusal. The second should be the hotel's real time, from the same model and the same question. **Experiment:** set `LIMIT` to 40 and run it again. Breakfast no longer fits, but the smaller pool piece does. Does the model say that it does not know, or does it use the pool's hours?

## Recap and next

You know the goal of the course, what each of the three terms means and where this step sits on the path. You also built a context and saw how it changes an answer. **Next:** lesson 1 looks inside the model, at how it picks its next word.
