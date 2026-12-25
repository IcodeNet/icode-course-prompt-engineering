"""Lesson 4: chain-of-thought prompts.

Run it with Ollama running: `python main.py`.
"""

import os
import re
import sys
from dataclasses import dataclass

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama

MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"
QUESTION = (
    "A hotel has 48 rooms. Three quarters are booked. Then 5 guests cancel, and each had one room. "
    "Two free rooms are being painted and cannot be used. How many rooms can the hotel still sell?"
)  # 48 x 3/4 = 36 booked; 36 - 5 = 31; 48 - 31 = 17 free; 17 - 2 = 15.


@dataclass(frozen=True)
class Solution:
    """What the model wrote, and the number read from it (`None` when there is no clear answer)."""

    text: str
    answer: float | None


def make_model() -> BaseChatModel:
    return ChatOllama(model=MODEL_NAME, temperature=0, num_predict=600)


def direct_prompt(question: str) -> str:
    """Ask for the number at once, with no room to work it out."""
    return f"{question.strip()}\n\nReply with one line only, in this form:\nAnswer: <number>"


def step_by_step_prompt(question: str) -> str:
    """Ask for the working first and the answer last.

    The question, a blank line, then these three lines:

    Work through the problem step by step, one short step per line.
    Then finish with one line in this form:
    Answer: <number>
    """
    return (
        f"{question.strip()}\n\n"
        "Work through the problem step by step, one short step per line.\n"
        "Then finish with one line in this form:\n"
        "Answer: <number>"
    )


def extract_answer(reply: str) -> float | None:
    """Read the number from the last line that starts with "Answer:". Return `None` when there is no such line.

    Models write numbers in many ways: `15`, `15 rooms`, `**15**`, `£1,250.50` and `-3` are all accepted. Capital
    letters and asterisks around "Answer:" do not matter. Numbers in the working are never used.
    A line with more than one number, such as `48 - 33 = 15`, is unclear, so it also gives `None`.
    """
    answers = re.findall(r"^[\s*]*answer[\s*]*:(.*)$", reply, re.IGNORECASE | re.MULTILINE)
    if not answers:
        return None
    numbers = re.findall(r"-?\d[\d,]*(?:\.\d+)?", answers[-1])
    return float(numbers[0].replace(",", "")) if len(numbers) == 1 else None


def solve(model: BaseChatModel, prompt: str) -> Solution:
    """Send a prompt, keep the whole reply and read the answer from it."""
    text = model.invoke(prompt).text
    return Solution(text=text, answer=extract_answer(text))


def main() -> None:
    question = " ".join(sys.argv[1:]) or QUESTION
    model = make_model()
    print(question)
    for name, build in (("Direct", direct_prompt), ("Step by step", step_by_step_prompt)):
        solution = solve(model, build(question))
        print(f"\n--- {name}: {solution.answer}\n{solution.text}")


if __name__ == "__main__":
    main()
