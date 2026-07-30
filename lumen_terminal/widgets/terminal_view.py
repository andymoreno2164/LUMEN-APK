"""
============================================================
💫 LUMEN TERMINAL
TERMINAL VIEW
Vista Principal de la Terminal
Versión 1.0 Alpha
============================================================
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock

from .terminal_output import TerminalOutput
from .terminal_input import TerminalInput
from .terminal_header import TerminalHeader
from .terminal_footer import TerminalFooter

from ..managers.cursor import Cursor
from ..render.monitor import MONITOR

from lumen_terminal.managers.output_manager import OutputManager
from lumen_io.output_redirect import OutputRedirect
from consolaprincipal.console_manager import ConsoleManager


class TerminalView(BoxLayout):
    """
    Contenedor principal de LUMEN Terminal.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"

        # Componentes
        self.header = TerminalHeader()
        self.output = TerminalOutput()
        self.input = TerminalInput()
        self.footer = TerminalFooter()

        # Cursor
        self.cursor = Cursor()

        # Administrador de salida
        self.output_manager = OutputManager()
        self.output_manager.conectar(self.output)

        # Redirigir print()
        self.redirect = OutputRedirect(self.output_manager)
        self.redirect.activar()

        # Consola principal
        self.console = ConsoleManager()

        # Construcción visual
        self.add_widget(self.header)
        self.add_widget(self.output)
        self.add_widget(self.input)
        self.add_widget(self.footer)

        # Mostrar bienvenida
        bienvenida = self.console.mostrar_bienvenida()

        if bienvenida:
            self.escribir(bienvenida)


        # Eventos
        self.input.bind(
            on_text_validate=self.ejecutar_comando
        )


        MONITOR.actualizar(
            "terminal_view",
            "ACTIVA"
        )


        Clock.schedule_interval(
            self.actualizar,
            1 / 30
        )


    def escribir(self, texto):
        """
        Envía texto a la salida.
        """

        self.output.agregar_linea(
            texto
        )


    def ejecutar_comando(self, instancia):
        """
        Procesa entrada del usuario.
        """

        comando = instancia.text.strip()

        if comando:

            self.escribir(
                f"> {comando}"
            )

            self.console.registrar_historial(
                comando
            )

            resultado = self.console.ejecutar_comando(
                comando
            )

            if resultado:
                self.escribir(resultado)

        instancia.text = ""


    def actualizar(self, dt):
        """
        Actualización de interfaz.
        """

        if self.cursor:

            MONITOR.actualizar(
                "cursor",
                "ACTIVO"
            )
