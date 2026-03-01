/**
 * Streaming example with OPTYM.
 *
 * Run: npx tsx streaming.ts
 */

import Optym from "optym";

const client = new Optym({ apiKey: "opty_live_your_key_here" });

async function main() {
  console.log("Streaming response:\n");

  const stream = await client.chat.completions.create({
    model: "opty-balanced",
    messages: [{ role: "user", content: "Write a short poem about AI optimization" }],
    stream: true,
  });

  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }

  console.log();
}

main();
