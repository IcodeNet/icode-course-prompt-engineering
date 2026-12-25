"""Tests for lesson 5. They use a fake model, so they need no Ollama."""

import pytest
from course_support.fakes import scripted

from main import PROMPT, Vote, chance_of_majority, majority_vote, sample_answers


def test_sample_answers_asks_the_same_question_each_time():
    model = scripted("a\nAnswer: 15", "b\nAnswer: 17", "no answer line")
    assert sample_answers(model, "How many?", 3) == [15, 17, None]
    assert model.prompts == [PROMPT.format(question="How many?")] * 3


def test_the_most_common_answer_wins():
    vote = majority_vote([15, 17, 15, 12, 15])
    assert vote == Vote(answer=15, votes=3, asked=5)
    assert vote.agreement == pytest.approx(0.6)


def test_unreadable_replies_never_win_but_lower_the_agreement():
    vote = majority_vote([None, None, None, 15, 15])
    assert vote == Vote(answer=15, votes=2, asked=5)
    assert vote.agreement == pytest.approx(0.4)


def test_a_tie_has_no_winner():
    assert majority_vote([15, 17, 15, 17]) == Vote(answer=None, votes=2, asked=4)


def test_a_tie_for_second_place_does_not_matter():
    assert majority_vote([15, 15, 17, 12]).answer == 15


def test_no_readable_answers_and_no_answers_at_all():
    assert majority_vote([None, None]) == Vote(None, 0, 2)
    assert majority_vote([]).agreement == 0


def test_five_replies_beat_one_when_each_is_usually_right():
    assert chance_of_majority(0.6, 1) == pytest.approx(0.6)
    assert chance_of_majority(0.6, 5) == pytest.approx(0.683, abs=0.001)
    assert chance_of_majority(0.6, 15) > chance_of_majority(0.6, 5)


def test_voting_makes_things_worse_when_each_is_usually_wrong():
    assert chance_of_majority(0.4, 5) == pytest.approx(0.317, abs=0.001)
