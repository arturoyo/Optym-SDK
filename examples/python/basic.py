"""Basic OPTYM usage — drop-in replacement for OpenAI."""

from optym import Optym

client = Optym(api_key="opty_live_your_key_here")

# Simple completion
response = client.chat.completions.create(
    model="opty-balanced",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What are the 3 laws of thermodynamics? Be concise."},
    ],
    max_tokens=256,
)

print(response.choices[0].message.content)
print()

# OPTYM metadata (cost savings, tier used, etc.)
if hasattr(response, "opty_metadata"):
    meta = response.opty_metadata
    print(f"Tier: {meta.get('tier')}")
    print(f"Cost: ${meta.get('actual_cost_usd', 0):.6f}")
    print(f"Savings: ${meta.get('estimated_cost_usd', 0) - meta.get('actual_cost_usd', 0):.6f}")
