# JARVIS Android

Masaüstü JARVIS'in birebir aynısı, **Flet (Flutter)** tabanlı Android uygulaması.

## 🎯 Özellikler

- **Sesli komut** — "Jarvis" diyerek konuşun
- **Yazılı sohbet** — Klavyeden yazın, Enter'a basın
- **Gemini AI** — Google'ın ücretsiz Gemini 1.5 Flash modeli
- **Modern UI** — Koyu tema, teal vurgulu, animasyonlu mikrofon
- **Ayarlar** — API anahtarı, otomatik dinleme, tema seçimi
- **Taşınabilir** — Ayarlar ve hafıza telefonunuzda kalır

## 📱 Ekran Görüntüleri

| Ana Ekran | Ayarlar | Dinleme |
|-----------|---------|---------|
| ![Main](docs/main.png) | ![Settings](docs/settings.png) | ![Listening](docs/listening.png) |

## 🚀 Hızlı Başlangıç

### 1. Bağımlılıkları Kurun
```bash
cd jarvis_android
pip install -r requirements.txt
```

### 2. Masaüstünde Test Edin
```bash
flet run main.py
```

### 3. Android APK Build Edin

**En kolayı: GitHub Actions**
1. Bu klasörü GitHub'a pushlayın
2. Actions sekmesinden "Build Android" workflow'unu çalıştırın
3. Artifacts'tan APK indirin

**Veya yerel build (WSL2/Docker):**
```bash
# WSL2 Ubuntu içinde
buildozer -v android debug

# Docker ile
docker run --rm -it -v $(pwd):/workspace kivy/buildozer:android-2024.03.03 buildozer android debug
```

### 4. Telefona Yükleyin
```bash
adb install bin/jarvis-1.0.0-arm64-v8a-debug.apk
```

## ⚙️ Yapılandırma

İlk açılışta **Ayarlar** (dişli ikonu) → **Gemini API Anahtarı** girin:
1. https://aistudio.google.com/apikey adresine gidin
2. Google hesabınızla giriş → "Create API key"
3. Anahtarı kopyalayıp JARVIS'e yapıştırın → Kaydet

## 📁 Proje Yapısı

```
jarvis_android/
├── main.py                 # Uygulama giriş noktası
├── pyproject.toml          # Flet build config
├── buildozer.spec          # Buildozer config (APK için)
├── requirements.txt        # Python bağımlılıkları
├── test_run.py             # Import test scripti
├── BUILD_ANDROID.md        # Detaylı build rehberi
├── core/
│   ├── __init__.py
│   └── javis_core.py       # Çekirdek mantık (Gemini, ses, araçlar)
├── services/
│   ├── __init__.py
│   ├── config_service.py   # Yapılandırma (config.json, api_keys.json)
│   ├── audio_service.py    # Ses kaydı + TTS
│   └── permission_service.py # Android izinleri
├── ui/
│   ├── __init__.py
│   ├── chat_view.py        # Sohbet arayüzü
│   ├── settings_view.py    # Ayarlar paneli
│   └── microphone_button.py # Animasyonlu mikrofon butonu
├── assets/                 # İkon, font, ses dosyaları
└── .github/workflows/
    └── build-android.yml   # CI/CD pipeline
```

## 🔧 Masaüstü JARVIS'ten Farklar

| Özellik | Masaüstü (tkinter) | Android (Flet) |
|---------|-------------------|----------------|
| UI Framework | tkinter | Flet (Flutter) |
| Ses Kaydı | pyaudio | pyaudio + Android AudioRecord |
| TTS | pyttsx3 (SAPI5) | pyttsx3 / Android TTS |
| Sistem Komutları | PowerShell, win32com | Sınırlı (shell) |
| Outlook Takvim | COM otomasyonu | Google Calendar Intent |
| WhatsApp | pywinauto Desktop | WhatsApp Web / Intent |
| Ekran Görme | mss | MediaProjection API |
| Arka Plan | Windows Service | Foreground Service |

**Not:** Masaüstü `actions/` modüllerinin çoğu Android'de çalışmaz. Platforma özel olanlar (Outlook, WhatsApp Desktop, Windows ses) Android'de alternatif yollarla (Intent, WebView, sistem API) uygulanır.

## 📄 Lisans

MIT License — Masaüstü JARVIS ile aynı lisans.

---

**Masaüstü JARVIS dosyalarına DOKUNMADI** — Bu proje `C:\Users\Yekalcapone\Desktop\jarvis_android\` klasöründe tamamen bağımsız.