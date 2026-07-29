"""
============================================================
💫 LUMEN OS
TERMINAL STATE
Estado Interno de la Terminal
Versión 1.0 Alpha
============================================================
"""


class TerminalState:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        # Estado
        self.activa = False

        self.modo = "NORMAL"

        # Prompt
        self.prompt = "💫 LUMEN ✨️ > "

        # Cursor
        self.cursor_visible = True

        self.cursor_posicion = 0

        # Salida
        self.auto_scroll = True

        self.lineas = 0

        # Entrada
        self.comando_actual = ""

        # Historial
        self.historial = []

        self.historial_index = -1

        # Render
        self.ultima_salida = None

        # Sistema
        self.kernel = False

        self.ia = False

        self.monitor = False

        # Información
        self.version = "1.0 Alpha"

    # =====================================
    # INICIAR
    # =====================================

    def iniciar(self):

        self.activa = True

    # =====================================
    # DETENER
    # =====================================

    def detener(self):

        self.activa = False

    # =====================================
    # CAMBIAR MODO
    # =====================================

    def cambiar_modo(self, modo):

        self.modo = modo.upper()

    # =====================================
    # HISTORIAL
    # =====================================

    def agregar_historial(self, comando):

        self.historial.append(comando)

        self.historial_index = len(self.historial)

    # =====================================
    # LIMPIAR
    # =====================================

    def limpiar(self):

        self.lineas = 0

        self.comando_actual = ""

        self.ultima_salida = None

    # =====================================
    # DICCIONARIO
    # =====================================

    def to_dict(self):

        return {
            "activa": self.activa,
            "modo": self.modo,
            "prompt": self.prompt,
            "cursor_visible": self.cursor_visible,
            "cursor_posicion": self.cursor_posicion,
            "auto_scroll": self.auto_scroll,
            "lineas": self.lineas,
            "comando_actual": self.comando_actual,
            "historial": self.historial,
            "historial_index": self.historial_index,
            "kernel": self.kernel,
            "ia": self.ia,
            "monitor": self.monitor,
            "version": self.version
        }