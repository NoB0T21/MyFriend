import sounddevice as sd
from piper import PiperVoice
from utils.get_path import resource_path

voice = PiperVoice.load(resource_path("voice/en_US-amy-medium.onnx"))

def text_to_sound(text):
    with sd.RawOutputStream(
        samplerate=22050,
        channels=1,
        dtype='int16',
        blocksize=4096
    ) as stream:
        for chunk in voice.synthesize(text):
            stream.write(chunk.audio_int16_bytes)