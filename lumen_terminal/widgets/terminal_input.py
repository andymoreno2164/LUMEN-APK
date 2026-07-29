"""
============================================================
💫 LUMEN TERMINAL
TERMINAL INPUT
Entrada de Comandos
Versión 1.0 Alpha
============================================================
"""

from kivy.uix.textinput import TextInput
from kivy.core.window import Window

from ..render.monitor import MONITOR


class TerminalInput(TextInput):
    """
    Campo de entrada inteligente
    de comandos de LUMEN Terminal.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.multiline = False

        self.hint_text = "Escribe un comando..."

        self.command_history = []
        self.history_index = -1


        # Estado inicial
        MONITOR.actualizar(
            "input",
            "ACTIVO"
        )


        # Teclado
        Window.bind(
            on_key_down=self.tecla_presionada
        )


    def enviar_comando(self):
        """
        Envía el comando actual.
        """

        comando = self.text.strip()

        if comando:

            self.command_history.append(
                comando
            )

            self.history_index = len(
                self.command_history
            )

            self.text = ""

            return comando

        return None


    def tecla_presionada(
        self,
        ventana,
        tecla,
        scancode,
        texto,
        modificadores
    ):
        """
        Control de teclas especiales.
        """

        # Enter
        if tecla == 13:
            comando = self.enviar_comando()

            if comando:
                self.dispatch(
                    "on_text_validate"
                )

            return True


        # Flecha arriba
        if tecla == 273:
            self.subir_historial()
            return True


        # Flecha abajo
        if tecla == 274:
            self.bajar_historial()
            return True


        return False


    def subir_historial(self):
        """
        Recupera comandos anteriores.
        """

        if self.command_history:

            self.history_index = max(
                0,
                self.history_index - 1
            )

            self.text = (
                self.command_history[
                    self.history_index
                ]
            )


    def bajar_historial(self):
        """
        Avanza en historial.
        """

        if self.command_history:

            self.history_index += 1

            if self.history_index >= len(
                self.command_history
            ):
                self.history_index = len(
                    self.command_history
                )

                self.text = ""

            else:
                self.text = (
                    self.command_history[
                        self.history_index
                    ]
                )
