"""
============================================================
💫 LUMEN OS
TERMINAL EVENT
Modelo Oficial de Evento
Versión 1.0 Alpha
============================================================
"""

from datetime import datetime


class TerminalEvent:

    # =====================================
    # CREAR EVENTO
    # =====================================

    _contador = 0

    def __init__(
        self,
        tipo,
        texto,
        modulo="terminal",
        nivel="INFO",
        datos=None
    ):

        TerminalEvent._contador += 1

        ahora = datetime.now()

        self.id = TerminalEvent._contador

        self.fecha = ahora.strftime("%Y-%m-%d")

        self.hora = ahora.strftime("%H:%M:%S")

        self.timestamp = ahora

        self.tipo = tipo

        self.nivel = nivel

        self.modulo = modulo

        self.texto = texto

        self.datos = datos if datos else {}

        self.visible = True

    # =====================================
    # DICCIONARIO
    # =====================================

    def to_dict(self):

        return {
            "id": self.id,
            "fecha": self.fecha,
            "hora": self.hora,
            "timestamp": self.timestamp.isoformat(),
            "tipo": self.tipo,
            "nivel": self.nivel,
            "modulo": self.modulo,
            "texto": self.texto,
            "datos": self.datos,
            "visible": self.visible
        }

    # =====================================
    # TEXTO NORMAL
    # =====================================

    def normal(self):

        iconos = {
            "SYSTEM": "⚙ SYSTEM ✨️",
            "LUMEN": "💫 LUMEN ✨️",
            "IA": "🤖 LUMEN ✨️",
            "OK": "✅ OK ✨️",
            "WARNING": "⚠ WARNING ✨️",
            "ERROR": "❌ ERROR ✨️"
        }

        icono = iconos.get(self.tipo, self.tipo)

        return (
            f"[{self.hora}] {icono}\n"
            f"{self.texto}"
        )

    # =====================================
    # TEXTO DEBUG
    # =====================================

    def debug(self):

        return (
            f"ID      : {self.id:06d}\n"
            f"Fecha   : {self.fecha}\n"
            f"Hora    : {self.hora}\n"
            f"Módulo  : {self.modulo}\n"
            f"Nivel   : {self.nivel}\n"
            f"Tipo    : {self.tipo}\n\n"
            f"{self.normal()}"
        )

    # =====================================
    # REPRESENTACIÓN
    # =====================================

    def __str__(self):

        return self.normal()