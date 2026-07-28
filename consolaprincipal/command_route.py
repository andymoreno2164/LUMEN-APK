"""
============================================================
💫 LUMEN OS
COMMAND ROUTE
Ruta Oficial del Proyecto
Versión 1.0 Alpha
============================================================
"""

from consolaprincipal.command_formatter import CommandFormatter


class CommandRoute:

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
            "RUTA OFICIAL DE DESARROLLO"
        )

        ruta = [

            "KERNEL",
            "SCANNER",
            "MEMORY",
            "CHAT",
            "KNOWLEDGE",
            "IDENTITY",
            "STORAGE",
            "PLUGIN",
            "CLOUD",
            "SECURITY",
            "SYSTEM",
            "SELF_TEST",
            "AGENT",
            "FUTURE"

        ]

        print()

        for numero, manager in enumerate(ruta, start=1):

            print(
                f"{numero:02}. {manager}"
            )

        print()

        print(
            "Total Managers:",
            len(ruta)
        )

        print()
