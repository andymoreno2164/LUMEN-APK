"""
============================================================
💫 LUMEN OS
COMMAND HISTORY
Versión 2.1 Alpha
============================================================
"""

from consolaprincipal.command_formatter import CommandFormatter


class CommandHistory:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self, console):

        self.console = console

    # =====================================
    # EJECUTAR
    # =====================================

    def ejecutar(self, argumentos):

        formatter = CommandFormatter()

        formatter.titulo(
            "HISTORIAL DE COMANDOS"
        )

        historial = self.console.historial

        if not historial:

            formatter.advertencia(
                "No existen comandos registrados."
            )

            return

        print()

        for numero, registro in enumerate(
            historial,
            start=1
        ):

            # Hoy el historial guarda texto...
            if isinstance(registro, str):

                print(
                    f"{numero:03} - {registro}"
                )

            # ...mañana podrá guardar diccionarios
            elif isinstance(registro, dict):

                print(
                    f'{registro["id"]:03} - '
                    f'{registro["comando"]} '
                    f'[{registro["estado"]}]'
                )

        print()

        print(
            "Total:",
            len(historial)
        )
