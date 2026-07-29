"""
============================================================
💫 LUMEN TERMINAL
RENDER MONITOR
Monitor del Motor Visual
Versión 1.0 Alpha
============================================================
"""

from datetime import datetime


class TerminalMonitor:
    """
    Observador del sistema gráfico de terminal.
    """

    def __init__(self):
        self.nombre = "Terminal Render Monitor"

        self.estado = {
            "renderer": "OFF",
            "cursor": "OFF",
            "animation": "OFF",
            "theme": "DEFAULT",
            "fps": 0
        }

        self.eventos = []


    def actualizar(self, modulo, valor):
        """
        Actualiza estado de componentes.
        """

        self.estado[modulo] = valor


    def evento(self, mensaje):
        """
        Registra eventos visuales.
        """

        self.eventos.append({
            "hora": datetime.now().strftime(
                "%H:%M:%S"
            ),
            "mensaje": mensaje
        })


    def registrar_error(self, error):
        """
        Guarda errores de render.
        """

        self.evento(
            f"ERROR: {error}"
        )


    def fps(self, cantidad):
        """
        Actualiza FPS del render.
        """

        self.estado["fps"] = cantidad


    def reporte(self):
        return {
            "nombre": self.nombre,
            "estado": self.estado,
            "eventos": len(self.eventos)
        }


    def limpiar(self):
        self.eventos.clear()



# Monitor global
MONITOR = TerminalMonitor()