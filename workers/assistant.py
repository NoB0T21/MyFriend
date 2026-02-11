import time
from multiprocessing import  Queue

from brain.prefrontalCortex import route_intent
from controller import command_listener
from ears.mic import listen_until_silence
from ears.mic_small import record_chunk
from brain.stt.auditoryCortex import sound_to_text
from brain.tts.motorCortex import text_to_sound
from brain.cerebrum import ThinkingBrain, summarize_with_llm
from services.services import search_news
from utils.utils import wake_word_detected

ACTIVE_TIMEOUT = 10

def assistant_worker(queue: Queue, task_queue:Queue):
    print("🎧 Assistant ready...")
    active_until = 0

    while True:
        now = time.time()

        # ---------------- SLEEP MODE ----------------
        if now > active_until:
            queue.put(("gif", "idle"))

            audio_bytes = record_chunk()
            text = sound_to_text(audio_bytes)

            if not text:
                continue

            queue.put(("heard", f"Heard: {text}"))

            if not wake_word_detected(text):
                command_listener(text)
                continue

            print("👂 Wake detected")
            active_until = time.time() + ACTIVE_TIMEOUT

        # ---------------- ACTIVE MODE ----------------
        queue.put(("gif", "listen"))

        command_audio = listen_until_silence()
        command_text = sound_to_text(command_audio)

        if not command_text:
            continue

        queue.put(("heard", f"Command: {command_text}"))

        tool = route_intent(command_text)
        print("decision:", tool)
        print("tool:", tool)
        if tool == "search_web":
            queue.put(("gif", "thinking"))
            print("search", command_text)
            search_data = search_news(command_text)
            reply = summarize_with_llm(search_data)
            queue.put(("gif", "talking"))
            text_to_sound(reply)

        elif tool == "open_app" or tool == "system_control":
            command_listener(command_text)

        else:
            queue.put(("gif", "thinking"))
            print("chat", command_text)
            reply = ThinkingBrain(command_text)
            task_queue.put(("infoExtract", command_text))

            queue.put(("gif", "talking"))
            text_to_sound(reply)

        active_until = time.time() + ACTIVE_TIMEOUT

        time.sleep(0.05)
