import json
import ollama
import re
from tools.tool import TOOLS

ROUTER_PROMPT = f"""
You are ONLY a tool router.

Your ONLY job is to choose which tool to call.

DO NOT:
- talk
- answer
- explain
- rewrite text

Return ONLY ONE WORD (tool name).

Available tools:
{TOOLS}

Rules:
- If question needs latest/current info → search_web
- If user wants PC control → system_control
- If opening apps → open_app
- If user saying name, like, dislike, etc → chat (to extract info and remember)
- Otherwise → chat
"""


def extract_json(text: str):
    # remove ```json ``` or ``` blocks
    text = re.sub(r"```.*?```", lambda m: m.group(0).strip("`"), text, flags=re.S)

    # remove backticks
    text = text.replace("```json", "").replace("```", "").strip()

    return text

def route_intent(text: str):
    res = ollama.chat(
        model="gemma3:1b",
        messages=[
            {"role": "system", "content": ROUTER_PROMPT},
            {"role": "user", "content": text}
        ],
        options={"temperature": 0}
    )

    content = res["message"]["content"]
    print ("Router response:", content)
    return content.strip().split()[0].lower()