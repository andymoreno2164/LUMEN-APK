"""
============================================================
💫 LUMEN OS
RENDERER
Renderizador Oficial de la Terminal
Versión 3.0 Alpha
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

        self.renderizadores = {
            "NORMAL": self.render_normal,
            "DEBUG": self.render_debug,
            "MONITOR": self.render_monitor
        }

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
    # RENDER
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
    # CREAR OBJETO
    # =====================================

    def crear_objeto(

        self,

        texto,

        icono,

        color,

        estilo,

        animacion="typing",

        scroll=True

    ):

        obj = RenderObject()

        obj.texto = texto
        obj.icono = icono
        obj.color = color
        obj.estilo = estilo
        obj.animacion = animacion
        obj.scroll = scroll

        return obj

    # =====================================
    # NORMAL
    # =====================================

    def render_normal(self, evento):

        return self.crear_objeto(

            texto=evento.normal(),

            icono=evento.icono,

            color=evento.color,

            estilo="NORMAL"

        )

    # =====================================
    # DEBUG
    # =====================================

    def render_debug(self, evento):

        return self.crear_objeto(

            texto=evento.debug(),

            icono=evento.icono,

            color=evento.color,

            estilo="DEBUG",

            animacion="none"

        )

    # =====================================
    # MONITOR
    # =====================================

    def render_monitor(self, evento):

        texto = (

            f"[{evento.hora}] "

            f"{evento.modulo.upper()} "

            f"{evento.texto}"

        )

        return self.crear_objeto(

            texto=texto,

            icono=evento.icono,

            color=evento.color,

            estilo="MONITOR",

            animacion="none"

        )

    # =====================================
    # HEADER
    # =====================================

    def header(self):

        return self.headers.get(

            self.modo,

            ""

        )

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
