"""
Permission Service — Android izin yönetimi
"""

import flet as ft
from typing import List


class PermissionService:
    REQUIRED_PERMISSIONS = [
        "android.permission.RECORD_AUDIO",
        "android.permission.INTERNET",
        "android.permission.CAMERA",
        "android.permission.WRITE_EXTERNAL_STORAGE",
        "android.permission.READ_EXTERNAL_STORAGE",
    ]

    @staticmethod
    async def request_all(page: ft.Page):
        """Request all required permissions"""
        try:
            # Use Flet's permission API
            for perm in PermissionService.REQUIRED_PERMISSIONS:
                await page.request_permission(perm)
        except Exception:
            # Fallback: show dialog explaining manual permission
            pass

    @staticmethod
    async def check_permission(page: ft.Page, permission: str) -> bool:
        """Check if permission is granted"""
        try:
            result = await page.check_permission(permission)
            return result.is_granted
        except Exception:
            return False

    @staticmethod
    def show_permission_guide(page: ft.Page):
        """Show guide for manual permission granting"""
        page.open(
            ft.AlertDialog(
                title=ft.Text("İzin Gerekli"),
                content=ft.Text(
                    "JARVIS çalışması için şu izinler gerekiyor:\n\n"
                    "• Mikrofon (Sesli komut)\n"
                    "• İnternet (Gemini API)\n"
                    "• Kamera (Ekran görüşü)\n"
                    "• Depolama (Ayarlar/hafıza)\n\n"
                    "Ayarlar → Uygulamalar → JARVIS → İzinler'den verebilirsiniz."
                ),
                actions=[
                    ft.TextButton("Anladım", on_click=lambda _: page.close_dialog())
                ],
            )
        )