"""Tests for lesson 9. They use a fake model, so they need no Ollama."""

from collections import Counter

import pytest
from course_support.fakes import scripted

from main import (
    EXAMPLES,
    Case,
    Report,
    evaluate,
    leaked,
    load_cases,
    prompt_strategy,
    score_by_label,
    worth_switching,
)

CASES = [Case("no heating", "fix"), Case("a towel, please", "bring"), Case("lamp broken", "fix"), Case("where?", "answer")]


def test_the_cases_are_balanced_and_none_is_an_example():
    cases = load_cases()
    assert Counter(case.label for case in cases) == {"fix": 4, "bring": 4, "answer": 4}
    assert leaked(cases, EXAMPLES) == []


def test_leaked_ignores_capital_letters_and_spaces():
    assert leaked(CASES, [(" Where? ", "answer"), ("other", "fix")]) == ["where?"]


def test_evaluate_records_each_wrong_case_with_what_was_said():
    answers = {"no heating": "fix", "a towel, please": "answer", "lamp broken": None, "where?": "answer"}
    report = evaluate("test", answers.get, CASES)
    assert report == Report("test", 4, [(CASES[1], "answer"), (CASES[2], None)])
    assert report.score == 0.5


def test_evaluate_runs_the_strategy_once_for_each_case():
    seen = []
    evaluate("test", lambda text: seen.append(text), CASES)
    assert seen == [case.text for case in CASES]


def test_evaluate_refuses_an_empty_set():
    with pytest.raises(ValueError, match="There are no cases to measure."):
        evaluate("test", lambda text: "fix", [])


def test_score_by_label_shows_what_an_average_hides():
    report = evaluate("always fix", lambda text: "fix", CASES)
    assert report.score == 0.5
    assert score_by_label(report, CASES) == {"fix": 1.0, "bring": 0.0, "answer": 0.0}


def reports(current_wrong, candidate_wrong, total=12):
    wrong = (Case("x", "fix"), "bring")
    return Report("current", total, [wrong] * current_wrong), Report("candidate", total, [wrong] * candidate_wrong)


def test_one_more_right_answer_is_not_enough_to_switch():
    assert worth_switching(*reports(5, 4)) is False
    assert worth_switching(*reports(5, 3)) is True
    assert worth_switching(*reports(3, 5)) is False


def test_the_margin_can_be_changed():
    assert worth_switching(*reports(5, 4), min_extra_right=1) is True


def test_reports_on_different_cases_cannot_be_compared():
    current, _ = reports(5, 3, total=12)
    _, candidate = reports(5, 3, total=10)
    with pytest.raises(ValueError, match="Compare reports on the same cases."):
        worth_switching(current, candidate)


def test_prompt_strategies_work_with_evaluate():
    model = scripted("Fix.", "bring", "I am not sure", "answer")
    report = evaluate("few-shot", prompt_strategy(model, EXAMPLES), CASES)
    assert report.failures == [(CASES[2], None)]
    assert len(model.calls[0]) == 1 + 2 * len(EXAMPLES) + 1
