"""Tests for lesson 1. They use a fake model, so they need no Ollama."""

import pytest
from course_support.fakes import scripted
from langchain_ollama import ChatOllama

from main import complete, keep_top_k, keep_top_p, make_model, softmax

SCORES = {"warm": 2.0, "calm": 1.0, "purple": -1.0}


def test_make_model_passes_the_settings_to_ollama():
    model = make_model(temperature=0.7, max_tokens=20)
    assert isinstance(model, ChatOllama)
    assert (model.temperature, model.num_predict) == (0.7, 20)


def test_complete_sends_the_prompt_and_returns_clean_text():
    model = scripted("  warm and calm.\n")
    assert complete(model, "After sunset, the pool looks") == "warm and calm."
    assert model.prompts == ["After sunset, the pool looks"]


@pytest.mark.parametrize("blank", ["", "  ", "\n"])
def test_complete_rejects_a_blank_prompt_without_calling_the_model(blank):
    model = scripted("unused")
    with pytest.raises(ValueError, match="The prompt must not be empty."):
        complete(model, blank)
    assert model.calls == []


def test_softmax_at_temperature_one_matches_the_worked_example():
    result = softmax(SCORES, 1.0)
    assert result == pytest.approx({"warm": 0.705, "calm": 0.259, "purple": 0.035}, abs=0.001)
    assert sum(result.values()) == pytest.approx(1)


def test_a_low_temperature_sharpens_and_a_high_one_flattens():
    assert softmax(SCORES, 0.5)["warm"] > softmax(SCORES, 1.0)["warm"] > softmax(SCORES, 2.0)["warm"]
    assert softmax(SCORES, 2.0)["purple"] > softmax(SCORES, 1.0)["purple"]


def test_temperature_zero_always_picks_the_highest_score():
    assert softmax(SCORES, 0) == {"warm": 1.0, "calm": 0.0, "purple": 0.0}


def test_softmax_copes_with_large_scores():
    assert softmax({"a": 1000.0, "b": 999.0}, 1.0)["a"] == pytest.approx(0.731, abs=0.001)


def test_softmax_rejects_a_negative_temperature():
    with pytest.raises(ValueError, match="The temperature must not be negative."):
        softmax(SCORES, -1)


PROBABILITIES = {"purple": 0.05, "warm": 0.5, "blue": 0.15, "calm": 0.3}


def test_top_k_keeps_the_k_most_likely_tokens_and_rescales():
    assert keep_top_k(PROBABILITIES, 2) == pytest.approx({"warm": 0.625, "calm": 0.375})


def test_top_k_of_one_leaves_no_choice():
    assert keep_top_k(PROBABILITIES, 1) == {"warm": 1.0}


def test_top_p_keeps_the_smallest_group_that_reaches_p():
    assert keep_top_p(PROBABILITIES, 0.75) == pytest.approx({"warm": 0.625, "calm": 0.375})


def test_top_p_always_keeps_at_least_one_token():
    assert keep_top_p(PROBABILITIES, 0.1) == {"warm": 1.0}
