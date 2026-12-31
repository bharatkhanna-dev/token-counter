"""Token counting helpers backed by tiktoken."""

import tiktoken
from typing import Optional


def count_tokens(text: str, model: Optional[str] = None) -> int:
    """Count text tokens for a tiktoken model or encoding.

    If ``model`` is omitted, use ``cl100k_base``. Supply a model name such
    as ``gpt-4o`` or an encoding such as ``o200k_base``. This counts text
    only; chat framing, tools, images, and provider-specific details can add
    tokens. Non-OpenAI model tokenizers are not inferred.

    Raises:
        TypeError: If ``text`` is not a string.
        ValueError: If the model or encoding is unknown to tiktoken.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    if model is None:
        encoding = tiktoken.get_encoding("cl100k_base")
    else:
        try:
            encoding = tiktoken.encoding_for_model(model)
        except KeyError:
            try:
                encoding = tiktoken.get_encoding(model)
            except ValueError as exc:
                raise ValueError(f"Unknown model or encoding: {model}") from exc

    return len(encoding.encode(text))


def count_tokens_by_model(text: str, model: str) -> int:
    """Count text tokens for a model recognized by tiktoken."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError as exc:
        raise ValueError(f"Unknown model for tiktoken: {model}") from exc
    return len(encoding.encode(text))