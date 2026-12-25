"""Tests for lesson 3. They use a fake model, so they need no Ollama."""

import pytest
from course_support.fakes import scripted

from main import EXAMPLES, Example, balanced, build_messages, classify, labels_of

LABELS = ["fix", "bring", "answer"]


def shape(messages):
    return [(message.type, message.content) for message in messages]


def test_balanced_takes_the_labels_in_turn():
    picked = balanced(EXAMPLES, 2)
    assert [example.label for example in picked] == ["fix", "bring", "answer", "fix", "bring", "answer"]
    assert picked[0] == EXAMPLES[0] and picked[3] == EXAMPLES[1]


def test_balanced_with_zero_gives_no_examples():
    assert balanced(EXAMPLES, 0) == []


def test_balanced_names_a_label_with_too_few_examples():
    examples = [Example("a1", "a"), Example("a2", "a"), Example("b1", "b")]
    with pytest.raises(ValueError, match="Not enough examples for: b"):
        balanced(examples, 2)


def test_with_no_examples_the_conversation_is_zero_shot():
    assert shape(build_messages("Where can I park?", [], LABELS)) == [
        ("system", "Sort each guest message into one queue: fix, bring, answer. Reply with the queue only."),
        ("human", "Where can I park?"),
    ]


def test_each_example_is_a_question_and_the_answer_the_model_should_have_given():
    messages = build_messages("Where can I park?", [Example("Two towels, please.", "bring")], LABELS)
    assert shape(messages)[1:] == [
        ("human", "Two towels, please."),
        ("ai", "bring"),
        ("human", "Where can I park?"),
    ]


def test_the_new_text_comes_last():
    messages = build_messages("Where can I park?", balanced(EXAMPLES, 2), LABELS)
    assert len(messages) == 1 + 6 * 2 + 1
    assert shape(messages)[-1] == ("human", "Where can I park?")


def test_classify_sends_the_examples_and_parses_the_reply():
    model = scripted("Fix.")
    examples = balanced(EXAMPLES, 1)
    assert classify(model, "Should the shower be cold?", examples, labels_of(EXAMPLES)) == "fix"
    assert shape(model.calls[0]) == shape(build_messages("Should the shower be cold?", examples, LABELS))


def test_classify_returns_none_for_an_unusable_reply():
    assert classify(scripted("Let me check."), "Hello", [], LABELS) is None
