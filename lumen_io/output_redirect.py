"""
============================================================
💫 LUMEN OS
OUTPUT REDIRECT
Capturador de salida de consola
Versión 1.0 Alpha
============================================================
"""

import sys


class OutputRedirect:

    def __init__(self, io):

        self.io = io
        self.buffer = ""


    # =====================================
    # ESCRITURA
    # =====================================

    def write(self, texto):

        self.buffer += texto

        if "\n" in self.buffer:

            lineas = self.buffer.split("\n")

            for linea in lineas[:-1]:

                if linea.strip():

                    self.io.write(linea)

            self.buffer = lineas[-1]


    # =====================================
    # LIMPIEZA
    # =====================================

    def flush(self):

        if self.buffer.strip():

            self.io.write(self.buffer)

        self.buffer = ""


    # =====================================
    # ACTIVAR
    # =====================================

    def activar(self):

        sys.stdout = self


    # =====================================
    # DESACTIVAR
    # =====================================

    def desactivar(self):

        sys.stdout = sys.__stdout__
