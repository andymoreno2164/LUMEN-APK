"""
============================================================
💫 LUMEN OS
RENDERER
Renderizador Oficial de la Terminal
Versión 2.0 Alpha
============================================================
"""

from ..terminal_event import TerminalEvent
from ..render_object import RenderObject


class Renderer:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        self.modo = "NORMAL"

        # Renderizadores
        self.renderizadores = {
            "NORMAL": self.render_normal,
            "DEBUG": self.render_debug,
            "MONITOR": self.render_monitor
        }

        # Cabeceras
        self.headers = {
            "NORMAL": (
                "══════════════════════════════════════════════════════\n"
                "                 💫 LUMEN OS\n"
                "              MASTER CONSOLE\n"
                "══════════════════════════════════════════════════════"
            ),

            "DEBUG": (
                "══════════════════════════════════════════════════════\n"
                "           💫 LUMEN OS • MASTER CONSOLE\n"
                "                  MODO DEBUG\n"
                "══════════════════════════════════════════════════════"
            ),

            "MONITOR": (
                "══════════════════════════════════════════════════════\n"
                "           💫 LUMEN OS • SYSTEM MONITOR\n"
                "══════════════════════════════════════════════════════"
            )
        }

        # Prompts
        self.prompts = {
            "NORMAL": "💫 LUMEN ✨️ > ",
            "DEBUG": "💻 DEBUG ✨️ > ",
            "MONITOR": "📊 MONITOR ✨️ > "
        }

    # =====================================
    # MODO
    # =====================================

    def set_mode(self, modo):

        self.modo = modo.upper()

    def get_mode(self):

        return self.modo

    # =====================================
    # RENDERIZAR
    # =====================================

    def render(self, evento):

        if not isinstance(evento, TerminalEvent):

            raise TypeError(
                "Se esperaba un TerminalEvent."
            )

        renderizador = self.renderizadores.get(
            self.modo,
            self.render_normal
        )

        return renderizador(evento)

    # =====================================
    # NORMAL
    # =====================================

    def render_normal(self, evento):

        obj = RenderObject()

        obj.texto = evento.normal()

        obj.estilo = evento.tipo

        obj.animacion = "typing"

        obj.scroll = True

        return obj

    # =====================================
    # DEBUG
    # =====================================

    def render_debug(self, evento):

        obj = RenderObject()

        obj.texto = evento.debug()

        obj.estilo = "DEBUG"

        obj.animacion = "none"

        obj.scroll = True

        return obj

    # =====================================
    # MONITOR
    # =====================================

    def render_monitor(self, evento):

        obj = RenderObject()

        obj.texto = (
            f"[{evento.hora}] "
            f"{evento.modulo.upper()} "
            f"{evento.texto}"
        )

        obj.estilo = "MONITOR"

        obj.animacion = "none"

        obj.scroll = True

        return obj

    # =====================================
    # CABECERA
    # =====================================

    def header(self):

        return self.headers.get(self.modo, "")

    # =====================================
    # PROMPT
    # =====================================

    def prompt(self):

        return self.prompts.get(
            self.modo,
            "💫 LUMEN ✨️ > "
        )

    # =====================================
    # SEPARADOR
    # =====================================

    def separator(self):

        return (
            "\n"
            "──────────────────────────────────────────────────────\n"
        )
