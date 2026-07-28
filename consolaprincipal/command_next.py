"""
============================================================
💫 LUMEN OS
COMMAND NEXT
Siguiente Objetivo
Versión 2.1 Alpha
============================================================
"""

from consolaprincipal.command_formatter import CommandFormatter


class CommandNext:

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
            "SIGUIENTE OBJETIVO"
        )

        servicio = self.console.servicio(
            "siguiente_objetivo"
        )

        if not servicio:

            self.formatter.error(
                "Servicio 'siguiente_objetivo' no disponible."
            )

            return

        objetivo = servicio()

        if objetivo is None:

            self.formatter.advertencia(
                "No existen objetivos pendientes."
            )

            return

        print()

        print(
            "Manager :",
            objetivo["manager"]
        )

        print(
            "Archivo :",
            objetivo["archivo"]
        )

        print(
            "ID      :",
            objetivo["id"]
        )

        print(
            "Estado  :",
            objetivo.get("estado", "")
        )

        print()

        print("Descripción:")

        print(
            objetivo["descripcion"]
        )

        if objetivo.get("version"):

            print()

            print(
                "Versión :",
                objetivo["version"]
            )

        if objetivo.get("autor"):

            print(
                "Autor   :",
                objetivo["autor"]
            )

        dependencias = objetivo.get(
            "dependencias", []
        )

        if dependencias:

            print()

            print("Dependencias:")

            for dependencia in dependencias:

                print(
                    " -",
                    dependencia
                )

        print()
