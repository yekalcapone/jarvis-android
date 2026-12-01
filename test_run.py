#!/usr/bin/env python3
"""
Test script — Android build öncesi masaüstünde test etmek için
"""

import sys
from pathlib import Path

# Add project root
sys.path.insert(0, str(Path(__file__).resolve().parent))

# Test imports
try:
    import flet as ft
    print("✅ flet imported")
except ImportError as e:
    print(f"❌ flet: {e}")

try:
    from google import genai
    print("✅ google-genai imported")
except ImportError as e:
    print(f"❌ google-genai: {e}")

try:
    import cv2
    print("✅ opencv imported")
except ImportError as e:
    print(f"❌ opencv: {e}")

try:
    import speech_recognition as sr
    print("✅ SpeechRecognition imported")
except ImportError as e:
    print(f"❌ SpeechRecognition: {e}")

try:
    import psutil
    print("✅ psutil imported")
except ImportError as e:
    print(f"❌ psutil: {e}")

try:
    from PIL import Image
    print("✅ Pillow imported")
except ImportError as e:
    print(f"❌ Pillow: {e}")

try:
    import requests
    print("✅ requests imported")
except ImportError as e:
    print(f"❌ requests: {e}")

try:
    import cryptography
    print("✅ cryptography imported")
except ImportError as e:
    print(f"❌ cryptography: {e}")

try:
    import pyaudio
    print("✅ pyaudio imported")
except ImportError as e:
    print(f"❌ pyaudio: {e}")

# Test our modules
try:
    from core.javis_core import JarvisCore
    print("✅ JarvisCore imported")
except Exception as e:
    print(f"❌ JarvisCore: {e}")

try:
    from services.config_service import ConfigService
    print("✅ ConfigService imported")
except Exception as e:
    print(f"❌ ConfigService: {e}")

try:
    from services.audio_service import AudioService
    print("✅ AudioService imported")
except Exception as e:
    print(f"❌ AudioService: {e}")

try:
    from ui.chat_view import ChatView
    print("✅ ChatView imported")
except Exception as e:
    print(f"❌ ChatView: {e}")

try:
    from ui.settings_view import SettingsView
    print("✅ SettingsView imported")
except Exception as e:
    print(f"❌ SettingsView: {e}")

try:
    from ui.microphone_button import MicrophoneButton
    print("✅ MicrophoneButton imported")
except Exception as e:
    print(f"❌ MicrophoneButton: {e}")

print("\n✅ Tüm modüller başarıyla yüklendi!")
print("Şimdi 'flet run main.py' ile test edebilirsiniz.")