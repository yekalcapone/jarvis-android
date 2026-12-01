[app]

# Application name
title = JARVIS

# Package name
package.name = jarvis

# Package domain
package.domain = org.yekalcapone

# Source code directory
source.dir = .

# Source files to include
source.include_exts = py,png,jpg,kv,atlas,json,txt,ico

# Version
version = 1.0.0

# Requirements
requirements = python3,flet,google-genai,opencv-python-headless,SpeechRecognition,psutil,Pillow,requests,cryptography,pyaudio,android-permissions,plyer

# Orientation
orientation = portrait

# Permissions
android.permissions = RECORD_AUDIO,INTERNET,CAMERA,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,FOREGROUND_SERVICE,FOREGROUND_SERVICE_MICROPHONE

# Android features
android.features = android.hardware.microphone,android.hardware.camera

# Services
android.services =

# Intent filters
android.intent_filters =

# Copy libs
android.copy_libs = 1

# Android API
android.api = 33
android.minapi = 24
android.ndk = 25b
android.sdk = 33

# Use system Android SDK (pre-installed with licenses accepted)
android.sdk_path = /usr/local/lib/android/sdk

# Gradle
android.gradle_dependencies =

# Enable AndroidX
android.enable_androidx = True

# Gradle properties
android.gradle_properties = org.gradle.jvmargs=-Xmx4g

# Build type
android.release_artifact = aab

# Signing (configure for release)
# android.keystore = path/to/keystore
# android.keystore.password = password
# android.keystore.keyalias = keyalias
# android.keystore.keyalias.password = password

[buildozer]

# Log level
log_level = 2

# Warn on root
warn_on_root = 1