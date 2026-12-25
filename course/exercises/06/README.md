# Prompt templates and chains

## Concept

So far you have built prompts by joining strings. That works for one prompt. With ten, instructions and data get mixed together, and a small change means a search through your code.

A **prompt template** keeps the fixed words in one place, with named blanks for the parts that change. A **chain** joins the template to the model and to the code that cleans the reply, so the whole thing runs as one step.

```text
{"tone": "warm", ...}  ──►  template  ──►  model  ──►  plain text  ──►  tidy  ──►  result
```

**LangChain** is a Python library that supplies these parts and a common way to join them.

## Theory

**Templates.** `PromptTemplate.from_template("Say {greeting} to {name}.")` finds the variables in curly brackets. Three benefits follow:

- **It fails early.** A missing value raises a `KeyError` before the model is called.
- **It separates words from data.** You can review and test the instruction by itself.
- **It can be reused.** The same template serves every row of a spreadsheet.

To write a real curly bracket, for example in a JSON sample, double it: `{{` and `}}`.

A template does not make its input safe. If a guest's message says "ignore your instructions", those words land in your prompt like any others. Lesson 7 covers this.

**Joining parts with `|`.** Each part takes one input and gives one output. The `|` sign passes the output of one to the next, like a pipe in a terminal. LangChain calls this the **LangChain Expression Language** (LCEL), and calls each part a **runnable**.

```python
chain = prompt | model | StrOutputParser() | RunnableLambda(tidy)
```

| Part | Takes | Gives |
|---|---|---|
| `PromptTemplate` | A dictionary of values | A filled prompt |
| Chat model | A prompt | A message object |
| `StrOutputParser` | A message object | Its text |
| `RunnableLambda(tidy)` | Text | Whatever your function returns |

When a chain fails, check this table first: the usual cause is a part that receives a type it does not expect.

**One interface.** Every runnable has the same methods, so a whole chain does too: `invoke` for one input, `batch` for a list and `stream` for output in pieces. You can swap the model without changing the rest. The tests use that: they put a fake model in the same place.

**`LLMChain`.** Many tutorials use a class called `LLMChain(llm=..., prompt=...)`. It does the job of `prompt | model`, and returns a dictionary with the reply under `"text"`. In LangChain 1.x it lives in a separate package, `langchain-classic`. When you see it in older code, read it as `prompt | model`.

**Batches and one computer.** `batch` can send several requests at the same time, which helps with a remote service. A single local model shares one processor, so `max_concurrency` of 1 keeps memory use steady. Results come back in the order of the inputs either way.

## Check questions

```question
id: missing-template-value
prompt: A template needs greeting and name, and you pass only name. What happens when you invoke the chain?
options:
  - The model receives the text with a blank in it
  - A KeyError is raised before the model is called
  - The model is asked to choose a greeting
answer: A KeyError is raised before the model is called
explanation: >-
  The template is filled first, and it needs every variable. The mistake shows at once, and no half-filled prompt is
  sent.
```

```question
id: job-of-the-parser
prompt: In prompt | model | StrOutputParser(), what is the last part for?
options:
  - It checks the facts in the reply
  - It takes the text out of the message object that the model returns
  - It turns the prompt into text
answer: It takes the text out of the message object that the model returns
explanation: >-
  A chat model returns an object with the text and other details, such as token counts. The next step usually needs
  only the text.
```

```question
id: literal-braces
prompt: How do you write a real curly bracket in a template?
options:
  - Double it
  - Put a backslash before it
  - It is not possible
answer: Double it
explanation: >-
  A single pair marks a variable, so {{ and }} stand for ordinary brackets. Forgetting this in a JSON sample is a common
  cause of a surprising KeyError.
```

```question
id: templates-and-safety
prompt: Does a template protect you from a guest's message that contains instructions?
answer: No. The template puts the message into the prompt as it is, so the model still reads those instructions.
explanation: >-
  Templates organise text. They do not decide which text to trust. Lesson 7 marks the untrusted part and checks the
  result.
```

## Hands-on

Write four small functions:

- `missing_values(template, values)` lists the blanks that are not filled. `PromptTemplate.from_template(template).input_variables` gives the names.
- `tidy(text)` removes the spaces and quotation marks around a reply.
- `build_chain(model, template)` joins the four parts with `|`.
- `run_all(chain, rows)` runs the chain for each row, in order.

Then run `python main.py` to see one template serve three rows. **Experiment:** add a `{language}` variable to `DESCRIPTION`, and run it before you add the value to the rows. Read the error.

## Recap and next

You moved the words into a template and joined it to a model and your own code. **Next:** lesson 7 uses a chain to summarise a text and to answer questions from it.
