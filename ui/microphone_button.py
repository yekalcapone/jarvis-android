"""
Microphone Button — Masaüstü JARVIS'in mikrofondaki gibi animasyonlu buton
"""

import flet as ft
from typing import Callable, Optional


class MicrophoneButton(ft.Container):
    def __init__(self, audio_service, on_toggle: Callable[[bool], None]):
        self.audio_service = audio_service
        self.on_toggle = on_toggle

        self._listening = False
        self._pulse_animation = None

        # Main button
        self.button = ft.Container(
            content=ft.Icon(
                name=ft.Icons.MIC,
                color="#000000",
                size=28,
            ),
            width=64,
            height=64,
            border_radius=32,
            bgcolor="#00ffcc",
            alignment=ft.alignment.center,
            animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
            on_click=self._on_click,
        )

        # Pulse ring
        self.pulse_ring = ft.Container(
            width=64,
            height=64,
            border_radius=32,
            border=ft.border.all(2, "#00ffcc"),
            animate=ft.Animation(1000, ft.AnimationCurve.LINEAR),
        )

        # Stack: pulse ring behind button
        self.content = ft.Stack(
            controls=[
                self.pulse_ring,
                self.button,
            ],
            width=64,
            height=64,
        )

        super().__init__(content=self.content)

    def _on_click(self, e):
        self._listening = not self._listening
        self.on_toggle(self._listening)
        self._update_appearance()

    def _update_appearance(self):
        if self._listening:
            # Listening state: red, pulsing
            self.button.bgcolor = "#ff3333"
            self.button.content.color = "#ffffff"
            self.button.content.name = ft.Icons.MIC_OFF
            self.pulse_ring.border = ft.border.all(2, "#ff3333")
            self.pulse_ring.scale = 1.5
            self.pulse_ring.opacity = 0
        else:
            # Idle state: teal, static
            self.button.bgcolor = "#00ffcc"
            self.button.content.color = "#000000"
            self.button.content.name = ft.Icons.MIC
            self.pulse_ring.border = ft.border.all(2, "#00ffcc")
            self.pulse_ring.scale = 1.0
            self.pulse_ring.opacity = 1

        self.button.update()
        self.pulse_ring.update()

    def update_status(self, status: str):
        """Update button based on status"""
        is_listening = "dinleniyor" in status.lower() or "listening" in status.lower()
        if is_listening != self._listening:
            self._listening = is_listening
            self._update_appearance()