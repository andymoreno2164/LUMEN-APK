"""
============================================================
💫 LUMEN OS  console_io.py
CONSOLE IO
Interfaz Base de Entrada / Salida
Versión 1.0 Alpha
============================================================
"""


class ConsoleIO:
    """
    Clase base para cualquier interfaz de consola.

    Termux
    Android (Kivy)
    Windows
    Linux
    Web
    """

    # =====================================
    # LEER ENTRADA
    # =====================================

    def read(self):
        """
        Devuelve el comando escrito por el usuario.
        """

        raise NotImplementedError(
            "El método read() debe implementarse."
        )

    # =====================================
    # ESCRIBIR SALIDA
    # =====================================

    def write(self, texto):
        """
        Muestra un mensaje al usuario.
        """

        raise NotImplementedError(
            "El método write() debe implementarse."
        )

    # =====================================
    # LIMPIAR PANTALLA
    # =====================================

    def clear(self):
        """
        Limpia la interfaz.
        """

        pass

    # =====================================
    # MOSTRAR ERROR
    # =====================================

    def error(self, texto):

        self.write(f"[ERROR] {texto}")

    # =====================================
    # MOSTRAR AVISO
    # =====================================

    def warning(self, texto):

        self.write(f"[AVISO] {texto}")

    # =====================================
    # MOSTRAR INFORMACIÓN
    # =====================================

    def info(self, texto):

        self.write(texto)
