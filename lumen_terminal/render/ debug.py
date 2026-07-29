"""
============================================================
💫 LUMEN OS
DEBUG SYSTEM
Sistema de Diagnóstico y Depuración
Versión 1.0 Alpha
============================================================
"""

import traceback
from datetime import datetime


class LumenDebug:
    """
    Sistema central de debug de LUMEN OS.
    """

    def __init__(self):
        self.nombre = "Debug Core"
        self.logs = []
        self.activo = True


    def mensaje(self, texto, nivel="INFO"):
        """
        Registra mensajes del sistema.
        """

        registro = {
            "fecha": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "nivel": nivel,
            "mensaje": texto
        }

        self.logs.append(registro)

        print(
            f"[{nivel}] {texto}"
        )

        return registro


    def info(self, texto):
        return self.mensaje(texto, "INFO")


    def warning(self, texto):
        return self.mensaje(texto, "WARNING")


    def error(self, texto):
        return self.mensaje(texto, "ERROR")


    def capturar_error(self, error):
        """
        Captura excepciones completas.
        """

        detalle = traceback.format_exc()

        return self.error(
            f"{error}\n{detalle}"
        )


    def limpiar(self):
        """
        Limpia historial de logs.
        """
        self.logs.clear()


    def obtener_logs(self):
        """
        Retorna registros actuales.
        """
        return self.logs


    def estado(self):
        return {
            "modulo": self.nombre,
            "activo": self.activo,
            "errores": len(
                [
                    x for x in self.logs
                    if x["nivel"] == "ERROR"
                ]
            ),
            "logs": len(self.logs)
        }



# Instancia global
DEBUG = LumenDebug()