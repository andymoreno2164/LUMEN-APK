"""
============================================================
💫 LUMEN OS
CURSOR
Cursor Inteligente de la Terminal
Versión 2.0 Alpha
============================================================
"""

from kivy.clock import Clock


class Cursor:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        # Prompt
        self.prompt = "💫 LUMEN ✨️ > "

        # Símbolo del cursor
        self.cursor = "█"

        # Estado
        self.visible = True
        self.focus = True
        self.enabled = True

        # Posición
        self.position = 0

        # Velocidad de parpadeo
        self.intervalo = 0.5

        # Widget conectado
        self.widget = None

        # Evento de Kivy
        self._evento = None

    # =====================================
    # CONECTAR WIDGET
    # =====================================

    def conectar(self, widget):

        self.widget = widget

    # =====================================
    # PROMPT
    # =====================================

    def set_prompt(self, texto):

        self.prompt = texto

    def get_prompt(self):

        return self.prompt

    # =====================================
    # CURSOR
    # =====================================

    def set_cursor(self, simbolo):

        self.cursor = simbolo

    def get_cursor(self):

        return self.cursor

    # =====================================
    # POSICIÓN
    # =====================================

    def mover_inicio(self):

        self.position = 0

    def mover_fin(self, texto):

        self.position = len(texto)

    def mover_izquierda(self):

        if self.position > 0:

            self.position -= 1

    def mover_derecha(self, texto):

        if self.position < len(texto):

            self.position += 1

    # =====================================
    # VISIBILIDAD
    # =====================================

    def mostrar(self):

        self.visible = True

    def ocultar(self):

        self.visible = False

    # =====================================
    # FOCUS
    # =====================================

    def activar(self):

        self.focus = True

    def desactivar(self):

        self.focus = False

    # =====================================
    # VELOCIDAD
    # =====================================

    def set_intervalo(self, segundos):

        self.intervalo = segundos

        if self._evento:

            self.detener()
            self.iniciar()

    # =====================================
    # RENDER
    # =====================================

    def render(self, texto=""):

        if not self.focus:

            return self.prompt + texto

        if self.visible:

            return (
                self.prompt +
                texto +
                self.cursor
            )

        return self.prompt + texto

    # =====================================
    # PARPADEO
    # =====================================

    def _toggle(self, dt):

        if not self.enabled:

            return

        self.visible = not self.visible

    # =====================================
    # INICIAR
    # =====================================

    def iniciar(self):

        if self._evento is None:

            self._evento = Clock.schedule_interval(

                self._toggle,

                self.intervalo

            )

    # =====================================
    # DETENER
    # =====================================

    def detener(self):

        if self._evento:

            self._evento.cancel()

            self._evento = None

    # =====================================
    # HABILITAR
    # =====================================

    def habilitar(self):

        self.enabled = True

    # =====================================
    # DESHABILITAR
    # =====================================

    def deshabilitar(self):

        self.enabled = False

    # =====================================
    # ESTADO
    # =====================================

    def estado(self):

        return {

            "prompt": self.prompt,

            "cursor": self.cursor,

            "visible": self.visible,

            "focus": self.focus,

            "enabled": self.enabled,

            "position": self.position,

            "intervalo": self.intervalo

        }