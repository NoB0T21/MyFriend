import sounddevice as sd
import numpy as np
import queue

audio_queue = queue.Queue()
# Tune this if needed
SILENCE_THRESHOLD = 2000    # lower = more sensitive
MAX_SILENCE_FRAMES = 90   # ~450ms

SAMPLE_RATE = 16000
FRAME_DURATION = 30  # ms
FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION / 1000)



def audio_callback(indata, frames, time, status):
    audio_queue.put(indata.copy())


def rms(frame):
    return np.sqrt(np.mean(frame.astype(np.float32) ** 2))


def listen_until_silence():
    frames = []
    silence_frames = 0

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        blocksize=FRAME_SIZE,
        channels=1,
        dtype='int16',
        callback=audio_callback
    ):
        while True:
            frame = audio_queue.get()
            frames.append(frame)

            if rms(frame) < SILENCE_THRESHOLD:
                silence_frames += 1
            else:
                silence_frames = 0

            if silence_frames > MAX_SILENCE_FRAMES:
                break

    # Convert to raw bytes for STT
    return np.concatenate(frames).tobytes()
