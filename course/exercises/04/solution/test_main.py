"""Tests for lesson 4. They use a fake model, so they need no Ollama."""

import pytest
from course_support.fakes import scripted

from main import Solution, extract_answer, solve, step_by_step_prompt


def test_the_prompt_asks_for_the_working_before_the_answer():
    assert step_by_step_prompt(" What is 2 + 3? ") == (
        "What is 2 + 3?\n\n"
        "Work through the problem step by step, one short step per line.\n"
        "Then finish with one line in this form:\n"
        "Answer: <number>"
    )


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("Answer: 15", 15),
        ("answer: 15 rooms", 15),
        ("**Answer:** 15", 15),
        ("**Answer: 15**", 15),
        ("Answer: £1,250.50", 1250.5),
        ("Answer: -3", -3),
        ("  Answer: 15.", 15),
    ],
)
def test_extract_answer_accepts_the_ways_a_model_writes_a_number(line, expected):
    assert extract_answer(f"48 x 3/4 = 36\n{line}") == expected


def test_extract_answer_ignores_numbers_in_the_working():
    assert extract_answer("36 rooms are booked.\nSo 17 are free.") is None


def test_extract_answer_uses_the_last_answer_line():
    assert extract_answer("Answer: 17\nWait, 2 are being painted.\nAnswer: 15") == 15


def test_extract_answer_returns_none_when_the_line_has_no_number():
    assert extract_answer("Answer: it depends") is None


@pytest.mark.parametrize("line", ["Answer: 48 - 33 = 15", "Answer: 3/4"])
def test_extract_answer_returns_none_when_the_line_has_more_than_one_number(line):
    assert extract_answer(line) is None


def test_solve_keeps_the_working_and_the_answer():
    model = scripted("36 booked, 31 after 5 cancel.\nAnswer: 15")
    assert solve(model, "How many?") == Solution("36 booked, 31 after 5 cancel.\nAnswer: 15", 15)
    assert model.prompts == ["How many?"]


def test_solve_reports_a_missing_answer_as_none():
    assert solve(scripted("I am not sure."), "How many?").answer is None
