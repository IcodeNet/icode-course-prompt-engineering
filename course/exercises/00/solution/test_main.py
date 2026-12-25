"""Tests for the first step. They need no model and no Ollama."""

import pytest

from main import LIMIT, PIECES, Piece, build_context, choose_pieces, estimate_tokens

RULES = Piece("Rules", "r" * 40, required=True)  # 10 tokens
BIG = Piece("Big", "b" * 80)  # 20 tokens
SMALL = Piece("Small", "s" * 20)  # 5 tokens
LAST = Piece("Last", "l" * 20)  # 5 tokens


def names(pieces):
    return [piece.name for piece in pieces]


def test_everything_is_kept_when_it_fits():
    assert choose_pieces([RULES, BIG, SMALL], 35) == [RULES, BIG, SMALL]


def test_optional_pieces_are_added_in_the_order_given_until_the_limit():
    assert names(choose_pieces([RULES, SMALL, LAST, BIG], 20)) == ["Rules", "Small", "Last"]


def test_a_piece_that_is_too_big_is_skipped_and_a_smaller_one_can_still_fit():
    assert names(choose_pieces([RULES, BIG, SMALL], 15)) == ["Rules", "Small"]


def test_a_required_piece_is_kept_even_when_it_comes_last():
    assert names(choose_pieces([SMALL, LAST, RULES], 15)) == ["Small", "Rules"]


def test_required_pieces_over_the_limit_raise_an_error():
    with pytest.raises(ValueError, match="The required pieces need 10 tokens, but the limit is 9."):
        choose_pieces([RULES, SMALL], 9)


def test_build_context_puts_each_piece_under_its_heading():
    pieces = [Piece("Rules", "Be brief.", required=True), Piece("Pool", "Open until 20:00.")]
    assert build_context(pieces, 50) == "## Rules\nBe brief.\n\n## Pool\nOpen until 20:00."


def test_build_context_leaves_out_what_does_not_fit():
    assert "Big" not in build_context([RULES, BIG], 10)


def test_the_hotel_context_answers_the_question_and_stays_within_the_limit():
    chosen = choose_pieces(PIECES, LIMIT)
    assert names(chosen) == ["Rules", "Breakfast", "Pool"]
    assert sum(estimate_tokens(piece.text) for piece in chosen) <= LIMIT
    assert "10:45" in build_context(PIECES, LIMIT)
