from PIL import Image, ImageTk

class GifPlayer:
    def __init__(self, label, gif_path, width, height):
        self.label = label
        self.frames = []
        self.delays = []

        self.index = 0
        self.job = None
        self.playing = False

        gif = Image.open(gif_path)

        try:
            while True:
                # resize frame
                frame = gif.copy().convert("RGBA")
                frame = frame.resize((width, height), Image.LANCZOS)

                self.frames.append(ImageTk.PhotoImage(frame))

                # ✅ CORRECT delay source
                delay = gif.info.get("duration", 40)
                self.delays.append(delay)

                gif.seek(len(self.frames))

        except EOFError:
            pass

    # -----------------

    def play(self):
        if self.playing:
            return

        self.playing = True
        self.index = 0
        self._animate()

    def stop(self):
        self.playing = False
        if self.job:
            self.label.after_cancel(self.job)
            self.job = None

    def _animate(self):
        if not self.playing:
            return

        self.label.config(image=self.frames[self.index])

        delay = self.delays[self.index]
        self.index = (self.index + 1) % len(self.frames)

        self.job = self.label.after(delay, self._animate)
