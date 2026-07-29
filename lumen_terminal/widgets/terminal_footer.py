"""
============================================================
💫 LUMEN TERMINAL
TERMINAL FOOTER
Pie de la Terminal
Versión 1.0 Alpha
============================================================
"""

from datetime import datetime

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock

from ..render.monitor import MONITOR


class TerminalFooter(BoxLayout):
    """
    Barra inferior informativa de LUMEN Terminal.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "horizontal"
        self.spacing = 10


        self.modo = Label(
            text="Modo: Normal",
            size_hint_x=0.4
        )

        self.mensaje = Label(
            text="Listo",
            size_hint_x=0.4
        )

        self.version = Label(
            text="v1.0 Alpha",
            size_hint_x=0.2
        )


        self.add_widget(self.modo)
        self.add_widget(self.mensaje)
        self.add_widget(self.version)


        Clock.schedule_interval(
            self.actualizar,
            1
        )


        MONITOR.actualizar(
            "footer",
            "ACTIVO"
        )


    def actualizar(self, dt):
        """
        Actualización periódica.
        """

        hora = datetime.now().strftime(
            "%H:%M:%S"
        )

        self.mensaje.text = (
            f"Estado: ONLINE | {hora}"
        )


    def cambiar_modo(self, modo):
        """
        Cambia modo de terminal.
        """

        self.modo.text = (
            f"Modo: {modo}"
        )


    def mostrar_mensaje(self, texto):
        """
        Cambia mensaje inferior.
        """

        self.mensaje.text = texto


    def cambiar_version(self, version):
        """
        Actualiza versión.
        """

        self.version.text = version
