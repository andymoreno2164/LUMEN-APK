"""
============================================================
💫 LUMEN OS
TERMINAL CORE
Núcleo de la Terminal Inteligente
Versión 1.1 Alpha
============================================================
"""

from ..managers.mode_manager import ModeManager
from ..managers.output_manager import OutputManager
from ..managers.input_manager import InputManager
from ..managers.history import HistoryManager
from ..managers.cursor import LumenCursor

from ..render.renderer import Renderer
from ..render.monitor import MONITOR
from ..render.debug import DEBUG


class LumenTerminal:
    """
    Motor principal de LUMEN Terminal.
    Coordina entrada, salida, render y modos.
    """


    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        self.output = OutputManager()

        self.input = InputManager()

        self.history = HistoryManager()

        self.cursor = LumenCursor()

        self.renderer = Renderer()

        self.mode = ModeManager()


        self.view = None

        self.activa = False


        MONITOR.actualizar(
            "terminal",
            "CREADA"
        )


    # =====================================
    # CONECTAR TERMINAL VIEW
    # =====================================

    def conectar_view(self, view):

        self.view = view


        self.output.conectar(
            view.output
        )


        self.input.conectar(
            view.input
        )


        self.cursor.conectar(
            view.input
        )


        MONITOR.actualizar(
            "widgets",
            "CONECTADOS"
        )


    # =====================================
    # INICIAR
    # =====================================

    def iniciar(self):

        try:

            self.renderer.iniciar()

        except Exception as e:

            DEBUG.capturar_error(e)


        self.cursor.iniciar()


        self.activa = True


        self.output.system(
            "Inicializando LUMEN Terminal..."
        )


        self.output.ok(
            "Terminal lista."
        )


        MONITOR.actualizar(
            "terminal",
            "ACTIVA"
        )


    # =====================================
    # ESCRITURA
    # =====================================

    def write(self, texto):

        self.output.lumen(texto)


    def system(self, texto):

        self.output.system(texto)


    def error(self, texto):

        self.output.error(texto)


    def warning(self, texto):

        self.output.warning(texto)


    def ok(self, texto):

        self.output.ok(texto)


    def ia(self, texto):

        self.output.ia(texto)


    # =====================================
    # ENTRADA
    # =====================================

    def read(self):

        comando = self.input.leer()


        if comando:

            self.history.agregar(
                comando
            )


        return comando


    # =====================================
    # MODOS
    # =====================================

    def modo_normal(self):

        self.mode.normal()


    def modo_debug(self):

        self.mode.debug()


    def modo_monitor(self):

        self.mode.monitor()


    # =====================================
    # LIMPIAR
    # =====================================

    def clear(self):

        self.output.limpiar()


    # =====================================
    # ESTADO
    # =====================================

    def estado(self):

        return {

            "terminal":
                "ACTIVA"
                if self.activa
                else "DETENIDA",

            "modo":
                self.mode.estado()
                if hasattr(
                    self.mode,
                    "estado"
                )
                else "NORMAL",

            "monitor":
                MONITOR.reporte()

        }


    # =====================================
    # CERRAR
    # =====================================

    def detener(self):

        self.cursor.detener()

        self.activa = False


        MONITOR.actualizar(
            "terminal",
            "DETENIDA"
        )


        self.output.warning(
            "Terminal cerrada."
        )