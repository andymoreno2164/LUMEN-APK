"""
============================================================
💫 LUMEN OS
COMMAND SEARCH
Versión 2.0 Alpha
============================================================
"""

from consolaprincipal.blueprint.guide_blueprint import BLUEPRINT_GUIDE
from consolaprincipal.command_formatter import CommandFormatter


class CommandSearch:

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
                "Debe indicar un texto a buscar."
            )

            print()
            print("Ejemplos:")
            print("buscar kernel")
            print("buscar memory")
            print("buscar agent")

            return

        texto = " ".join(argumentos).lower()

        self.buscar(texto)

    # =====================================
    # BUSCAR
    # =====================================

    def buscar(self, texto):

        formatter = CommandFormatter()

        formatter.titulo(
            "RESULTADOS DE BÚSQUEDA"
        )

        encontrados = 0

        # ----------------------------
        # Buscar en Managers
        # ----------------------------

        for manager in self.console.master_blueprint["core"]:

            for archivo in manager["archivos"]:

                if (
                    texto in archivo["archivo"].lower()
                    or texto in archivo["descripcion"].lower()
                    or texto in archivo["id"].lower()
                ):

                    print(
                        manager["nombre"],
                        "->",
                        archivo["archivo"]
                    )

                    print(
                        "ID          :",
                        archivo["id"]
                    )

                    print(
                        "Estado      :",
                        archivo["estado"]
                    )

                    print(
                        "Descripción :",
                        archivo["descripcion"]
                    )

                    print()

                    encontrados += 1

        # ----------------------------
        # Buscar Blueprints
        # ----------------------------

        for blueprint in BLUEPRINT_GUIDE:

            if (
                texto in blueprint["nombre"].lower()
                or texto in blueprint["archivo"].lower()
                or texto in blueprint["descripcion"].lower()
            ):

                print(
                    "BLUEPRINT ->",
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

                print()

                encontrados += 1

        if encontrados == 0:

            formatter.advertencia(
                "No se encontraron resultados."
            )

        else:

            print(
                "Resultados encontrados:",
                encontrados
            )
