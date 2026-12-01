"""
Audio Service — Android için ses kaydı ve TTS
"""

import threading
import wave
from pathlib import Path
from typing import Optional

try:
    import pyaudio
    PYAUDIO_AVAILABLE = True
except ImportError:
    PYAUDIO_AVAILABLE = False

try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False


class AudioService:
    def __init__(self):
        self._recording = False
        self._audio_thread: Optional[threading.Thread] = None
        self._frames = []
        self._stream = None
        self._pyaudio = None

        # TTS
        self._tts_engine = None
        if PYTTSX3_AVAILABLE:
            try:
                self._tts_engine = pyttsx3.init()
                self._tts_engine.setProperty('rate', 180)
                self._tts_engine.setProperty('volume', 0.9)
            except Exception:
                self._tts_engine = None

    def start_recording(self, callback=None):
        """Start recording audio"""
        if not PYAUDIO_AVAILABLE:
            if callback:
                callback(None, "pyaudio not available")
            return

        if self._recording:
            return

        self._recording = True
        self._frames = []

        self._pyaudio = pyaudio.PyAudio()
        self._stream = self._pyaudio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=1024,
            stream_callback=self._audio_callback
        )

        self._stream.start_stream()

    def _audio_callback(self, in_data, frame_count, time_info, status):
        if self._recording:
            self._frames.append(in_data)
        return (in_data, pyaudio.paContinue)

    def stop_recording(self) -> Optional[bytes]:
        """Stop recording and return audio data"""
        if not self._recording:
            return None

        self._recording = False

        if self._stream:
            self._stream.stop_stream()
            self._stream.close()

        if self._pyaudio:
            self._pyaudio.terminate()

        # Combine frames
        audio_data = b''.join(self._frames)
        return audio_data if audio_data else None

    def speak(self, text: str):
        """Text-to-speech"""
        if self._tts_engine:
            try:
                self._tts_engine.say(text)
                self._tts_engine.runAndWait()
            except Exception:
                pass

    def cleanup(self):
        """Cleanup resources"""
        self.stop_recording()
        if self._tts_engine:
            try:
                self._tts_engine.stop()
            except Exception:
                pass