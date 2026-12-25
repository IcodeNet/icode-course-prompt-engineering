"""Lesson 5: self-consistency.

Run it with Ollama running: `python main.py`. It asks the model five times, so it takes a while.
"""

import math
import os
import re
import sys
from collections import Counter
from dataclasses import dataclass

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama

MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"
QUESTION = (
    "A hotel has 48 rooms. Three quarters are booked. Then 5 guests cancel, and each had one room. "
    "Two free rooms are being painted and cannot be used. How many rooms can the hotel still sell?"
)
PROMPT = (
    "{question}\n\nWork through the problem step by step, one short step per line.\n"
    "Then finish with one line in this form:\nAnswer: <number>"
)


@dataclass(frozen=True)
class Vote:
    """The winning answer, how many replies gave it, and how many were asked for."""

    answer: float | None
    votes: int
    asked: int

    @property
    def agreement(self) -> float:
        """The share of all replies that gave the winning answer, from 0 to 1."""
        return self.votes / self.asked if self.asked else 0.0


def make_model() -> BaseChatModel:
    """The temperature is above 0 on purpose: at 0, every reply would be the same."""
    return ChatOllama(model=MODEL_NAME, temperature=0.7, num_predict=600)


def extract_answer(reply: str) -> float | None:
    """The reader from lesson 4."""
    answers = re.findall(r"^[\s*]*answer[\s*]*:(.*)$", reply, re.IGNORECASE | re.MULTILINE)
    numbers = re.findall(r"-?\d[\d,]*(?:\.\d+)?", answers[-1]) if answers else []
    return float(numbers[0].replace(",", "")) if len(numbers) == 1 else None


def sample_answers(model: BaseChatModel, question: str, count: int) -> list[float | None]:
    """Ask the same question `count` times, one after the other, and read the answer from each reply."""
    prompt = PROMPT.format(question=question)
    return [extract_answer(model.invoke(prompt).text) for _ in range(count)]


def majority_vote(answers: list[float | None]) -> Vote:
    """Return the most common answer.

    `None` never wins, but it counts in `asked`, so unreadable replies lower the agreement. A tie for first place has
    no winner: the answer is `None`, and `votes` is what each of the tied answers got.
    """
    counts = Counter(answer for answer in answers if answer is not None).most_common(2)
    if not counts:
        return Vote(None, 0, len(answers))
    (answer, votes), *others = counts
    tied = bool(others) and others[0][1] == votes
    return Vote(None if tied else answer, votes, len(answers))


def chance_of_majority(p: float, count: int) -> float:
    """The chance that more than half of `count` replies are right, when each is right with chance `p`.

    Add up, for every winning number of right replies k: C(count, k) x p^k x (1 - p)^(count - k).
    `math.comb(count, k)` gives C(count, k). This assumes that the replies do not influence each other.
    """
    return sum(math.comb(count, k) * p**k * (1 - p) ** (count - k) for k in range(count // 2 + 1, count + 1))


def main() -> None:
    question = " ".join(sys.argv[1:]) or QUESTION
    print(question)
    answers = sample_answers(make_model(), question, 5)
    vote = majority_vote(answers)
    print(f"Answers:   {answers}\nWinner:    {vote.answer}\nAgreement: {vote.agreement:.0%}")


if __name__ == "__main__":
    main()
