import tkinter as tk
from tkinter import font as tkfont
from multiprocessing import Process, Queue

from utils.gif import GifPlayer
from utils.get_path import resource_path
from workers.assistant import assistant_worker
from workers.infoExtracter import infoExtration

ACTIVE_TIMEOUT = 10

class BuddyGUI:

    def __init__(self, root):
        self.root = root
        self.root.geometry("300x300")

        self.label = tk.Label(root)
        self.label.pack(expand=True, fill="both")

        custom_font = ("Comic Sans MS", 8, "bold")

        self.heard_label = tk.Label(
            root,
            text="",
            justify="left",
            font=custom_font,
            bg="black",
            fg="white",
            anchor="nw"
        )
        self.heard_label.place(x=0, y=270, width=300)
        self.tk_font = tkfont.Font(font=custom_font)

        # GIFs
        self.idle_gif = GifPlayer(self.label, resource_path("face/Idle.gif"), 300, 300)
        self.listen_gif = GifPlayer(self.label, resource_path("face/listening.gif"), 300, 300)
        self.thinking_gif = GifPlayer(self.label, resource_path("face/thinking.gif"), 300, 300)
        self.talking_gif = GifPlayer(self.label, resource_path("face/Talking1.gif"), 300, 300)

        self.set_gif(self.idle_gif)

        # ---------------- Multiprocessing setup ----------------
        self.queue = Queue()
        self.task_queue = Queue()

        self.assistant_process = Process(
            target=assistant_worker,
            args=(self.queue,self.task_queue),
            daemon=True
        )
        self.infoExtract_process = Process(
            target=infoExtration,
            args=(self.task_queue,),
            daemon=True
        )

        self.assistant_process.start()
        self.infoExtract_process.start()

        self.root.after(50, self.check_queue)

    def update_heard_text(self, text: str):
        self.heard_label.config(text=text)

        max_width = self.heard_label.winfo_width() or 250
        words = text.split(" ")

        lines = []
        current_line = ""

        for word in words:
            if self.tk_font.measure(current_line + " " + word) <= max_width:
                current_line += " " + word if current_line else word
            else:
                lines.append(current_line)
                current_line = word

        if current_line:
            lines.append(current_line)

        line_height = self.tk_font.metrics("linespace")
        new_height = line_height * len(lines) + 3
        self.heard_label.place(height=new_height)

    def set_gif(self, gif):
        if hasattr(self, "current_gif") and self.current_gif == gif:
            return

        self.idle_gif.stop()
        self.listen_gif.stop()
        self.thinking_gif.stop()
        self.talking_gif.stop()

        self.current_gif = gif
        gif.play()

    def check_queue(self):
        while not self.queue.empty():
            msg_type, value = self.queue.get()

            if msg_type == "heard":
                self.update_heard_text(value)

            elif msg_type == "gif":
                if value == "idle":
                    self.set_gif(self.idle_gif)
                elif value == "listen":
                    self.set_gif(self.listen_gif)
                elif value == "thinking":
                    self.set_gif(self.thinking_gif)
                elif value == "talking":
                    self.set_gif(self.talking_gif)

        self.root.after(50, self.check_queue)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Misaki")
    BuddyGUI(root)
    root.mainloop()
