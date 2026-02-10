from ears.mic import listen_until_silence
from ears.mic_small import record_chunk
from brain.tts.motorCortex import text_to_sound
from brain.cerebrum import ThinkingBrain
from brain.stt.auditoryCortex  import *

WAKE_WORDS = ["hey buddy", "hey friend", "hello buddy", "hello"]

def wake_word_detected(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in WAKE_WORDS)

print("🎧 Assistant ready. Say 'Hey Buddy'...")


while True:
    audio_bytes = record_chunk()
    text = sound_to_text(audio_bytes)

    if not text:
        continue

    print("Heard:", text)

    if wake_word_detected(text):
        print("🎤 Listening...") 
        # Listen for command
        command_audio = listen_until_silence()
        command_text = sound_to_text(command_audio)
        if not command_text:
            print("No command detected")
            continue

        print("Command:", command_text)

        reply = ThinkingBrain(command_text)
        print("Bot:", reply)

        text_to_sound(reply)
