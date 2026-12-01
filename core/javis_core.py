"""
JARVIS Android Core — Masaüstü JARVIS mantığının Android uyarlaması
Orijinal actions/ modüllerini kullanır, platform bağımsız hale getirir
"""

import asyncio
import json
import os
import threading
import time
from pathlib import Path
from typing import Callable, Optional

# Import original JARVIS modules (adapted for Android)
# We'll create platform-independent wrappers
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from services.config_service import ConfigService


class JarvisCore:
    def __init__(self):
        self.config_service = ConfigService()
        self.config = self.config_service.load()

        self._listening = False
        self._lock = threading.Lock()

        # Callbacks
        self.on_response: Optional[Callable[[str, bool], None]] = None
        self.on_status_change: Optional[Callable[[str], None]] = None
        self.on_error: Optional[Callable[[str], None]] = None

        # Lazy imports for heavy modules
        self._genai_client = None
        self._speech_recognizer = None

    async def initialize(self):
        """Initialize core services"""
        api_key = self.config.get("gemini_api_key")
        if api_key:
            await self._init_genai(api_key)

    async def _init_genai(self, api_key: str):
        """Initialize Google GenAI client"""
        try:
            from google import genai
            from google.genai import types

            self._genai_client = genai.Client(api_key=api_key)
            self._genai_config = types.GenerateContentConfig(
                temperature=0.7,
                max_output_tokens=2048,
            )
        except Exception as e:
            self._notify_error(f"Gemini başlatılamadı: {e}")

    def start_listening(self):
        """Start voice recognition"""
        with self._lock:
            if self._listening:
                return
            self._listening = True

        self._notify_status("Dinleniyor...")
        threading.Thread(target=self._listen_loop, daemon=True).start()

    def stop_listening(self):
        """Stop voice recognition"""
        with self._lock:
            self._listening = False
        self._notify_status("Beklemede")

    def _listen_loop(self):
        """Background listening loop"""
        import speech_recognition as sr

        if self._speech_recognizer is None:
            self._speech_recognizer = sr.Recognizer()
            self._speech_recognizer.energy_threshold = 300
            self._speech_recognizer.dynamic_energy_threshold = True

        with sr.Microphone() as source:
            self._speech_recognizer.adjust_for_ambient_noise(source, duration=0.5)

            while self._listening:
                try:
                    audio = self._speech_recognizer.listen(
                        source, timeout=1, phrase_time_limit=10
                    )

                    # Process in background
                    threading.Thread(
                        target=self._process_audio, args=(audio,), daemon=True
                    ).start()

                except sr.WaitTimeoutError:
                    continue
                except Exception as e:
                    self._notify_error(f"Mikrofon hatası: {e}")
                    break

    def _process_audio(self, audio):
        """Process recorded audio"""
        try:
            import speech_recognition as sr

            text = self._speech_recognizer.recognize_google(audio, language="tr-TR")
            if text and self.on_response:
                self.on_response(text, False)  # Show user message
                asyncio.run(self._process_command(text))

        except sr.UnknownValueError:
            pass  # Silence
        except sr.RequestError as e:
            self._notify_error(f"Tanımayı hizmeti hatası: {e}")
        except Exception as e:
            self._notify_error(f"Ses işleme hatası: {e}")

    async def _process_command(self, text: str):
        """Process user command via Gemini"""
        if not self._genai_client:
            self._notify_error("API anahtarı gerekli")
            return

        try:
            # Build prompt with available tools
            system_prompt = self._build_system_prompt()

            response = await self._genai_client.aio.models.generate_content(
                model="gemini-1.5-flash",
                contents=[
                    {"role": "user", "parts": [{"text": system_prompt}]},
                    {"role": "user", "parts": [{"text": text}]},
                ],
                config=self._genai_config,
            )

            response_text = response.text or "Anlayamadım."

            if self.on_response:
                self.on_response(response_text, True)

            # Execute any tool calls
            await self._execute_tools(response_text)

        except Exception as e:
            self._notify_error(f"İşleme hatası: {e}")

    def _build_system_prompt(self) -> str:
        """Build system prompt with available tools"""
        return """Sen JARVIS'sin — kullanıcının kişisel AI asistanısın.
Türkçe konuş, doğal ve yardımcı ol.

Kullanabileceğin araçlar:
- open_app: Uygulama aç
- browser_control: Tarayıcı kontrolü
- send_whatsapp_message: WhatsApp mesajı gönder
- play_media: Müzik/video çal
- get_weather_summary: Hava durumu
- add_calendar_event: Takvime etkinlik ekle
- add_reminder: Hatırlatıcı ekle
- sys_info: Sistem bilgisi
- shell_run: Komut çalıştır (Android'de sınırlı)

Yanıtını doğal dilde ver, araç çağrısı yapacaksan JSON formatında belirt."""

    async def _execute_tools(self, response: str):
        """Execute tool calls from response"""
        # Parse tool calls from response
        # This is simplified - in production use function calling
        pass

    def shutdown(self):
        """Cleanup"""
        self.stop_listening()
        self.config_service.save(self.config)

    def _notify_status(self, status: str):
        if self.on_status_change:
            self.on_status_change(status)

    def _notify_error(self, error: str):
        if self.on_error:
            self.on_error(error)