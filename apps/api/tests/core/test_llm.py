"""The OpenAI settings and the model builder. No real API call is made."""

from collections.abc import Callable

from app.core.config import Settings
from app.core.llm import build_model


def test_api_key_is_empty_by_default(make_settings: Callable[..., Settings]) -> None:
    assert make_settings().openai_api_key.get_secret_value() == ""


def test_api_key_is_hidden_when_printed(make_settings: Callable[..., Settings]) -> None:
    settings = make_settings(openai_api_key="not-a-real-key")
    assert "not-a-real-key" not in repr(settings)
    assert "not-a-real-key" not in str(settings.openai_api_key)


def test_build_model_uses_model_name_from_settings(
    make_settings: Callable[..., Settings],
) -> None:
    settings = make_settings(openai_api_key="not-a-real-key", openai_model="test-model-name")
    assert build_model(settings).model_name == "test-model-name"
