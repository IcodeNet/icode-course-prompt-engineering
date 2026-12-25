"""Tests of the fake chat model that every lesson's tests rely on."""

import pytest
from course_support.fakes import scripted


def test_replies_come_back_in_order_and_calls_are_recorded():
    model = scripted("one", "two")
    assert model.invoke("first").text == "one"
    assert model.invoke("second").text == "two"
    assert model.prompts == ["first", "second"]


def test_an_unplanned_call_fails():
    model = scripted("only")
    model.invoke("first")
    with pytest.raises(AssertionError, match="1 replies but was called 2 times"):
        model.invoke("second")
