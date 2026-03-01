# OPTYM Python SDK

Drop-in replacement for the OpenAI Python SDK with 4-layer LLM optimization.

## Install

```bash
pip install optym
```

## Usage

```python
from optym import Optym

client = Optym(api_key="opty_live_...")

# Same API as OpenAI
response = client.chat.completions.create(
    model="opty-balanced",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

### Streaming

```python
stream = client.chat.completions.create(
    model="opty-balanced",
    messages=[{"role": "user", "content": "Write a haiku"}],
    stream=True,
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
```

### Async

```python
from optym import AsyncOptym

client = AsyncOptym(api_key="opty_live_...")

response = await client.chat.completions.create(
    model="opty-aggressive",
    messages=[{"role": "user", "content": "Hello!"}],
)
```

### Models

- `opty-conservative` — favors quality
- `opty-balanced` — best cost/quality tradeoff (recommended)
- `opty-aggressive` — maximum savings

## Environment Variable

```bash
export OPENAI_API_KEY="opty_live_..."
```

The SDK reads `OPENAI_API_KEY` by default (inherited from the OpenAI SDK).

## Links

- [Dashboard](https://optym.pro)
- [Full documentation](https://github.com/arturoyo/Optym-SDK)
