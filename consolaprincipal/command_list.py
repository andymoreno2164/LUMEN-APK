"""
============================================================
💫 LUMEN OS
COMMAND LIST
Versión 2.0 Alpha
============================================================
"""

from consolaprincipal.command_registry import obtener_comandos
from consolaprincipal.command_formatter import CommandFormatter


class CommandList:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self, console):

        self.console = console

    # =====================================
    # EJECUTAR
    # =====================================

    def ejecutar(self, argumentos):

        if not argumentos:

            self.listar_blueprints()
            return

        opcion = argumentos[0].lower()

        if opcion == "blueprints":

            self.listar_blueprints()

        elif opcion == "comandos":

            self.listar_comandos()

        elif opcion == "managers":

            self.listar_managers()

        else:

            formatter = CommandFormatter()

            formatter.error(
                "Opción no válida."
            )

    # =====================================
    # LISTAR BLUEPRINTS
    # =====================================

    def listar_blueprints(self):

        formatter = CommandFormatter()

        formatter.titulo(
            "BLUEPRINT GUIDE"
        )

        for blueprint in self.console.blueprint_guide:

            print(
                blueprint["id"],
                "-",
                blueprint["nombre"]
            )

            print(
                "Archivo     :",
                blueprint["archivo"]
            )

            print(
                "Descripción :",
                blueprint["descripcion"]
            )

            formatter.linea()

    # =====================================
    # LISTAR COMANDOS
    # =====================================

    def listar_comandos(self):

        formatter = CommandFormatter()

        formatter.titulo(
            "COMANDOS"
        )

        comandos = obtener_comandos()

        for nombre in sorted(comandos):

            print(
                nombre,
                "-",
                comandos[nombre]["descripcion"]
            )

    # =====================================
    # LISTAR MANAGERS
    # =====================================

    def listar_managers(self):

        formatter = CommandFormatter()

        formatter.titulo(
            "MANAGERS"
        )

        for manager in self.console.master_blueprint["core"]:

            print(
                manager["nombre"]
            )
