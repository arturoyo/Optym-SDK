# OPTYM SDK

Official SDKs for the [OPTYM](https://optym.pro) LLM optimization platform.

OPTYM is a drop-in replacement for OpenAI that automatically caches, compresses, routes, and calibrates your LLM requests — reducing costs by up to 99% with zero code changes.

## Quick Start

### Python

```bash
pip install optym
```

```python
from optym import Optym

client = Optym(api_key="opty_live_...")

response = client.chat.completions.create(
    model="opty-balanced",
    messages=[{"role": "user", "content": "Explain quantum computing in 3 sentences"}],
)
print(response.choices[0].message.content)

# Streaming
stream = client.chat.completions.create(
    model="opty-balanced",
    messages=[{"role": "user", "content": "Write a poem about AI"}],
    stream=True,
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
```

### TypeScript / Node.js

```bash
npm install optym
```

```typescript
import Optym from "optym";

const client = new Optym({ apiKey: "opty_live_..." });

const response = await client.chat.completions.create({
  model: "opty-balanced",
  messages: [{ role: "user", content: "Explain quantum computing in 3 sentences" }],
});
console.log(response.choices[0].message.content);

// Streaming
const stream = await client.chat.completions.create({
  model: "opty-balanced",
  messages: [{ role: "user", content: "Write a poem about AI" }],
  stream: true,
});
for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content || "");
}
```

### cURL

```bash
curl -X POST https://api.optym.pro/v1/chat/completions \
  -H "Authorization: Bearer opty_live_..." \
  -H "Content-Type: application/json" \
  -d '{
    "model": "opty-balanced",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

## How It Works

OPTYM is **100% OpenAI-compatible**. The SDKs are thin wrappers around the official OpenAI SDKs — they just point to `api.optym.pro` instead of `api.openai.com`.

Every request passes through 4 optimization layers:

| Layer | What It Does | Impact |
|-------|-------------|--------|
| **Smart Cache** | Instant response for repeated/similar queries | 20%+ hit rate, $0 cost |
| **SACL Compression** | Removes redundancy while preserving meaning | Up to 60% fewer tokens |
| **Intelligent Routing** | ML selects the cheapest model that won't truncate | 95% accuracy |
| **Auto-Calibration** | Learns your traffic patterns and improves over time | Per-tenant optimization |

## Models

| Model | Profile | Description |
|-------|---------|-------------|
| `opty-conservative` | Conservative | Favors quality — uses premium models more often |
| `opty-balanced` | Balanced | Best cost/quality tradeoff (recommended) |
| `opty-aggressive` | Aggressive | Maximum savings — uses cheapest viable model |

## OPTYM Metadata

Every response includes an `opty_metadata` field with routing details:

```json
{
  "tier": "mid",
  "provider": "deepseek",
  "profile": "balanced",
  "complexity_score": 0.35,
  "estimated_cost_usd": 0.0012,
  "actual_cost_usd": 0.00003,
  "latency_ms": 245,
  "cache_hit": false,
  "auto_escalated": false
}
```

## Authentication

1. Sign up at [optym.pro](https://optym.pro)
2. Go to **API Keys** in the dashboard
3. Create a new key — it starts with `opty_live_` or `opty_test_`
4. Use it in the SDK or as a Bearer token

## Plans

| Plan | Price | Requests/day | Fee |
|------|-------|-------------|-----|
| **Free** | $0 | 100 | 0% |
| **Starter** | $499/mo | 5,000 | 18% of savings |
| **Production** | $999/mo | Unlimited | 15% of savings |
| **Enterprise** | Custom | Unlimited | 12% of savings |

Free tier includes all 4 optimization layers. No credit card required.

## Packages

| Package | Language | Directory |
|---------|----------|-----------|
| [`optym`](./python/) | Python 3.8+ | `python/` |
| [`optym`](./typescript/) | TypeScript / Node.js | `typescript/` |

## Bring Your Own Keys (BYOK)

OPTYM supports BYOK — use your own provider API keys for direct billing. Configure them in the [dashboard settings](https://optym.pro) under **Provider Keys**.

Supported providers: OpenAI, Anthropic, DeepSeek, Google Gemini, xAI Grok, Mistral, Groq, Cohere, Perplexity, Together AI.

## Links

- [Dashboard](https://optym.pro)
- [API Base URL](https://api.optym.pro/v1)
- [Status](https://api.optym.pro/health)

## License

MIT
