"""
============================================================
💫 LUMEN OS
COMMAND PARSER
Intérprete Oficial de Comandos
Versión 2.1 Alpha
============================================================
"""

import importlib
import io
from contextlib import redirect_stdout

from consolaprincipal.command_registry import (
    existe_comando,
    obtener_comando
)

print("=================================")
print("COMMAND PARSER CARGADO")
print(__file__)
print("=================================")


class CommandParser:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self, console):
        print("Constructor V2.1")

        self.console = console


    # =====================================
    # PROCESAR
    # =====================================

    def procesar(self, texto):

        texto = texto.strip()

        if not texto:
            return ""

        partes = texto.split()

        nombre = partes[0].lower()

        argumentos = partes[1:]


        if not existe_comando(nombre):

            return (
                "Comando no reconocido.\n"
                "Escriba 'ayuda' para ver los comandos."
            )


        informacion = obtener_comando(nombre)


        salida = io.StringIO()

        with redirect_stdout(salida):

            self.ejecutar(
                informacion,
                argumentos
            )


        return salida.getvalue()



    # =====================================
    # EJECUTAR COMANDO
    # =====================================

    def ejecutar(
        self,
        informacion,
        argumentos
    ):

        try:

            # ----------------------------
            # Datos del registro
            # ----------------------------

            modulo_nombre = informacion["comando"]
            clase_nombre = informacion["clase"]
            metodo_nombre = informacion["metodo"]


            # ----------------------------
            # Importar módulo
            # ----------------------------

            modulo = importlib.import_module(
                f"consolaprincipal.{modulo_nombre}"
            )


            # ----------------------------
            # Obtener clase
            # ----------------------------

            clase = getattr(
                modulo,
                clase_nombre
            )


            # ----------------------------
            # Crear instancia
            # ----------------------------

            objeto = clase(self.console)


            # ----------------------------
            # Obtener método
            # ----------------------------

            metodo = getattr(
                objeto,
                metodo_nombre
            )


            # ----------------------------
            # Ejecutar
            # ----------------------------

            metodo(argumentos)


        except Exception as error:

            print()

            print("=" * 60)
            print("ERROR AL EJECUTAR EL COMANDO")
            print("=" * 60)
            print(error)
            print()



# =====================================
# SELF TEST
# =====================================

if __name__ == "__main__":

    print(
        "Este módulo debe iniciarse desde ConsoleManager."
    )
