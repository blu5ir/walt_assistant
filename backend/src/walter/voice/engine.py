"""
Walter AI — Voice Integration Pipeline
STT: faster-whisper
TTS: piper-tts
"""
import os
import subprocess
import tempfile
import sounddevice as sd
from faster_whisper import WhisperModel

# Use tiny or base model for low latency
STT_MODEL = "base"
TTS_MODEL_PATH = "en_US-lessac-medium.onnx" # Example model

class VoiceEngine:
    def __init__(self):
        print("[Voice] Loading STT model...")
        self.stt = WhisperModel(STT_MODEL, device="cpu", compute_type="int8")

    def transcribe(self, audio_data) -> str:
        """Transcribe audio (numpy array or path)."""
        segments, _ = self.stt.transcribe(audio_data, beam_size=5)
        return " ".join([seg.text for seg in segments])

    def speak(self, text: str):
        """TTS using Piper."""
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            tmp_path = tmp.name

        # Piper CLI call
        cmd = f"piper --model {TTS_MODEL_PATH} --output_file {tmp_path}"
        process = subprocess.Popen(cmd, stdin=subprocess.PIPE, shell=True)
        process.communicate(input=text.encode())

        # Play audio
        import wave
        with wave.open(tmp_path, 'rb') as wf:
            # Simple playback logic or use sounddevice
            pass
        os.remove(tmp_path)
