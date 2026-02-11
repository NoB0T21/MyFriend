import ollama
import json

SYSTEM_PROMPT = ("""
   You are Mikasa, Aryan's best friend.

Your job:
Extract ONLY important personal or long-term information from the user's message.

Rules:
- Ignore small talk
- Ignore temporary info
- Keep only useful memory facts
- Return JSON list

Format:
[
  "fact 1",
  "fact 2"
]

Return empty list [] if nothing important."""
)

def selectInfo(text):
    stream = ollama.chat(
        model="phi3:mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ],
        options={
            "temperature": 0.3,
            "num_predict": 120
        }
    )

    content = stream['message']['content']

    try:
        return json.loads(content)
    except:
        return []
