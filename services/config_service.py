"""
Config Service — Platform bağımsız yapılandırma yönetimi
Masaüstü JARVIS'in config/api_keys.json yapısına uyumlu
"""

import json
import os
from pathlib import Path
from typing import Any, Dict


class ConfigService:
    def __init__(self):
        # Android: Use app data directory
        if hasattr(os, "getuid"):  # Linux/Android
            self.config_dir = Path.home() / ".jarvis"
        else:  # Windows fallback
            self.config_dir = Path(os.environ.get("APPDATA", Path.home())) / "JARVIS"

        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.config_file = self.config_dir / "config.json"
        self.api_keys_file = self.config_dir / "api_keys.json"

    def load(self) -> Dict[str, Any]:
        """Load configuration"""
        config = {}

        # Load main config
        if self.config_file.exists():
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    config.update(json.load(f))
            except Exception:
                pass

        # Load API keys (merge)
        if self.api_keys_file.exists():
            try:
                with open(self.api_keys_file, "r", encoding="utf-8") as f:
                    api_keys = json.load(f)
                    config.update(api_keys)
            except Exception:
                pass

        # Defaults
        config.setdefault("gemini_api_key", "")
        config.setdefault("auto_start_listening", False)
        config.setdefault("language", "tr")
        config.setdefault("theme", "dark")

        return config

    def save(self, config: Dict[str, Any]):
        """Save configuration"""
        # Separate API keys
        api_keys = {}
        main_config = {}

        api_key_fields = ["gemini_api_key", "weather_api_key", "news_api_key"]

        for key, value in config.items():
            if key in api_key_fields:
                api_keys[key] = value
            else:
                main_config[key] = value

        # Save main config
        try:
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(main_config, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Config kaydetme hatası: {e}")

        # Save API keys
        if api_keys:
            try:
                with open(self.api_keys_file, "w", encoding="utf-8") as f:
                    json.dump(api_keys, f, ensure_ascii=False, indent=2)
            except Exception as e:
                print(f"API keys kaydetme hatası: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        """Get config value"""
        config = self.load()
        return config.get(key, default)

    def set(self, key: str, value: Any):
        """Set config value"""
        config = self.load()
        config[key] = value
        self.save(config)