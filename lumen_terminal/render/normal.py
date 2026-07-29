"""
============================================================
💫 LUMEN OS
NORMAL UTILITIES
Funciones Generales del Sistema
Versión 1.0 Alpha
============================================================
"""

import os
import json
from datetime import datetime


class LumenNormal:
    """
    Herramientas básicas compartidas por LUMEN OS.
    """

    def __init__(self):
        self.nombre = "Normal Core"


    def fecha_actual(self):
        """
        Retorna fecha y hora del sistema.
        """
        return datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )


    def existe(self, ruta):
        """
        Verifica si existe un archivo o carpeta.
        """
        return os.path.exists(ruta)


    def crear_directorio(self, ruta):
        """
        Crea carpetas necesarias.
        """
        if not os.path.exists(ruta):
            os.makedirs(ruta)

        return True


    def guardar_json(self, ruta, datos):
        """
        Guarda información JSON.
        """
        with open(
            ruta,
            "w",
            encoding="utf-8"
        ) as archivo:
            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

        return True


    def cargar_json(self, ruta):
        """
        Lee archivos JSON.
        """
        if not self.existe(ruta):
            return {}

        with open(
            ruta,
            "r",
            encoding="utf-8"
        ) as archivo:
            return json.load(archivo)


    def limpiar_texto(self, texto):
        """
        Normaliza texto.
        """
        return texto.strip()


    def estado(self):
        return {
            "modulo": self.nombre,
            "estado": "activo",
            "hora": self.fecha_actual()
        }



# Instancia global
NORMAL = LumenNormal()