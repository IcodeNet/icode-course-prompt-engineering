"""Tests for lesson 6. They use a fake model, so they need no Ollama."""

import pytest
from course_support.fakes import scripted
from langchain_core.runnables import RunnableSequence

from main import build_chain, missing_values, run_all, tidy

TEMPLATE = "Say {greeting} to {name}."


def test_missing_values_lists_what_is_not_filled():
    assert missing_values(TEMPLATE, {}) == ["greeting", "name"]
    assert missing_values(TEMPLATE, {"name": "Eleni"}) == ["greeting"]
    assert missing_values(TEMPLATE, {"name": "Eleni", "greeting": "hello", "extra": 1}) == []


def test_doubled_braces_are_text_and_not_a_variable():
    assert missing_values('Reply as {{"name": "..."}} for {name}.', {}) == ["name"]


@pytest.mark.parametrize("raw", ['"Dive in."', "  Dive in.\n", "“Dive in.”", '\n"Dive in." '])
def test_tidy_removes_the_wrapping(raw):
    assert tidy(raw) == "Dive in."


def test_tidy_keeps_quotation_marks_inside_the_text():
    assert tidy('Ask for the "sunrise swim" today.') == 'Ask for the "sunrise swim" today.'


def test_the_chain_fills_the_template_calls_the_model_and_tidies_the_text():
    model = scripted(' "Hello, Eleni!" ')
    chain = build_chain(model, TEMPLATE)
    assert isinstance(chain, RunnableSequence)
    assert chain.invoke({"greeting": "hello", "name": "Eleni"}) == "Hello, Eleni!"
    assert model.prompts == ["Say hello to Eleni."]


def test_a_missing_value_fails_before_the_model_is_called():
    model = scripted("unused")
    with pytest.raises(KeyError, match="greeting"):
        build_chain(model, TEMPLATE).invoke({"name": "Eleni"})
    assert model.calls == []


def test_run_all_keeps_the_order_of_the_rows():
    model = scripted("one", "two", "three")
    rows = [{"greeting": "hi", "name": name} for name in ("Ana", "Ben", "Chloe")]
    assert run_all(build_chain(model, TEMPLATE), rows) == ["one", "two", "three"]
    assert model.prompts == ["Say hi to Ana.", "Say hi to Ben.", "Say hi to Chloe."]
