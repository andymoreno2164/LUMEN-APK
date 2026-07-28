"""
============================================================
💫 LUMEN OS.  termux_io.py
TERMUX IO
Entrada / Salida para Terminal
Versión 1.0 Alpha
============================================================
"""

import os

from .console_io import ConsoleIO


class TermuxIO(ConsoleIO):

    # =====================================
    # LEER ENTRADA
    # =====================================

    def read(self):

        return input("\nLUMEN > ").strip()

    # =====================================
    # ESCRIBIR SALIDA
    # =====================================

    def write(self, texto):

        print(texto)

    # =====================================
    # LIMPIAR PANTALLA
    # =====================================

    def clear(self):

        os.system("clear")

    # =====================================
    # ERROR
    # =====================================

    def error(self, texto):

        print(f"\n❌ ERROR: {texto}")

    # =====================================
    # AVISO
    # =====================================

    def warning(self, texto):

        print(f"\n⚠ {texto}")

    # =====================================
    # INFORMACIÓN
    # =====================================

    def info(self, texto):

        print(texto)
