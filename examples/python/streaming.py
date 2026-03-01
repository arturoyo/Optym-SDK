"""Streaming example with OPTYM."""

from optym import Optym

client = Optym(api_key="opty_live_your_key_here")

print("Streaming response:\n")

stream = client.chat.completions.create(
    model="opty-balanced",
    messages=[{"role": "user", "content": "Write a short poem about AI optimization"}],
    stream=True,
)

for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)

print()
