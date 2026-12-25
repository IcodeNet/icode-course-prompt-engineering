"""Lesson 9: measuring a prompt.

Run it with Ollama running: `python main.py`. It asks the model 24 questions, so it takes a while.
"""

import json
import os
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"
LABELS = ["fix", "bring", "answer"]
INSTRUCTION = "Sort each guest message into one queue: fix, bring, answer. Reply with the queue only."
# None of these messages is in cases.json: a test case must never be an example too.
EXAMPLES = [
    ("Is the air conditioning meant to make that noise?", "fix"),
    ("Could we have two more towels?", "bring"),
    ("What time does breakfast finish?", "answer"),
    ("The bathroom light keeps flickering.", "fix"),
    ("Please send up a cot for the baby.", "bring"),
    ("Is there a bus to the old town?", "answer"),
]

# A strategy is any function that takes a message and returns a label, or None when it cannot decide.
Strategy = Callable[[str], str | None]


@dataclass(frozen=True)
class Case:
    """One message, with the label a person gave it."""

    text: str
    label: str


@dataclass(frozen=True)
class Report:
    """The result of one strategy. `failures` holds each case it got wrong, with what it said."""

    name: str
    total: int
    failures: list[tuple[Case, str | None]]

    @property
    def score(self) -> float:
        """The share of cases that were right, from 0 to 1."""
        return (self.total - len(self.failures)) / self.total


def make_model() -> BaseChatModel:
    return ChatOllama(model=MODEL_NAME, temperature=0, num_predict=20)


def load_cases(path: Path = Path(__file__).with_name("cases.json")) -> list[Case]:
    return [Case(**item) for item in json.loads(path.read_text(encoding="utf-8"))]


def prompt_strategy(model: BaseChatModel, examples: list[tuple[str, str]]) -> Strategy:
    """Return a strategy that classifies with this model and these examples, as in lesson 3."""

    def classify(text: str) -> str | None:
        messages: list[BaseMessage] = [SystemMessage(INSTRUCTION)]
        for example, label in examples:
            messages += [HumanMessage(example), AIMessage(label)]
        reply = model.invoke([*messages, HumanMessage(text)]).text
        found = [label for label in LABELS if re.search(rf"\b{label}\b", reply, re.IGNORECASE)]
        return found[0] if len(found) == 1 else None

    return classify


def leaked(cases: list[Case], examples: list[tuple[str, str]]) -> list[str]:
    """Return the text of every case that is also an example. Capital letters and spaces around it do not matter."""
    seen = {text.strip().lower() for text, _ in examples}
    return [case.text for case in cases if case.text.strip().lower() in seen]


def evaluate(name: str, strategy: Strategy, cases: list[Case]) -> Report:
    """Run the strategy once on every case and report what it got wrong.

    With no cases there is nothing to measure: raise `ValueError("There are no cases to measure.")`.
    """
    if not cases:
        raise ValueError("There are no cases to measure.")
    results = [(case, strategy(case.text)) for case in cases]
    return Report(name, len(cases), [(case, got) for case, got in results if got != case.label])


def score_by_label(report: Report, cases: list[Case]) -> dict[str, float]:
    """Return the share that was right for each label, in the order the labels first appear in `cases`."""
    wrong = [case.label for case, _ in report.failures]
    totals = [case.label for case in cases]
    return {label: 1 - wrong.count(label) / totals.count(label) for label in dict.fromkeys(totals)}


def worth_switching(current: Report, candidate: Report, min_extra_right: int = 2) -> bool:
    """Say whether the candidate is right on at least `min_extra_right` more cases than the current strategy.

    Reports on different numbers of cases cannot be compared: raise `ValueError("Compare reports on the same cases.")`.
    """
    if current.total != candidate.total:
        raise ValueError("Compare reports on the same cases.")
    return len(current.failures) - len(candidate.failures) >= min_extra_right


def main() -> None:
    cases, model = load_cases(), make_model()
    assert not leaked(cases, EXAMPLES), "A test case is also an example."
    zero = evaluate("zero-shot", prompt_strategy(model, []), cases)
    few = evaluate("few-shot", prompt_strategy(model, EXAMPLES), cases)
    always_answer = evaluate("always say answer", lambda text: "answer", cases)
    for report in (always_answer, zero, few):
        print(f"{report.name}: {report.score:.0%} {score_by_label(report, cases)}")
        if report is not always_answer:
            for case, got in report.failures:
                print(f"  said {got}, should be {case.label}: {case.text}")
    print(f"\nSwitch from zero-shot to few-shot? {'Yes' if worth_switching(zero, few) else 'Not on this evidence'}")


if __name__ == "__main__":
    main()
