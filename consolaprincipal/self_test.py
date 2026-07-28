"""
============================================================
💫 LUMEN OS
CONSOLE SELF TEST
Versión 1.0 Alpha
============================================================
"""

import importlib


MODULOS = [

    "console_manager",

    "command_registry",

    "command_parser",

    "command_formatter",

    "command_help",

    "command_list",

    "command_open",

    "command_search",

    "command_status",

    "command_progress",

    "command_next",

    "command_manager",

    "command_history"

]


class SelfTest:


    # =====================================
    # EJECUTAR
    # =====================================

    def ejecutar(self):

        print("=" * 60)
        print("💫 LUMEN OS")
        print("CONSOLE SELF TEST")
        print("=" * 60)

        correctos = 0

        errores = 0


        for modulo in MODULOS:

            try:

                importlib.import_module(modulo)

                print(
                    "✅",
                    modulo
                )

                correctos += 1

            except Exception as error:

                print(
                    "❌",
                    modulo
                )

                print(
                    error
                )

                errores += 1


        print()

        print("=" * 60)

        print(
            "Correctos:",
            correctos
        )

        print(
            "Errores:",
            errores
        )

        print("=" * 60)


if __name__ == "__main__":

    SelfTest().ejecutar()