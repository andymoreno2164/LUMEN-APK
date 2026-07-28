"""
============================================================
💫 LUMEN OS
COMMAND HELP
Versión 2.0 Alpha
============================================================
"""

from consolaprincipal.command_registry import (
    obtener_comandos,
    obtener_comando
)

from consolaprincipal.command_formatter import (
    CommandFormatter
)


class CommandHelp:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self, console):

        self.console = console

    # =====================================
    # EJECUTAR
    # =====================================

    def ejecutar(self, argumentos):

        if argumentos:

            self.ayuda_comando(argumentos[0])

        else:

            self.ayuda_general()

    # =====================================
    # AYUDA GENERAL
    # =====================================

    def ayuda_general(self):

        formatter = CommandFormatter()

        formatter.titulo("COMANDOS DISPONIBLES")

        comandos = obtener_comandos()

        for nombre in sorted(comandos):

            comando = comandos[nombre]

            print(nombre)
            print("   ", comando["descripcion"])
            print()

    # =====================================
    # AYUDA ESPECÍFICA
    # =====================================

    def ayuda_comando(self, nombre):

        formatter = CommandFormatter()

        comando = obtener_comando(nombre)

        if comando is None:

            formatter.error("Comando no encontrado.")

            return

        formatter.titulo(comando["nombre"].upper())

        print("ID:", comando["id"])
        print("Descripción:", comando["descripcion"])
        print("Categoría:", comando["categoria"])
        print("Estado:", comando["estado"])
        print("Versión:", comando["version"])
        print("Permisos:", comando["permisos"])

        print()
        print("Ejemplos:")

        for ejemplo in comando["ejemplos"]:

            print("  •", ejemplo)
