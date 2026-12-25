"""Lesson 6: prompt templates and chains.

Run it with Ollama running: `python main.py`.
"""

import os

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import Runnable, RunnableLambda
from langchain_ollama import ChatOllama

MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"
DESCRIPTION = "Write one {tone} sentence that describes this hotel feature to a guest: {feature}"


def make_model() -> BaseChatModel:
    return ChatOllama(model=MODEL_NAME, temperature=0.3, num_predict=80)


def missing_values(template: str, values: dict[str, object]) -> list[str]:
    """Return the names of the template's variables that `values` does not fill, in alphabetical order."""
    return sorted(set(PromptTemplate.from_template(template).input_variables) - set(values))


def tidy(text: str) -> str:
    """Remove spaces and quotation marks around a reply. Models often add quotation marks to a sentence they write."""
    return text.strip().strip('"“”').strip()


def build_chain(model: BaseChatModel, template: str) -> Runnable:
    """Return a chain: the template, then the model, then plain text, then `tidy`.

    Join the four parts with `|`. `RunnableLambda(tidy)` turns a function into a part of a chain.
    """
    return PromptTemplate.from_template(template) | model | StrOutputParser() | RunnableLambda(tidy)


def run_all(chain: Runnable, rows: list[dict[str, object]]) -> list[str]:
    """Run the chain once for each row, one at a time, and return the results in the same order.

    `chain.batch` does this. `config={"max_concurrency": 1}` makes it one at a time, which suits one local model.
    """
    return chain.batch(rows, config={"max_concurrency": 1})


def main() -> None:
    chain = build_chain(make_model(), DESCRIPTION)
    rows = [
        {"tone": "playful", "feature": "a rooftop pool that opens at sunrise"},
        {"tone": "formal", "feature": "a rooftop pool that opens at sunrise"},
        {"tone": "warm", "feature": "free bicycles for guests"},
    ]
    for row, text in zip(rows, run_all(chain, rows), strict=True):
        print(f"[{row['tone']}] {text}\n")


if __name__ == "__main__":
    main()
