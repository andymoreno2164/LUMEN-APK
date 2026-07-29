"""
============================================================
💫 LUMEN OS
MODE MANAGER
Administrador de Modos de la Terminal
Versión 1.0 Alpha
============================================================
"""


class ModeManager:

    # =====================================
    # MODOS DISPONIBLES
    # =====================================

    NORMAL = "NORMAL"

    DEBUG = "DEBUG"

    MONITOR = "MONITOR"

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        self._modo = self.NORMAL

    # =====================================
    # CAMBIAR MODO
    # =====================================

    def cambiar(self, modo):

        modo = modo.upper()

        if modo not in (
            self.NORMAL,
            self.DEBUG,
            self.MONITOR
        ):
            raise ValueError(
                f"Modo inválido: {modo}"
            )

        self._modo = modo

    # =====================================
    # ATAJOS
    # =====================================

    def normal(self):

        self._modo = self.NORMAL

    def debug(self):

        self._modo = self.DEBUG

    def monitor(self):

        self._modo = self.MONITOR

    # =====================================
    # CONSULTAS
    # =====================================

    def obtener(self):

        return self._modo

    def es_normal(self):

        return self._modo == self.NORMAL

    def es_debug(self):

        return self._modo == self.DEBUG

    def es_monitor(self):

        return self._modo == self.MONITOR

    # =====================================
    # LISTA DE MODOS
    # =====================================

    def disponibles(self):

        return [
            self.NORMAL,
            self.DEBUG,
            self.MONITOR
        ]

    # =====================================
    # DICCIONARIO
    # =====================================

    def to_dict(self):

        return {
            "modo": self._modo,
            "disponibles": self.disponibles()
        }

    # =====================================
    # REPRESENTACIÓN
    # =====================================

    def __str__(self):

        return self._modo