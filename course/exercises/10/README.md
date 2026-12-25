# Recap: what we learned

The introduction set the goal: turn a vague task into a reliable request, check what comes back, and show with numbers that it works. One idea sits underneath all of it. A model predicts likely text, so you choose its context to shape what is likely, then check and measure the result.

## What each step solved

| Lesson | The problem | What you built | What changes in production |
|---|---|---|---|
| Start here | A model knows nothing about your work | A context that fits a limit | Choose the context for each request, and record what was sent |
| 1. How a model picks its next word | Settings felt like magic | Softmax, `top_k` and `top_p` in plain Python | Record the model and settings beside every result |
| 2. Zero-shot prompts | Vague requests get vague replies | A four-part instruction and a strict parser | Decide what happens to a `None`: retry, or ask a person |
| 3. One-shot and few-shot prompts | Some rules are hard to put into words | Balanced examples as a conversation | Review examples like code, because they hold your rules |
| 4. Chain-of-thought prompts | Problems with several steps go wrong | Working first, then one readable answer | Do sums in code, and let the model handle the language |
| 5. Self-consistency | One reply can be unlucky | Several replies, a vote and an agreement score | Send low agreement to a person |
| 6. Prompt templates and chains | Words and data get mixed together | Template, model, text and your own function in a chain | Keep templates in version control, with tests |
| 7. Summarising, and answering from a text | Models invent facts | Grounded answers with an honest way out | Add search when the text no longer fits in a prompt |
| 8. Roles, and generating code | Generated code gets run | Code taken out of a reply and run read-only | Use a database account that cannot write |
| 9. Measuring a prompt | "It looks better" is not evidence | Cases, scores, mistakes and a rule for switching | Run the cases on every change of prompt or model |

## Check questions

```question
id: first-prompt-to-try
prompt: You have a new task. Which prompt do you try first?
options:
  - Self-consistency, because it is the most advanced
  - Zero-shot, because it is the simplest and shows what the model can already do
  - Few-shot with as many examples as fit
answer: Zero-shot, because it is the simplest and shows what the model can already do
explanation: >-
  Start simple, measure, and add a technique only when the mistakes show a need for it. Every addition costs time on
  every call.
```

```question
id: only-code-can-promise
prompt: A model must never give a refund above 50 euros. Where does that rule belong?
options:
  - In the system message
  - In the examples
  - In the code that acts on the reply
answer: In the code that acts on the reply
explanation: >-
  A prompt makes behaviour likely. Only code can guarantee a limit. It is still sensible to state the rule in the prompt
  too, so that replies match what the code allows.
```

```question
id: agreement-or-accuracy
prompt: What is the difference between high agreement (lesson 5) and high accuracy (lesson 9)?
answer: Agreement means that the model gives the same answer each time. Accuracy means that its answers match ones known to be right.
explanation: >-
  A model can be consistently wrong. You can measure agreement without knowing the truth, but accuracy needs a golden
  set.
```

## Further reading

- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165): the GPT-3 paper, on learning from examples in a prompt.
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), and [Lost in the Middle](https://arxiv.org/abs/2307.03172): choosing what a model sees, and why more is not always better.
- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903), and [Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916).
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171).
- [Rethinking the Role of Demonstrations](https://arxiv.org/abs/2202.12837) and [Calibrate Before Use](https://arxiv.org/abs/2102.09690): what examples really teach, and how they mislead.
- [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751): where `top_p` comes from.
- [Language Models Don't Always Say What They Think](https://arxiv.org/abs/2305.04388): why written reasoning is not proof.
- [LangChain and LangGraph: build LLM apps and agents in Python](https://github.com/IcodeNet/langchain-langgraph-course): the next course, on tools, memory and agents.
