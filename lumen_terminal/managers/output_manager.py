"""
============================================================
💫 LUMEN OS
OUTPUT MANAGER
Administrador Oficial de Salida
Versión 2.0 Alpha
============================================================
"""

from ..terminal_event import TerminalEvent
from ..render.renderer import Renderer
from ..terminal_logger import TerminalLogger


class OutputManager:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        self.widget = None

        self.renderer = Renderer()

        self.logger = TerminalLogger()

    # =====================================
    # CONECTAR WIDGET
    # =====================================

    def conectar(self, widget):

        self.widget = widget
    # =====================================
    # WRITE (COMPATIBILIDAD CON print)
    # =====================================

    def write(self, texto):

        if self.widget:

            self.widget.agregar_linea(texto)

    # =====================================
    # ESCRIBIR
    # =====================================

    def escribir(self, evento):

        if not isinstance(evento, TerminalEvent):

            raise TypeError(
                "Se esperaba un TerminalEvent."
            )

        # Registrar el evento
        self.logger.registrar(evento)

        # Renderizar
        render = self.renderer.render(evento)

        if self.widget is None:

            return render

        # Mostrar
        self.widget.agregar_linea(render.texto)

        # Scroll automático

            

        return render

    # =====================================
    # LIMPIAR
    # =====================================

    def limpiar(self):

        if self.widget:

            self.widget.limpiar()

    # =====================================
    # CABECERA
    # =====================================

    def mostrar_header(self):

        if self.widget:

            self.widget.agregar_linea(
                self.renderer.header()
)

    # =====================================
    # CAMBIAR MODO
    # =====================================

    def set_mode(self, modo):

        self.renderer.set_mode(modo)

    # =====================================
    # PROMPT
    # =====================================

    def prompt(self):

        return self.renderer.prompt()

    # =====================================
    # LOGGER
    # =====================================

    def logger_eventos(self):

        return self.logger
