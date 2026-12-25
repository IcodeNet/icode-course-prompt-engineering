"""Lesson 1: how a model picks its next word.

Run it with Ollama running: `python main.py "After sunset, the hotel pool looks"`.
"""

import math
import os
import sys

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama

# A small, free model from the Ollama library. Set COURSE_CHAT_MODEL to try another model you have pulled.
MODEL_NAME = os.environ.get("COURSE_CHAT_MODEL", "").strip() or "llama3.2"


def make_model(temperature: float = 0.0, max_tokens: int = 256) -> BaseChatModel:
    """Return a chat model that talks to Ollama on this computer.

    Ollama calls the longest answer allowed `num_predict`, counted in tokens.
    """
    return ChatOllama(model=MODEL_NAME, temperature=temperature, num_predict=max_tokens)


def complete(model: BaseChatModel, prompt: str) -> str:
    """Send `prompt` to the model and return the text of its reply, without spaces around it.

    A blank prompt raises `ValueError("The prompt must not be empty.")` and never reaches the model.
    """
    if not prompt.strip():
        raise ValueError("The prompt must not be empty.")
    return model.invoke(prompt).text.strip()


def softmax(scores: dict[str, float], temperature: float) -> dict[str, float]:
    """Turn a score for each token into a probability for each token.

    Divide each score by the temperature, raise e to that power, then divide by the total so they add up to 1.
    A temperature of 0 gives the highest-scoring token a probability of 1 and every other token 0.
    A negative temperature raises `ValueError("The temperature must not be negative.")`.
    """
    if temperature < 0:
        raise ValueError("The temperature must not be negative.")
    best = max(scores, key=scores.get)
    if temperature == 0:
        return {token: 1.0 if token == best else 0.0 for token in scores}
    # Subtracting the highest score first keeps the powers small. It does not change the result.
    powers = {token: math.exp((score - scores[best]) / temperature) for token, score in scores.items()}
    total = sum(powers.values())
    return {token: power / total for token, power in powers.items()}


def keep_top_k(probabilities: dict[str, float], k: int) -> dict[str, float]:
    """Keep the `k` most likely tokens, and rescale them so they add up to 1."""
    kept = sorted(probabilities.items(), key=lambda item: item[1], reverse=True)[:k]
    total = sum(probability for _, probability in kept)
    return {token: probability / total for token, probability in kept}


def keep_top_p(probabilities: dict[str, float], p: float) -> dict[str, float]:
    """Keep the smallest group of most likely tokens whose total reaches `p`, and rescale them to add up to 1."""
    kept: dict[str, float] = {}
    for token, probability in sorted(probabilities.items(), key=lambda item: item[1], reverse=True):
        kept[token] = probability
        if sum(kept.values()) >= p:
            break
    total = sum(kept.values())
    return {token: probability / total for token, probability in kept.items()}


def main() -> None:
    prompt = " ".join(sys.argv[1:]) or "Finish this sentence in at most 12 words: After sunset, the hotel pool looks"
    for temperature in (0.0, 0.0, 1.2, 1.2):
        print(f"temperature {temperature}: {complete(make_model(temperature, max_tokens=60), prompt)}\n")


if __name__ == "__main__":
    main()
