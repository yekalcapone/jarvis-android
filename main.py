#!/usr/bin/env python3
"""
JARVIS Android — Flet tabanlı mobil uygulama
Masaüstü JARVIS'in birebir aynısı, Android için optimize edilmiş
"""

import asyncio
import os
import sys
import threading
import time
from pathlib import Path

import flet as ft

# Add project root to path for imports
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from core.javis_core import JarvisCore
from ui.chat_view import ChatView
from ui.settings_view import SettingsView
from ui.microphone_button import MicrophoneButton
from services.audio_service import AudioService
from services.permission_service import PermissionService


class JarvisApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.core = JarvisCore()
        self.audio_service = AudioService()
        self.permission_service = PermissionService(page)

        self._setup_page()
        self._build_ui()
        self._setup_event_handlers()

    def _setup_page(self):
        self.page.title = "JARVIS"
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.bgcolor = "#0a0a0a"
        self.page.padding = 0
        self.page.window_prevent_close = True
        self.page.on_window_event = self._on_window_event

    def _build_ui(self):
        # Main layout: Chat view + Bottom controls
        self.chat_view = ChatView(self.core, self.audio_service)
        self.mic_button = MicrophoneButton(self.audio_service, self._on_mic_toggle)
        self.settings_button = ft.IconButton(
            icon=ft.Icons.SETTINGS,
            icon_color="#00ffcc",
            icon_size=24,
            on_click=self._open_settings,
            tooltip="Ayarlar"
        )

        # Bottom bar
        bottom_bar = ft.Container(
            content=ft.Row(
                controls=[
                    self.settings_button,
                    ft.Container(expand=True),
                    self.mic_button,
                    ft.Container(expand=True),
                    ft.IconButton(
                        icon=ft.Icons.KEYBOARD,
                        icon_color="#00ffcc",
                        icon_size=24,
                        on_click=self._focus_input,
                        tooltip="Yazı modu"
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            padding=ft.padding.symmetric(horizontal=20, vertical=16),
            bgcolor="#111111",
            border=ft.border.only(top=ft.BorderSide(1, "#00ffcc33")),
        )

        # Main content
        self.page.add(
            ft.Column(
                controls=[
                    ft.Container(
                        content=self.chat_view,
                        expand=True,
                        padding=ft.padding.all(16),
                    ),
                    bottom_bar,
                ],
                expand=True,
                spacing=0,
            )
        )

    def _setup_event_handlers(self):
        self.core.on_response = self._on_jarvis_response
        self.core.on_status_change = self._on_status_change
        self.core.on_error = self._on_error

    def _on_window_event(self, e):
        if e.data == "close":
            self.core.shutdown()
            self.audio_service.cleanup()

    def _on_mic_toggle(self, is_listening: bool):
        if is_listening:
            self.core.start_listening()
        else:
            self.core.stop_listening()

    def _on_jarvis_response(self, text: str, is_final: bool):
        self.chat_view.add_message("JARVIS", text, is_final)

    def _on_status_change(self, status: str):
        self.mic_button.update_status(status)
        self.chat_view.update_status(status)

    def _on_error(self, error: str):
        self.chat_view.add_system_message(f"Hata: {error}")

    def _open_settings(self, e):
        settings_view = SettingsView(self.core, self.page)
        self.page.open(settings_view)

    def _focus_input(self, e):
        self.chat_view.focus_input()


async def main(page: ft.Page):
    # Request permissions on startup
    await PermissionService.request_all(page)

    app = JarvisApp(page)

    # Initialize core
    await app.core.initialize()

    # Start listening if auto-start enabled
    if app.core.config.get("auto_start_listening", False):
        app.core.start_listening()


if __name__ == "__main__":
    ft.run(target=main, assets_dir="assets", view=ft.AppView.WEB_BROWSER)