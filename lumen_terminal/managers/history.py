"""
============================================================
💫 LUMEN OS
HISTORY
Administrador del Historial
Versión 1.0 Alpha
============================================================
"""

from datetime import datetime


class History:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        self.comandos = []

        self.indice = -1

        self.max_comandos = 1000

    # =====================================
    # AGREGAR
    # =====================================

    def agregar(self, comando):

        comando = comando.strip()

        if not comando:
            return

        self.comandos.append({

            "fecha": datetime.now().strftime("%Y-%m-%d"),

            "hora": datetime.now().strftime("%H:%M:%S"),

            "comando": comando

        })

        if len(self.comandos) > self.max_comandos:

            self.comandos.pop(0)

        self.indice = len(self.comandos)

    # =====================================
    # ANTERIOR
    # =====================================

    def anterior(self):

        if not self.comandos:
            return ""

        self.indice = max(0, self.indice - 1)

        return self.comandos[self.indice]["comando"]

    # =====================================
    # SIGUIENTE
    # =====================================

    def siguiente(self):

        if not self.comandos:
            return ""

        self.indice = min(

            len(self.comandos),

            self.indice + 1

        )

        if self.indice >= len(self.comandos):

            return ""

        return self.comandos[self.indice]["comando"]

    # =====================================
    # ÚLTIMO
    # =====================================

    def ultimo(self):

        if not self.comandos:

            return None

        return self.comandos[-1]

    # =====================================
    # OBTENER TODOS
    # =====================================

    def obtener(self):

        return self.comandos

    # =====================================
    # BUSCAR
    # =====================================

    def buscar(self, texto):

        texto = texto.lower()

        return [

            cmd

            for cmd in self.comandos

            if texto in cmd["comando"].lower()

        ]

    # =====================================
    # LIMPIAR
    # =====================================

    def limpiar(self):

        self.comandos.clear()

        self.indice = -1

    # =====================================
    # TOTAL
    # =====================================

    def total(self):

        return len(self.comandos)

    # =====================================
    # EXPORTAR
    # =====================================

    def to_dict(self):

        return {

            "total": self.total(),

            "indice": self.indice,

            "historial": self.comandos

        }