WAKE_WORDS = ["hey Misaki", "hey missaki", "hey missus", "hello saki", "hello missaki", "hello missus" "hello saki", "hello Misaki", "Misaki", "saki", "missaki", "missus", "micchan", "Sakki", "Sake", "Misako", "hello" ]
COMMAND_WORDS=["ss","screenshot", "screen shot", "take screenshot", "photo", "picture", "take picture", "take photo"]

def wake_word_detected(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in WAKE_WORDS)

def command_word_detected(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in COMMAND_WORDS)