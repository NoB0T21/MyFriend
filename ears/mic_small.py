import sounddevice as sd
import numpy as np

RATE = 16000
CHUNK_SEC = 1.5

def record_chunk():
    audio = sd.rec(int(CHUNK_SEC * RATE), samplerate=RATE, channels=1, dtype='int16')
    sd.wait()
    return audio.tobytes()
