import whisper
import numpy as np

model = whisper.load_model("tiny.en")  
SAMPLE_RATE = 16000

def sound_to_text(audio_bytes: bytes) -> str:
    audio_np = np.frombuffer(audio_bytes, dtype=np.int16)
    audio_np = audio_np.astype(np.float32) / 32768.0

    result = model.transcribe(
        audio_np,
        fp16=False,
        language="en"
    )
    return result["text"].strip()
