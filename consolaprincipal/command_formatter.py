"""
============================================================
💫 LUMEN OS
COMMAND FORMATTER
Versión 1.0 Alpha
============================================================
"""


class CommandFormatter:


    # =====================================
    # LÍNEA
    # =====================================

    @staticmethod
    def linea():

        print("=" * 60)


    # =====================================
    # SEPARADOR
    # =====================================

    @staticmethod
    def separador():

        print("-" * 60)


    # =====================================
    # TÍTULO
    # =====================================

    @staticmethod
    def titulo(texto):

        print()

        CommandFormatter.linea()

        print(texto)

        CommandFormatter.linea()


    # =====================================
    # SUBTÍTULO
    # =====================================

    @staticmethod
    def subtitulo(texto):

        print()

        print(texto)

        CommandFormatter.separador()


    # =====================================
    # MENSAJE
    # =====================================

    @staticmethod
    def mensaje(texto):

        print(texto)


    # =====================================
    # ÉXITO
    # =====================================

    @staticmethod
    def exito(texto):

        print("✅", texto)


    # =====================================
    # ERROR
    # =====================================

    @staticmethod
    def error(texto):

        print("❌", texto)


    # =====================================
    # ADVERTENCIA
    # =====================================

    @staticmethod
    def advertencia(texto):

        print("⚠️", texto)


    # =====================================
    # LISTA
    # =====================================

    @staticmethod
    def lista(numero, texto):

        print(f"{numero}. {texto}")