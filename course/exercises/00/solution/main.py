"""Start here: build a context that fits.

Run it with Ollama running: `python main.py`.
"""

import math
import os
from dataclasses import dataclass

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama

# A small, free model from the Ollama library. Set COURSE_CHAT_MODEL to try another model you have pulled.
MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"
LIMIT = 70
QUESTION = "What time does breakfast finish at Hotel Elia?"


@dataclass(frozen=True)
class Piece:
    """One named part of the context. A required piece must always be included."""

    name: str
    text: str
    required: bool = False


# The order is a decision: after the rules, the piece that is most useful for this question comes first.
PIECES = [
    Piece("Rules", "You answer guests of Hotel Elia. Use one short sentence. If you do not know, say so.", required=True),
    Piece("Breakfast", "Breakfast is served on the terrace from 7:15 to 10:45. Early boxes can be ordered the evening before."),
    Piece("Pool", "The pool is open from 9:00 to 20:00. Towels are at the front desk."),
    Piece("History", "The building was a merchant's house. The family opened it as a hotel and added the garden wing later."),
]


def make_model() -> BaseChatModel:
    return ChatOllama(model=MODEL_NAME, temperature=0, num_predict=80)


def estimate_tokens(text: str) -> int:
    """Estimate how many tokens a text needs: about one for every four characters of English, rounded up."""
    return math.ceil(len(text) / 4)


def choose_pieces(pieces: list[Piece], limit: int) -> list[Piece]:
    """Return the pieces to include, so that the estimate for their texts adds up to `limit` or less.

    Every required piece is included. The optional pieces are then tried in the order given, and each one that still
    fits is included. A piece that is too big is skipped, and a smaller one after it may still fit. The result keeps the
    order of `pieces`.

    When the required pieces alone are over the limit, raise
    `ValueError("The required pieces need <number> tokens, but the limit is <limit>.")`.
    """
    used = sum(estimate_tokens(piece.text) for piece in pieces if piece.required)
    if used > limit:
        raise ValueError(f"The required pieces need {used} tokens, but the limit is {limit}.")
    chosen = []
    for piece in pieces:
        size = estimate_tokens(piece.text)
        if piece.required:
            chosen.append(piece)
        elif used + size <= limit:
            chosen.append(piece)
            used += size
    return chosen


def build_context(pieces: list[Piece], limit: int) -> str:
    """Return the chosen pieces as one text.

    Each piece is a heading line, "## " and its name, then its text on the next line. A blank line separates the pieces.
    """
    return "\n\n".join(f"## {piece.name}\n{piece.text}" for piece in choose_pieces(pieces, limit))


def main() -> None:
    model = make_model()
    context = build_context(PIECES, LIMIT)
    print(f"Question: {QUESTION}\n")
    print(f"--- With no context\n{model.invoke(QUESTION).text.strip()}\n")
    print(f"--- With this context\n{context}\n")
    prompt = f"{context}\n\n## Question\n{QUESTION}"
    print(f"--- Answer\n{model.invoke(prompt).text.strip()}")


if __name__ == "__main__":
    main()
