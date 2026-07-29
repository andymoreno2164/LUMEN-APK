"""
============================================================
💫 LUMEN OS
ANIMATION
Administrador de Animaciones
Versión 1.0 Alpha
============================================================
"""

from kivy.clock import Clock


class Animation:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        self.widget = None

        self.velocidad = 0.02

        self._evento = None

        self._texto = ""

        self._indice = 0

    # =====================================
    # CONECTAR
    # =====================================

    def conectar(self, widget):

        self.widget = widget

    # =====================================
    # VELOCIDAD
    # =====================================

    def set_velocidad(self, segundos):

        self.velocidad = segundos

    # =====================================
    # ESCRITURA NORMAL
    # =====================================

    def escribir(self, texto):

        if self.widget is None:

            return

        self.widget.text += texto

    # =====================================
    # EFECTO TYPEWRITER
    # =====================================

    def typing(self, texto):

        if self.widget is None:

            return

        self._texto = texto

        self._indice = 0

        if self._evento:

            self._evento.cancel()

        self._evento = Clock.schedule_interval(

            self._typing,

            self.velocidad

        )

    # =====================================
    # ESCRITURA INTERNA
    # =====================================

    def _typing(self, dt):

        if self._indice >= len(self._texto):

            self._evento.cancel()

            self._evento = None

            return

        self.widget.text += self._texto[self._indice]

        self._indice += 1

    # =====================================
    # LIMPIAR
    # =====================================

    def limpiar(self):

        if self.widget:

            self.widget.text = ""

    # =====================================
    # EJECUTAR
    # =====================================

    def ejecutar(self, render):

        if render.animacion == "typing":

            self.typing(render.texto + "\n")

        else:

            self.escribir(render.texto + "\n")