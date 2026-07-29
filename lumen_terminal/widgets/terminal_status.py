"""
============================================================
💫 LUMEN TERMINAL
TERMINAL STATUS
Panel de Estado del Sistema
Versión 1.0 Alpha
============================================================
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock

from ..render.monitor import MONITOR


class TerminalStatus(BoxLayout):
    """
    Indicadores de estado de LUMEN Terminal.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.spacing = 5


        self.indicadores = {}


        componentes = [
            "Kernel",
            "Renderer",
            "Cursor",
            "Input",
            "Output",
            "Theme",
            "Monitor"
        ]


        for componente in componentes:

            etiqueta = Label(
                text=f"⚪ {componente}: OFF",
                size_hint_y=None,
                height=30
            )

            self.indicadores[componente] = etiqueta

            self.add_widget(
                etiqueta
            )


        Clock.schedule_interval(
            self.actualizar,
            1
        )


        MONITOR.actualizar(
            "status",
            "ACTIVO"
        )


    def cambiar_estado(
        self,
        componente,
        estado
    ):
        """
        Actualiza un indicador.
        """

        if componente in self.indicadores:

            simbolo = "🟢" if estado else "🔴"

            texto = (
                f"{simbolo} "
                f"{componente}: "
                f"{'ON' if estado else 'OFF'}"
            )

            self.indicadores[
                componente
            ].text = texto



    def actualizar(self, dt):
        """
        Sincroniza estados.
        """

        datos = MONITOR.estado


    def activar_todo(self):
        """
        Marca todos los módulos activos.
        """

        for componente in self.indicadores:

            self.cambiar_estado(
                componente,
                True
            )
