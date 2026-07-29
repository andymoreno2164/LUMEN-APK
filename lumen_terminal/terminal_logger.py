"""
============================================================
💫 LUMEN OS
TERMINAL LOGGER
Registro Oficial de Eventos
Versión 1.0 Alpha
============================================================
"""

import json
from pathlib import Path

from .terminal_event import TerminalEvent


class TerminalLogger:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        self.eventos = []

        self.max_eventos = 5000

        self.archivo = Path("logs/terminal_log.json")

    # =====================================
    # REGISTRAR
    # =====================================

    def registrar(self, evento):

        if not isinstance(evento, TerminalEvent):

            raise TypeError(
                "Se esperaba un TerminalEvent."
            )

        self.eventos.append(evento)

        if len(self.eventos) > self.max_eventos:

            self.eventos.pop(0)

    # =====================================
    # TOTAL
    # =====================================

    def total(self):

        return len(self.eventos)

    # =====================================
    # OBTENER TODOS
    # =====================================

    def obtener_eventos(self):

        return self.eventos

    # =====================================
    # ÚLTIMO EVENTO
    # =====================================

    def ultimo(self):

        if not self.eventos:

            return None

        return self.eventos[-1]

    # =====================================
    # LIMPIAR
    # =====================================

    def limpiar(self):

        self.eventos.clear()

    # =====================================
    # BUSCAR POR TIPO
    # =====================================

    def buscar_tipo(self, tipo):

        return [

            evento

            for evento in self.eventos

            if evento.tipo == tipo

        ]

    # =====================================
    # BUSCAR POR MÓDULO
    # =====================================

    def buscar_modulo(self, modulo):

        return [

            evento

            for evento in self.eventos

            if evento.modulo == modulo

        ]

    # =====================================
    # EXPORTAR
    # =====================================

    def exportar(self):

        self.archivo.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        datos = [

            evento.to_dict()

            for evento in self.eventos

        ]

        with open(

            self.archivo,

            "w",

            encoding="utf-8"

        ) as f:

            json.dump(

                datos,

                f,

                indent=4,

                ensure_ascii=False

            )

    # =====================================
    # IMPORTAR
    # =====================================

    def importar(self):

        if not self.archivo.exists():

            return

        with open(

            self.archivo,

            "r",

            encoding="utf-8"

        ) as f:

            return json.load(f)