"""
============================================================
💫 LUMEN OS
COMMAND OPEN
Versión 2.0 Alpha
============================================================
"""

from consolaprincipal.command_formatter import CommandFormatter


class CommandOpen:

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

        if not argumentos:

            formatter.error(
                "Debe indicar un Blueprint."
            )

            print()
            print("Ejemplos:")
            print("abrir kernel")
            print("abrir memory")
            print("abrir scanner")

            return

        nombre = argumentos[0].upper()

        self.abrir_blueprint(nombre)

    # =====================================
    # ABRIR BLUEPRINT
    # =====================================

    def abrir_blueprint(self, nombre):

        formatter = CommandFormatter()

        for blueprint in self.console.blueprint_guide:

            if blueprint["nombre"] == nombre:

                formatter.titulo(
                    blueprint["nombre"]
                )

                print()

                print(
                    "Archivo:"
                )

                print(
                    blueprint["archivo"]
                )

                print()

                print(
                    "Descripción:"
                )

                print(
                    blueprint["descripcion"]
                )

                return

        formatter.error(
            "Blueprint no encontrado."
        )
