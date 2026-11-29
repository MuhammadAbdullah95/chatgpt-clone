"""The only place that builds the OpenAI model."""

from pydantic_ai import ModelSettings
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

from app.core.config import Settings


def build_model(settings: Settings) -> OpenAIChatModel:
    """Build the chat model from settings. Nothing else creates the client."""
    provider = OpenAIProvider(api_key=settings.openai_api_key.get_secret_value())
    return OpenAIChatModel(
        settings.openai_model,
        provider=provider,
        settings=ModelSettings(
            max_tokens=settings.max_output_tokens,
            timeout=settings.llm_timeout_seconds,
        ),
    )
