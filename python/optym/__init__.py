"""OPTYM SDK — Drop-in OpenAI replacement with 4-layer LLM optimization."""

from openai import OpenAI, AsyncOpenAI

__version__ = "0.1.0"
__all__ = ["Optym", "AsyncOptym"]

OPTYM_BASE_URL = "https://api.optym.pro/v1"


class Optym(OpenAI):
    """Synchronous OPTYM client.

    Drop-in replacement for OpenAI. All OpenAI SDK features work —
    completions, streaming, function calling, etc.

    Usage:
        from optym import Optym

        client = Optym(api_key="opty_live_...")
        response = client.chat.completions.create(
            model="opty-balanced",
            messages=[{"role": "user", "content": "Hello!"}],
        )
    """

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        **kwargs,
    ):
        super().__init__(
            api_key=api_key,
            base_url=base_url or OPTYM_BASE_URL,
            **kwargs,
        )


class AsyncOptym(AsyncOpenAI):
    """Async OPTYM client.

    Drop-in replacement for AsyncOpenAI.

    Usage:
        from optym import AsyncOptym

        client = AsyncOptym(api_key="opty_live_...")
        response = await client.chat.completions.create(
            model="opty-balanced",
            messages=[{"role": "user", "content": "Hello!"}],
        )
    """

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        **kwargs,
    ):
        super().__init__(
            api_key=api_key,
            base_url=base_url or OPTYM_BASE_URL,
            **kwargs,
        )
