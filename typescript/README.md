# OPTYM TypeScript/Node.js SDK

Drop-in replacement for the OpenAI Node.js SDK with 4-layer LLM optimization.

## Install

```bash
npm install optym
```

## Usage

```typescript
import Optym from "optym";

const client = new Optym({ apiKey: "opty_live_..." });

const response = await client.chat.completions.create({
  model: "opty-balanced",
  messages: [{ role: "user", content: "Hello!" }],
});
console.log(response.choices[0].message.content);
```

### Streaming

```typescript
const stream = await client.chat.completions.create({
  model: "opty-balanced",
  messages: [{ role: "user", content: "Write a haiku" }],
  stream: true,
});
for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content || "");
}
```

### Models

- `opty-conservative` — favors quality
- `opty-balanced` — best cost/quality tradeoff (recommended)
- `opty-aggressive` — maximum savings

### Environment Variable

```bash
export OPENAI_API_KEY="opty_live_..."
```

The SDK reads `OPENAI_API_KEY` by default (inherited from the OpenAI SDK).

## Links

- [Dashboard](https://optym.pro)
- [Full documentation](https://github.com/arturoyo/Optym-SDK)
