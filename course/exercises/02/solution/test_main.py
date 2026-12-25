"""Tests for lesson 2. They use a fake model, so they need no Ollama."""

import pytest
from course_support.fakes import scripted

from main import LABELS, build_prompt, classify, parse_label


def test_the_prompt_has_the_task_the_options_the_format_and_the_input_in_order():
    assert build_prompt("  Great pool. ", ["good", "bad"]) == (
        "Classify the hotel review.\n\n"
        "Choose exactly one label: good, bad.\n\n"
        "Reply with the label only.\n\n"
        "Review: Great pool."
    )


@pytest.mark.parametrize("reply", ["negative", "Negative.", "  NEGATIVE\n", "Label: negative", "**Negative**"])
def test_parse_label_accepts_the_ways_a_model_writes_a_label(reply):
    assert parse_label(reply, LABELS) == "negative"


def test_parse_label_returns_none_when_no_label_is_named():
    assert parse_label("I cannot tell.", LABELS) is None


def test_parse_label_returns_none_when_two_labels_are_named():
    assert parse_label("It is positive, not negative.", LABELS) is None


def test_parse_label_matches_whole_words_only():
    assert parse_label("unmixed", LABELS) is None


def test_classify_sends_the_prompt_and_returns_the_label():
    model = scripted("Mixed.")
    assert classify(model, "Nice pool, thin walls.") == "mixed"
    assert model.prompts == [build_prompt("Nice pool, thin walls.", LABELS)]


def test_classify_returns_none_for_an_unusable_reply():
    assert classify(scripted("Thank you for sharing!"), "Nice pool.") is None
