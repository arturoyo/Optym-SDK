/**
 * Basic OPTYM usage — drop-in replacement for OpenAI.
 *
 * Run: npx tsx basic.ts
 */

import Optym from "optym";

const client = new Optym({ apiKey: "opty_live_your_key_here" });

async function main() {
  const response = await client.chat.completions.create({
    model: "opty-balanced",
    messages: [
      { role: "system", content: "You are a helpful assistant." },
      { role: "user", content: "What are the 3 laws of thermodynamics? Be concise." },
    ],
    max_tokens: 256,
  });

  console.log(response.choices[0].message.content);
}

main();
