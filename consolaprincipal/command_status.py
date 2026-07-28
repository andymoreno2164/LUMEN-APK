"""
============================================================
💫 LUMEN OS
COMMAND STATUS
Versión 2.1 Alpha
============================================================
"""

from consolaprincipal.command_formatter import CommandFormatter


class CommandStatus:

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
            "ESTADO GENERAL"
        )

        servicio = self.console.servicio(
            "mostrar_estado"
        )

        if servicio:

            servicio()

        else:

            self.formatter.error(
                "Servicio 'mostrar_estado' no disponible."
            )
