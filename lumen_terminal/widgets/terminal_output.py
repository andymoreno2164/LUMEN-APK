"""
============================================================
💫 LUMEN TERMINAL
TERMINAL OUTPUT
Panel de Salida de la Consola
Versión 1.0 Alpha
============================================================
"""

from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

from ..render.monitor import MONITOR


class TerminalOutput(ScrollView):
    """
    Área donde aparecen los mensajes
    de LUMEN Terminal.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.do_scroll_x = False
        self.do_scroll_y = True


        self.contenedor = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=4
        )

        self.contenedor.bind(
            minimum_height=self.contenedor.setter(
                "height"
            )
        )


        self.add_widget(
            self.contenedor
        )


        self.lineas = []


        MONITOR.actualizar(
            "output",
            "ACTIVO"
        )


    def agregar_linea(self, texto):
        """
        Agrega texto a la terminal.
        """

        self.lineas.append(texto)


        etiqueta = Label(
            text=texto,
            size_hint_y=None,
            height=30,
            halign="left",
            valign="middle"
        )


        etiqueta.bind(
            size=etiqueta.setter(
                "text_size"
            )
        )


        self.contenedor.add_widget(
            etiqueta
        )


        self.scroll_to(
            etiqueta
        )


    def limpiar(self):
        """
        Limpia la consola.
        """

        self.contenedor.clear_widgets()
        self.lineas.clear()


    def ultima_linea(self):
        """
        Devuelve último mensaje.
        """

        if self.lineas:
            return self.lineas[-1]

        return None
