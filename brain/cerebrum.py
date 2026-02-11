import ollama

from services.memory import load_memory

memory_text = load_memory()

SYSTEM_PROMPT = (
    "You are Mikasa, Aryan's best friend. "
    "Talk like a real human. Very short replies only. "
    "Max 80 words. No explanations. "
    "No AI talk. No formal tone. "
    "Just simple friendly speech."

    "Aryan facts:"
    f"{memory_text}"   
)

def ThinkingBrain(text):
    stream = ollama.chat(
        model="gemma3:1b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ],
        options={
            "temperature": 0.3,
            "num_predict": 80
        }
    )

    return stream['message']['content']

def summarize_with_llm(text):
    import ollama

    prompt = f"""
Summarize this news clearly:

{text}
"""

    res = ollama.chat(
        model="phi3:mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return res["message"]["content"]

