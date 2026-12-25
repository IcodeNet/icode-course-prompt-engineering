A language model knows a great deal about the world and nothing about your work: not your prices, your rules or your customers.

**The goal.** Take a vague task, turn it into a reliable request to a model, check what comes back, and show with numbers that it works.

**The main terms.**

| Term | The question it answers |
|---|---|
| Prompt engineering | How do I ask? |
| In-context learning | How does the model pick up my task from what is in front of it? |
| Context engineering | What should the model see, and what should stay out? |

**Where this course fits.** It is the base for the later courses on the path to becoming an AI engineer.

1. [Homer AI](https://github.com/IcodeNet/homer-ai): what is inside a model. Useful first, not required.
2. **This course:** ask well, choose the context, check and measure.
3. [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course): build agents that use tools.
4. [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals): build an agent in TypeScript, and test it.
5. [Azure AI Search for Apps and Agents](https://github.com/IcodeNet/senior-ai-engineer-labs): find the right context among many documents.

**Before you start:** you need simple Python. The first step, **Start here**, explains all of this with examples.

**Not sure what is set up?** Run `npm run help` in the `course` folder. It shows what is done, explains each step and gives the next command. It changes nothing.

**For the real model:** install [Ollama](https://ollama.com/download), a free program that runs models on your own computer. Then run this once, in the `course` folder. It starts Ollama if needed, downloads the model (about 2 GB), and tells you if something is missing:

```sh
npm run local-model
```

You can start without it: the tests use answers written in advance.

**New to Icode Workshop?** Watch the [short video](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-90s.mp4) (1 minute 24 seconds).
