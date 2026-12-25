"""Lesson 2: zero-shot prompts.

Run it with Ollama running: `python main.py "The room was spotless and quiet."`.
"""

import os
import re
import sys

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama

MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"
LABELS = ["positive", "negative", "mixed"]


def make_model() -> BaseChatModel:
    """Return a local model at temperature 0, so the same review gets the same label."""
    return ChatOllama(model=MODEL_NAME, temperature=0, num_predict=20)


def build_prompt(review: str, labels: list[str]) -> str:
    """Return a zero-shot prompt with four parts, separated by blank lines.

    1. The task:    Classify the hotel review.
    2. The options: Choose exactly one label: positive, negative, mixed.
    3. The format:  Reply with the label only.
    4. The input:   Review: <the review, without spaces around it>
    """
    return "\n\n".join(
        [
            "Classify the hotel review.",
            f"Choose exactly one label: {', '.join(labels)}.",
            "Reply with the label only.",
            f"Review: {review.strip()}",
        ]
    )


def parse_label(reply: str, labels: list[str]) -> str | None:
    """Find the label in a reply. Return `None` when the reply names no label, or more than one.

    Capital letters do not matter, and a label counts only as a whole word: "impositive" is not "positive".
    """
    found = [label for label in labels if re.search(rf"\b{re.escape(label)}\b", reply, re.IGNORECASE)]
    return found[0] if len(found) == 1 else None


def classify(model: BaseChatModel, review: str, labels: list[str] = LABELS) -> str | None:
    """Classify one review with a zero-shot prompt."""
    return parse_label(model.invoke(build_prompt(review, labels)).text, labels)


def main() -> None:
    reviews = [" ".join(sys.argv[1:])] if len(sys.argv) > 1 else [
        "The room was spotless and the staff remembered our names.",
        "Two hours to check in, and the shower was cold.",
        "Lovely pool, but the walls are so thin that we barely slept.",
    ]
    model = make_model()
    for review in reviews:
        print(f"{classify(model, review)}: {review}")


if __name__ == "__main__":
    main()
