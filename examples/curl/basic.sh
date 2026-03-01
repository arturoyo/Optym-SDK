#!/bin/bash
# Basic OPTYM usage with cURL
# Replace opty_live_your_key_here with your actual API key

# Simple completion
curl -s -X POST https://api.optym.pro/v1/chat/completions \
  -H "Authorization: Bearer opty_live_your_key_here" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "opty-balanced",
    "messages": [
      {"role": "user", "content": "What is OPTYM?"}
    ],
    "max_tokens": 256
  }' | python3 -m json.tool

echo ""
echo "---"
echo ""

# Streaming
echo "Streaming response:"
curl -s -N -X POST https://api.optym.pro/v1/chat/completions \
  -H "Authorization: Bearer opty_live_your_key_here" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "opty-aggressive",
    "messages": [
      {"role": "user", "content": "Write a haiku about cost optimization"}
    ],
    "stream": true
  }'
