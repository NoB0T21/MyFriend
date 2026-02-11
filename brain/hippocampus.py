import re
import ollama
import json

SYSTEM_PROMPT = ("""
You are Mikasa, Aryan's best friend.

Extract personal long-term information that should be remembered.

Store:
- name
- preferences
- hobbies
- skills
- goals
- relationships
- important life facts

Ignore:
- temporary moods
- one-time events
- casual small talk

Return ONLY JSON list.

Example:
Input: "I like football"
Output: ["User likes playing football"]

Return [] if nothing important.
"""
)

def selectInfo(text):
    stream = ollama.chat(
        model="gemma3:1b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ],
        options={
            "temperature": 0,
            "num_predict": 80
        }
    )

    content = stream['message']['content']
    match = re.search(r"\[[\s\S]*?\]", content)

    if not match:
        return []

    try:
        return json.loads(match.group())
    except:
        return []
