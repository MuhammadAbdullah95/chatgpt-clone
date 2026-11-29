"""The chat agent streams a reply. Uses the fake test model, never the real API."""

import pytest
from pydantic_ai import models
from pydantic_ai.models.test import TestModel

from app.features.chat.agent import build_chat_agent

pytestmark = pytest.mark.anyio
models.ALLOW_MODEL_REQUESTS = False  # safety net: block any real model call


async def test_agent_streams_a_reply() -> None:
    agent = build_chat_agent(TestModel())
    chunks: list[str] = []
    async with agent.run_stream("Hi") as result:
        async for text in result.stream_text():
            chunks.append(text)
    assert chunks
    assert chunks[-1]
