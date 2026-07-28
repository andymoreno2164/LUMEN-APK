"""
============================================================
💫 LUMEN OS
COMMAND MANAGER
Versión 2.0 Alpha
============================================================
"""

from consolaprincipal.command_formatter import CommandFormatter


class CommandManager:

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
                "Debe indicar un Manager."
            )

            print()
            print("Ejemplo:")
            print("manager kernel")
            print("manager memory")
            print("manager scanner")

            return

        nombre = argumentos[0].upper()

        self.mostrar_manager(nombre)

    # =====================================
    # MOSTRAR MANAGER
    # =====================================

    def mostrar_manager(self, nombre):

        formatter = CommandFormatter()

        for manager in self.console.master_blueprint["core"]:

            if manager["nombre"] == nombre:

                formatter.titulo(nombre)

                print()

                for archivo in manager["archivos"]:

                    print(
                        archivo["estado"],
                        archivo["id"],
                        archivo["archivo"]
                    )

                    print(
                        "   ",
                        archivo["descripcion"]
                    )

                    print()

                return

        formatter.error(
            "Manager no encontrado."
        )
