"""Async OPTYM usage."""

import asyncio
from optym import AsyncOptym

client = AsyncOptym(api_key="opty_live_your_key_here")


async def main():
    # Run multiple requests concurrently
    prompts = [
        "What is Python?",
        "What is JavaScript?",
        "What is Rust?",
    ]

    tasks = [
        client.chat.completions.create(
            model="opty-aggressive",  # Maximum savings
            messages=[{"role": "user", "content": p}],
            max_tokens=100,
        )
        for p in prompts
    ]

    responses = await asyncio.gather(*tasks)

    for prompt, response in zip(prompts, responses):
        print(f"Q: {prompt}")
        print(f"A: {response.choices[0].message.content[:100]}...")
        print()


asyncio.run(main())
