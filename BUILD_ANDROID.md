# JARVIS Android — APK Build Rehberi

## Gereksinimler

### Windows'ta Build Etmek (WSL2 + Docker önerilir)

**Seçenek 1: GitHub Actions (En Kolayı) ✅**
- Kodunuzu GitHub'a pushlayın
- `.github/workflows/build-android.yml` workflow'u otomatik APK üretir
- Artifacts'tan APK/AAB indirin

**Seçenek 2: WSL2 (Ubuntu) + Buildozer**
```bash
# WSL2'de Ubuntu kurun
wsl --install -d Ubuntu

# Ubuntu içinde:
sudo apt update && sudo apt install -y \
    git zip unzip openjdk-17-jdk python3-pip \
    libncurses5 libstdc++6 zlib1g

# Buildozer kur
pip3 install --user buildozer

# Build et
cd /mnt/c/Users/Yekalcapone/Desktop/jarvis_android
buildozer -v android debug
```

**Seçenek 3: Docker (Temiz ortam)**
```bash
docker run --rm -it -v $(pwd):/workspace \
    kivy/buildozer:android-2024.03.03 \
    buildozer android debug
```

**Seçenek 4: Flet Build (Yeni, daha basit)**
```bash
pip install flet-build
flet build apk --project-name jarvis
```

---

## Oluşan Dosyalar

Build başarılı olursa:
- `bin/jarvis-1.0.0-arm64-v8a-debug.apk` (ARM64 cihazlar için)
- `bin/jarvis-1.0.0-armeabi-v7a-debug.apk` (Eski ARM cihazlar için)

**Release (Play Store) için:**
```bash
buildozer android release
# → bin/jarvis-1.0.0-release.aab (App Bundle)
```

---

## Telefonunuza Yükleme

### ADB ile (Geliştirici modu açıkken):
```bash
adb install bin/jarvis-1.0.0-arm64-v8a-debug.apk
```

### Dosya olarak:
1. APK dosyasını telefona atın (WhatsApp, Telegram, USB)
2. Telefonunuzda "Bilinmeyen kaynaklardan yükle" izni verin
3. APK'ya dokunarak kurun

---

## Önemli Notlar

### 1. Mikrofon İzni
Uygulama ilk açılışta mikrofon izni ister. "İzin Ver" deyin.

### 2. Gemini API Anahtarı
Ayarlar → Gemini API Anahtarı kısmına https://aistudio.google.com/apikey adresinden aldığınız anahtarı girin.

### 3. Arka Plan Çalışması
Android 14+ da mikrofon arka planda çalışması için `FOREGROUND_SERVICE_MICROPHONE` izni eklendi.

### 4. Performans
- İlk açılış 3-5 saniye sürebilir (Python runtime yüklenir)
- ARM64 cihazlarda en iyi performans
- 64-bit gerektirir (armeabi-v7a 32-bit desteklenir ama yavaş)

---

## Sorun Giderme

| Hata | Çözüm |
|------|-------|
| `ModuleNotFoundError: flet` | `pip install flet` ve tekrar build edin |
| `java.lang.OutOfMemoryError` | `android.gradle_properties = org.gradle.jvmargs=-Xmx4g` artırın |
| `aarch64-linux-android` hatası | NDK 25b+ kullanın |
| Mikrofon çalışmıyor | `android.permissions`'a `FOREGROUND_SERVICE_MICROPHONE` ekleyin |

---

## Masaüstü Projesinden Farklar

| Özellik | Masaüstü | Android |
|---------|----------|---------|
| UI | tkinter | Flet (Flutter) |
| Ses | pyaudio + pyttsx3 | pyaudio + Android TTS |
| Sistem komutları | PowerShell, win32com | Sınırlı (shell_run) |
| Outlook/Whatsapp | COM otomasyonu | Intent/WebView |
| Ekran görme | mss | MediaProjection API |
| Konum | Windows API | Android Location API |

Masaüstü `actions/` modüllerinin çoğu Android'de **çalışmaz** — platforma özel olanlar (Outlook, WhatsApp Desktop, Windows ses) Android'de alternatif yollarla (Intent, WebView, sistem API) yapılır.