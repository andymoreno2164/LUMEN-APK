"""
============================================================
💫 LUMEN TERMINAL
TERMINAL HEADER
Cabecera de la Terminal
Versión 1.0 Alpha
============================================================
"""

from datetime import datetime

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock

from ..render.monitor import MONITOR


class TerminalHeader(BoxLayout):
    """
    Barra superior de LUMEN Terminal.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "horizontal"
        self.spacing = 10

        self.titulo = Label(
            text="💫 LUMEN TERMINAL",
            size_hint_x=0.5
        )

        self.estado = Label(
            text="Kernel: OFF",
            size_hint_x=0.3
        )

        self.reloj = Label(
            text="00:00:00",
            size_hint_x=0.2
        )


        self.add_widget(self.titulo)
        self.add_widget(self.estado)
        self.add_widget(self.reloj)


        Clock.schedule_interval(
            self.actualizar,
            1
        )


        MONITOR.actualizar(
            "header",
            "ACTIVO"
        )


    def actualizar(self, dt):
        """
        Actualiza información visible.
        """

        hora = datetime.now().strftime(
            "%H:%M:%S"
        )

        self.reloj.text = hora


    def cambiar_estado(self, texto):
        """
        Cambia estado del sistema.
        """

        self.estado.text = texto


    def cambiar_titulo(self, texto):
        """
        Cambia nombre de terminal.
        """

        self.titulo.text = texto
