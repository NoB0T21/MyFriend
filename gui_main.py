import tkinter as tk
import threading
from PIL import Image, ImageTk

from utils.gif import GifPlayer
import utils.gif as gif
from ears.mic import listen_until_silence
from ears.mic_small import record_chunk
from brain.stt.auditoryCortex import sound_to_text
from brain.tts.motorCortex import text_to_sound
from brain.cerebrum import ThinkingBrain
from utils.get_path import resource_path
import time

ACTIVE_TIMEOUT = 10


WAKE_WORDS = ["hey buddy", "hey friend", "hello buddy", "hello"]


def wake_word_detected(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in WAKE_WORDS)


class BuddyGUI:

    def __init__(self, root):
        self.root = root
        self.root.geometry("300x300")

        self.label = tk.Label(root)
        self.label.pack(expand=True, fill="both")

        self.frames = {}
        self.current_frames = None
        self.frame_index = 0

        self.idle_gif = GifPlayer(
            self.label,
            resource_path("face/Idle.gif"),
            300, 300
        )

        self.listen_gif = GifPlayer(
            self.label,
            resource_path("face/listening.gif"),
            300, 300
        )

        self.thinking_gif = GifPlayer(
            self.label,
            resource_path("face/thinking.gif"),
            300, 300
        )

        self.talking_gif = GifPlayer(
            self.label,
            resource_path("face/Talking1.gif"),
            300, 300
        )


        self.set_gif(self.idle_gif)

        threading.Thread(target=self.assistant_loop, daemon=True).start()

    def set_gif(self, gif):
        if hasattr(self, "current_gif") and self.current_gif == gif:
            return
         
        self.idle_gif.stop()
        self.listen_gif.stop()
        self.thinking_gif.stop()
        self.talking_gif.stop()

        self.current_gif = gif
        gif.play()

    # 👇 your old while loop moved here
    def assistant_loop(self):

        print("🎧 Assistant ready...")
        active_until = 0

        while True:
            now = time.time()

            # ---------------- SLEEP MODE ----------------
            if now > active_until:
                self.set_gif(self.idle_gif)

                audio_bytes = record_chunk()
                text = sound_to_text(audio_bytes)

                if not text:
                    continue

                print("Heard:", text)

                if not wake_word_detected(text):
                    continue

                print("👂 Wake detected")
                active_until = time.time() + ACTIVE_TIMEOUT


            # ---------------- ACTIVE MODE ----------------
            self.set_gif(self.listen_gif)

            command_audio = listen_until_silence()

            command_text = sound_to_text(command_audio)
            if not command_text:
                continue

            print("Command:", command_text)
            self.set_gif(self.thinking_gif)
            reply = ThinkingBrain(command_text)

            self.set_gif(self.talking_gif)
            text_to_sound(reply)

            # extend active time
            active_until = time.time() + ACTIVE_TIMEOUT

            time.sleep(0.05)

    def load_gif(self, name, path):
        gif = Image.open(resource_path(path))
        frames = []
        delays = []

        try:
            while True:
                frame = ImageTk.PhotoImage(gif.copy())
                frames.append(frame)

                # read delay from GIF (default 40ms)
                delay = gif.info.get("duration", 40)
                delays.append(delay)

                gif.seek(len(frames))
        except EOFError:
            pass

        self.frames[name] = (frames, delays)

# start GUI
root = tk.Tk()
root.title("Buddy")
BuddyGUI(root)
root.mainloop()
