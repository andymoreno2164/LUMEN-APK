"""
============================================================
💫 LUMEN OS
THEME MANAGER
Sistema de Temas Visuales
Versión 1.0 Alpha
============================================================
"""


class LumenTheme:
    """
    Gestor central de apariencia de LUMEN OS.
    """

    def __init__(self):
        self.nombre = "Lumen Dark"

        # Colores principales RGBA
        self.colors = {
            "primary": (0.2, 0.8, 1, 1),
            "secondary": (0.6, 0.3, 1, 1),
            "background": (0.03, 0.03, 0.08, 1),
            "surface": (0.08, 0.08, 0.15, 1),
            "text": (1, 1, 1, 1),
            "success": (0.2, 1, 0.5, 1),
            "warning": (1, 0.8, 0.2, 1),
            "error": (1, 0.2, 0.3, 1),
        }

        self.fonts = {
            "title": 28,
            "subtitle": 20,
            "normal": 16,
            "small": 12,
        }

        self.effects = {
            "glow": True,
            "animations": True,
            "rounded": True,
        }


    def get_color(self, name):
        """
        Obtener color del tema.
        """
        return self.colors.get(
            name,
            self.colors["text"]
        )


    def set_color(self, name, value):
        """
        Cambiar color dinámicamente.
        """
        self.colors[name] = value


    def activar_modo(self, modo):
        """
        Cambiar temas.
        """

        if modo == "oscuro":
            self.nombre = "Lumen Dark"

        elif modo == "claro":
            self.nombre = "Lumen Light"

            self.colors["background"] = (
                0.95, 0.95, 0.95, 1
            )

            self.colors["text"] = (
                0.05, 0.05, 0.05, 1
            )

        return self.nombre


    def estado(self):
        return {
            "tema": self.nombre,
            "colores": len(self.colors),
            "efectos": self.effects
        }



# Instancia global
THEME = LumenTheme()