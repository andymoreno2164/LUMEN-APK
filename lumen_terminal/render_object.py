"""
============================================================
💫 LUMEN OS
RENDER OBJECT
Objeto de salida renderizada
Versión 1.0 Alpha
============================================================
"""


class RenderObject:

    def __init__(self):

        self.texto = ""

        self.icono = ""

        self.color = None

        self.estilo = "NORMAL"

        self.animacion = "typing"

        self.scroll = True


    def __str__(self):

        return self.texto