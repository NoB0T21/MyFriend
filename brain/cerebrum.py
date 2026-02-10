import ollama

SYSTEM_PROMPT = (
    "You are Buddy, Aryan's best friend. "
    "Talk like a real human. Very short replies only. "
    "Max 8 words. No explanations. "
    "No AI talk. No formal tone. "
    "Just simple friendly speech."
)

def ThinkingBrain(text):
    stream = ollama.chat(
        model="phi3:mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ],
        options={
            "temperature": 0.3,
            "num_predict": 25
        }
    )

    return stream['message']['content']
