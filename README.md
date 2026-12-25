# Prompt engineering with local models

A language model knows a lot about the world and nothing about your work. This course teaches you what to put in front of a model, how to ask, and how to check that it worked.

**The goal:** take a vague task, turn it into a reliable request to a model, check what comes back, and show with numbers that it works.

It covers three ideas that are easy to mix up:

- **Prompt engineering:** how to word the request.
- **In-context learning:** how a model picks up a task from what is in the prompt, with no training.
- **Context engineering:** how to choose everything the model sees: instructions, examples, facts and history.

It is for people who can read simple Python. You learn the theory of each technique, build it in a few short functions, then try it on a free model that runs on your own computer.

There is **no account, no API key and no charge**. The models run through [Ollama](https://ollama.com/download), and what you type stays on your machine. The tests use a fake model with answers written in advance, so they run without Ollama too.

## The lessons

| # | Lesson | The idea | You build |
|---|---|---|---|
| – | Start here | The goal, the three ideas and the path | A context that fits a limit |
| 1 | How a model picks its next word | Tokens, temperature, top_k and top_p | The sampling maths, in plain Python |
| 2 | Zero-shot prompts | An instruction with no examples | A clear prompt, and a parser that refuses to guess |
| 3 | One-shot and few-shot prompts | Learning from examples in the prompt | Balanced examples, written as a conversation |
| 4 | Chain-of-thought prompts | Working before answers | A step-by-step prompt and an answer reader |
| 5 | Self-consistency | Ask several times and vote | The vote, and the maths of when it helps |
| 6 | Prompt templates and chains | Keep the words apart from the data | A LangChain chain with your own function in it |
| 7 | Summarising, and answering from a text | Grounding, and "I don't know" | Grounded answers, checked for invented numbers |
| 8 | Roles, and generating code | System messages, and running code safely | A question turned into a read-only database query |
| 9 | Measuring a prompt | Evidence, not impressions | A score, the mistakes, and a rule for switching |

A recap closes the course. Each lesson has a concept, the theory with links to the research, check questions with explained answers, and a coding task with tests.

## Where this course fits

This course is an early step on the iCode path to becoming an expert AI engineer. Each course stands on its own. This is the order we suggest:

1. [Homer AI](https://github.com/IcodeNet/homer-ai): build a small language model, to see what is inside one.
2. **Prompt engineering with local models** (this course): get reliable answers from a model, and measure them.
3. [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course): give a model tools, memory and your own documents.
4. [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals): build an agent and test it with golden sets (cases with trusted answers), model judges and traces. The code is in TypeScript.
5. [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs): search and grounded answers on a cloud service.

You can start here. Homer AI helps with the theory in lesson 1, but you do not need it. The introduction explains what an AI engineer does and what each course adds.

## What you need

- **Python 3.11 or later**, from [python.org](https://www.python.org/downloads/).
- **Node.js 22.13 or later**, with npm. You write Python; Node.js runs [Icode Workshop](https://github.com/IcodeNet/Icode-workshop), the course engine.
- **Git.**
- **Ollama**, from [ollama.com/download](https://ollama.com/download), to try a real model. `npm run local-model` then downloads the model (about 2 GB, once). The tests do not need it.

## Start

```sh
git clone https://github.com/IcodeNet/icode-course-prompt-engineering.git
cd icode-course-prompt-engineering/course
npm run help     # shows the set-up step by step; it only looks, so run it whenever you are unsure
npm run setup          # installs the course engine and a private Python environment in course/.venv
npm run local-model    # gets Ollama and the model ready, or shows how to install Ollama
npm run doctor:python  # checks Python, the packages and Ollama
npm start              # opens the workshop at http://127.0.0.1:5173
```

Run every `npm` command in the `course` folder. If another program already uses one of the workshop's ports, such as a second course that is still running, `npm start` uses the next free port and prints the address to open.

Pick a lesson, edit **Your code**, then choose **Run tests**. Your work is saved in `course/.workshop/`, which git ignores. **Reset your code to the starter** brings the starter back and keeps a backup.

## Try a real model

Each lesson ends with a program to run against your local model:

```sh
cd course
source .venv/bin/activate                          # Windows: .venv\Scripts\activate
cd .workshop/tracks/python/playgrounds/01          # the number of the lesson
python main.py
```

`llama3.2` is small, so it makes mistakes. That is useful here: you see where each technique helps and where it does not. To try another model, pull it and name it:

```sh
ollama pull llama3.1:8b
COURSE_CHAT_MODEL=llama3.1:8b python main.py       # Windows PowerShell: set $env:COURSE_CHAT_MODEL first
```

## Course commands

From `course/`:

| Command | What it does |
|---|---|
| `npm run help` | A set-up tutorial in the terminal: shows what is done, explains each step and gives the next command. It changes nothing |
| `npm run setup` | Installs the engine and the Python environment |
| `npm run doctor` | Checks the engine, Node.js and Python |
| `npm run local-model` | Gets the free local model ready: starts Ollama and downloads the model, or shows how to install Ollama |
| `npm run doctor:python` | Checks Python, the packages, and whether Ollama and the model are ready |
| `npm start` | Starts the workshop |
| `npm run validate` | Checks the course structure and the check questions |
| `npm test` | Checks that every starter fails and every solution passes |
| `npm run certificate -- --name "Your name"` | Issues a certificate once every coding task passes |

## Licence

Free to use for learning, not to copy or resell: see [LICENSE](LICENSE). Copyright iCode.net Limited.
