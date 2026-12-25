"""Lesson 3: one-shot and few-shot prompts.

Run it with Ollama running: `python main.py "The lift has been out of order since Monday."`.
"""

import os
import re
import sys
from dataclasses import dataclass

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"
INSTRUCTION = "Sort each guest message into one queue: {labels}. Reply with the queue only."


@dataclass(frozen=True)
class Example:
    """One worked example: a message, and the queue it belongs to."""

    text: str
    label: str


# The hotel's own rule: anything a guest reports as broken is "fix", even when it is phrased as a question.
EXAMPLES = [
    Example("Is the air conditioning meant to make that noise?", "fix"),
    Example("The bathroom light keeps flickering.", "fix"),
    Example("Could we have two more towels?", "bring"),
    Example("Please send up a cot for the baby.", "bring"),
    Example("What time does breakfast finish?", "answer"),
    Example("Is there a bus to the old town?", "answer"),
]


def make_model() -> BaseChatModel:
    return ChatOllama(model=MODEL_NAME, temperature=0, num_predict=20)


def labels_of(examples: list[Example]) -> list[str]:
    """Return each label once, in the order it first appears."""
    return list(dict.fromkeys(example.label for example in examples))


def balanced(examples: list[Example], per_label: int) -> list[Example]:
    """Pick the first `per_label` examples of every label, taking the labels in turn.

    With labels a and b and `per_label` 2, the order is a, b, a, b. A label with too few examples raises
    `ValueError("Not enough examples for: <label>")`.
    """
    groups = {label: [e for e in examples if e.label == label] for label in labels_of(examples)}
    for label, group in groups.items():
        if len(group) < per_label:
            raise ValueError(f"Not enough examples for: {label}")
    return [groups[label][index] for index in range(per_label) for label in groups]


def build_messages(text: str, examples: list[Example], labels: list[str]) -> list[BaseMessage]:
    """Return the conversation to send.

    First a system message with `INSTRUCTION`, its labels joined by ", ". Then each example as a human message (its
    text) and an AI message (its label). Last, the new text as a human message. With no examples it is zero-shot.
    """
    messages: list[BaseMessage] = [SystemMessage(INSTRUCTION.format(labels=", ".join(labels)))]
    for example in examples:
        messages += [HumanMessage(example.text), AIMessage(example.label)]
    return [*messages, HumanMessage(text)]


def parse_label(reply: str, labels: list[str]) -> str | None:
    """The parser from lesson 2."""
    found = [label for label in labels if re.search(rf"\b{re.escape(label)}\b", reply, re.IGNORECASE)]
    return found[0] if len(found) == 1 else None


def classify(model: BaseChatModel, text: str, examples: list[Example], labels: list[str]) -> str | None:
    """Sort one message, using the examples given."""
    return parse_label(model.invoke(build_messages(text, examples, labels)).text, labels)


def main() -> None:
    texts = [" ".join(sys.argv[1:])] if len(sys.argv) > 1 else [
        "Should the shower be cold all morning?",
        "Any chance of an extra pillow?",
        "Where can I park?",
    ]
    model, labels = make_model(), labels_of(EXAMPLES)
    for text in texts:
        print(text)
        for name, per_label in (("zero-shot", 0), ("few-shot ", 2)):
            print(f"  {name}: {classify(model, text, balanced(EXAMPLES, per_label), labels)}")


if __name__ == "__main__":
    main()
