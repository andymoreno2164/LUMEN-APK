"""
============================================================
💫 LUMEN OS
COMMAND PROGRESS
Progreso del Proyecto
Versión 2.1 Alpha
============================================================
"""

from consolaprincipal.command_formatter import CommandFormatter


class CommandProgress:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self, console):

        self.console = console
        self.formatter = CommandFormatter()

    # =====================================
    # EJECUTAR
    # =====================================

    def ejecutar(self, argumentos):

        self.formatter.titulo(
            "PROGRESO LUMEN OS"
        )

        obtener_estados = self.console.servicio(
            "obtener_estados"
        )

        progreso = self.console.servicio(
            "progreso"
        )

        if not obtener_estados or not progreso:

            self.formatter.error(
                "Servicios de progreso no disponibles."
            )

            return

        estados = obtener_estados()

        print()

        for estado, cantidad in estados.items():

            print(
                f"{estado:12}: {cantidad}"
            )

        print()

        print(
            "Progreso Total:",
            f"{progreso():.1f} %"
        )

        print()
