"""A scripted fake chat model for tests.

A real model's answers can change from run to run, and it needs a running server. A test needs the opposite: the same
answer every time, with no network. `scripted("one", "two")` returns a model that gives those replies in order and
records everything it was sent in `calls`.
"""

from __future__ import annotations

from typing import Any

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from pydantic import Field


class ScriptedChatModel(BaseChatModel):
    """A chat model that replays `replies` in order and keeps the messages of each call in `calls`."""

    replies: list[str] = Field(default_factory=list)
    calls: list[list[BaseMessage]] = Field(default_factory=list)

    @property
    def _llm_type(self) -> str:
        return "scripted-chat-model"

    @property
    def prompts(self) -> list[str]:
        """The text of the last message of each call: the prompt, when a call sends one message."""
        return [str(messages[-1].content) for messages in self.calls]

    def _generate(self, messages: list[BaseMessage], stop: Any = None, run_manager: Any = None, **kwargs: Any) -> ChatResult:
        index = len(self.calls)
        if index >= len(self.replies):
            raise AssertionError(f"The fake model has {len(self.replies)} replies but was called {index + 1} times.")
        self.calls.append(list(messages))
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=self.replies[index]))])


def scripted(*replies: str) -> ScriptedChatModel:
    """Return a fake model that answers with `replies`, in order."""
    return ScriptedChatModel(replies=list(replies))
