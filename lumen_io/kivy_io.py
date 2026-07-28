"""
============================================================
💫 LUMEN OS
KIVY IO
Entrada / Salida para Kivy
Versión 1.1 Alpha
============================================================
"""

from .console_io import ConsoleIO


class KivyIO(ConsoleIO):

    def __init__(self):

        self.output = None
        self.input = None


    # =====================================
    # ASIGNAR WIDGETS
    # =====================================

    def set_output(self, widget):

        self.output = widget


    def set_input(self, widget):

        self.input = widget


    # =====================================
    # LEER
    # =====================================

    def read(self):

        if self.input is None:

            return ""


        comando = self.input.text.strip()

        self.input.text = ""

        return comando


    # =====================================
    # ESCRIBIR
    # =====================================

    def write(self, texto):

        if self.output is None:

            return


        actual = self.output.text

        self.output.text = (
            actual +
            str(texto) +
            "\n"
        )


    # =====================================
    # LIMPIAR
    # =====================================

    def clear(self):

        if self.output:

            self.output.text = ""


    # =====================================
    # MENSAJES
    # =====================================

    def error(self, texto):

        self.write(
            f"❌ ERROR: {texto}"
        )


    def warning(self, texto):

        self.write(
            f"⚠ {texto}"
        )


    def info(self, texto):

        self.write(texto)
