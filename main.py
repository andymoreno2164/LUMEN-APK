"""
================================================
💫 LUMEN OS MOBILE CORE
Versión 0.1 Alpha
================================================
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

import platform


class LumenCore:
    def analizar_sistema(self):

        return {
            "sistema": platform.system(),
            "kernel": platform.release(),
            "arquitectura": platform.machine()
        }


class LumenApp(App):

    def build(self):

        core = LumenCore()

        datos = core.analizar_sistema()

        layout = BoxLayout(
            orientation="vertical",
            padding=20
        )

        mensaje = f"""
💫 LUMEN OS MOBILE CORE

Sistema:
{datos['sistema']}

Kernel:
{datos['kernel']}

Arquitectura:
{datos['arquitectura']}


Estado:

🟢 LUMEN iniciado

Esperando Android Bridge...
"""

        layout.add_widget(
            Label(
                text=mensaje,
                font_size=18
            )
        )

        return layout


if __name__ == "__main__":
    LumenApp().run()
