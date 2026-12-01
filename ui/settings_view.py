"""
Settings View — Ayarlar paneli
"""

import flet as ft
from typing import Callable


class SettingsView(ft.AlertDialog):
    def __init__(self, core, page: ft.Page):
        self.core = core
        self.page = page

        self.api_key_field = ft.TextField(
            label="Gemini API Anahtarı",
            password=True,
            can_reveal_password=True,
            value=core.config.get("gemini_api_key", ""),
            border_color="#00ffcc",
            focused_border_color="#00ffcc",
            bgcolor="#1a1a1a",
            color="#ffffff",
            hint_style=ft.TextStyle(color="#666666"),
            width=400,
        )

        self.auto_start_switch = ft.Switch(
            label="Açılışta dinlemeye başla",
            value=core.config.get("auto_start_listening", False),
            active_color="#00ffcc",
        )

        self.theme_dropdown = ft.Dropdown(
            label="Tema",
            value=core.config.get("theme", "dark"),
            options=[
                ft.dropdown.Option("dark", "Koyu"),
                ft.dropdown.Option("light", "Açık"),
                ft.dropdown.Option("system", "Sistem"),
            ],
            border_color="#00ffcc",
            focused_border_color="#00ffcc",
            bgcolor="#1a1a1a",
            color="#ffffff",
            width=200,
        )

        super().__init__(
            modal=True,
            title=ft.Text("JARVIS Ayarları", color="#00ffcc"),
            content=ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text("Gemini API anahtarı zorunludur. https://aistudio.google.com/apikey adresinden ücretsiz alınabilir.", size=12, color="#888888"),
                        ft.Divider(height=1, color="#00ffcc33"),
                        self.api_key_field,
                        ft.Divider(height=1, color="#00ffcc33"),
                        self.auto_start_switch,
                        ft.Divider(height=1, color="#00ffcc33"),
                        self.theme_dropdown,
                    ],
                    spacing=16,
                    tight=True,
                    width=400,
                ),
                padding=ft.padding.all(20),
            ),
            actions=[
                ft.TextButton("İptal", on_click=self._on_cancel),
                ft.ElevatedButton(
                    "Kaydet",
                    on_click=self._on_save,
                    bgcolor="#00ffcc",
                    color="#000000",
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            shape=ft.RoundedRectangleBorder(radius=16),
            bgcolor="#111111",
        )

    def _on_cancel(self, e):
        self.page.close(self)

    def _on_save(self, e):
        # Save config
        self.core.config["gemini_api_key"] = self.api_key_field.value
        self.core.config["auto_start_listening"] = self.auto_start_switch.value
        self.core.config["theme"] = self.theme_dropdown.value

        self.core.config_service.save(self.core.config)

        # Reinitialize if API key changed
        if self.api_key_field.value:
            import asyncio
            asyncio.run(self.core._init_genai(self.api_key_field.value))

        self.page.close(self)
        self.page.open(
            ft.SnackBar(
                content=ft.Text("Ayarlar kaydedildi", color="#000000"),
                bgcolor="#00ffcc",
            )
        )