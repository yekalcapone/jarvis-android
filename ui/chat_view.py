"""
Chat View — Mesajlaşma arayüzü
Masaüstü JARVIS'in sohbet görünümüne benzer
"""

import flet as ft
from typing import Optional


class ChatView(ft.Container):
    def __init__(self, core, audio_service):
        super().__init__()
        self.core = core
        self.audio_service = audio_service
        self.expand = True

        self.messages_column = ft.Column(
            controls=[],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            spacing=12,
            auto_scroll=True,
        )

        self.status_text = ft.Text(
            "Hazır",
            size=12,
            color="#00ffcc",
            text_align=ft.TextAlign.CENTER,
        )

        self.input_field = ft.TextField(
            hint_text="JARVIS'e yaz...",
            border_color="#00ffcc",
            focused_border_color="#00ffcc",
            bgcolor="#1a1a1a",
            color="#ffffff",
            hint_style=ft.TextStyle(color="#666666"),
            text_size=16,
            on_submit=self._on_submit,
            expand=True,
            multiline=False,
            border_radius=24,
            content_padding=ft.padding.symmetric(horizontal=20, vertical=14),
        )

        self.send_button = ft.IconButton(
            icon=ft.Icons.SEND,
            icon_color="#00ffcc",
            icon_size=22,
            on_click=self._on_submit,
            tooltip="Gönder",
        )

        self.content = ft.Column(
            controls=[
                ft.Container(
                    content=self.status_text,
                    padding=ft.padding.symmetric(vertical=8),
                ),
                ft.Container(
                    content=self.messages_column,
                    expand=True,
                    padding=ft.padding.symmetric(horizontal=16),
                ),
                ft.Container(
                    content=ft.Row(
                        controls=[
                            self.input_field,
                            self.send_button,
                        ],
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=ft.padding.symmetric(horizontal=16, vertical=12),
                    bgcolor="#111111",
                    border=ft.border.only(top=ft.BorderSide(1, "#00ffcc33")),
                ),
            ],
            spacing=0,
            expand=True,
        )

    def add_message(self, sender: str, text: str, is_final: bool = True):
        """Add message to chat"""
        is_user = sender == "Sen"
        bubble_color = "#00ffcc22" if is_user else "#1a1a1a"
        text_color = "#00ffcc" if is_user else "#ffffff"
        align = ft.CrossAxisAlignment.END if is_user else ft.CrossAxisAlignment.START

        bubble = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        sender,
                        size=11,
                        color="#00ffcc" if is_user else "#888888",
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        text,
                        size=15,
                        color=text_color,
                        selectable=True,
                    ),
                ],
                spacing=4,
                tight=True,
            ),
            bgcolor=bubble_color,
            border_radius=ft.border_radius.only(
                top_left=16,
                top_right=16,
                bottom_left=0 if is_user else 16,
                bottom_right=16 if is_user else 0,
            ),
            padding=ft.padding.symmetric(horizontal=16, vertical=12),
            border=ft.border.all(1, "#00ffcc33") if is_user else None,
            margin=ft.margin.only(left=40) if is_user else ft.margin.only(right=40),
        )

        self.messages_column.controls.append(bubble)
        self.messages_column.scroll_to(offset=-1, duration=300)
        self.update()

    def add_system_message(self, text: str):
        """Add system message"""
        msg = ft.Container(
            content=ft.Text(text, size=12, color="#ffaa00", text_align=ft.TextAlign.CENTER),
            padding=ft.padding.symmetric(vertical=4),
            alignment=ft.alignment.center,
        )
        self.messages_column.controls.append(msg)
        self.update()

    def update_status(self, status: str):
        """Update status text"""
        self.status_text.value = status
        self.status_text.update()

    def focus_input(self):
        """Focus input field"""
        self.input_field.focus()

    def _on_submit(self, e):
        """Handle message submit"""
        text = self.input_field.value.strip()
        if not text:
            return

        self.input_field.value = ""
        self.input_field.update()

        # Add user message
        self.add_message("Sen", text, True)

        # Process command
        import threading
        threading.Thread(target=self._process_async, args=(text,), daemon=True).start()

    def _process_async(self, text: str):
        """Process command in background"""
        import asyncio
        asyncio.run(self.core._process_command(text))