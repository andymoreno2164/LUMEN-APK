"""
============================================================
💫 LUMEN OS
MAIN
Aplicación principal Android
Versión 3.0 Alpha
============================================================
"""

from kivy.app import App
from kivy.lang import Builder

from lumen_io.kivy_io import KivyIO
from consolaprincipal.console_manager import ConsoleManager


class LumenApp(App):

    # =====================================
    # INICIAR INTERFAZ
    # =====================================

    def build(self):

        # Cargar interfaz
        self.root = Builder.load_file("ui/main.kv")

        # Crear sistema de Entrada / Salida
        self.io = KivyIO()

        # Conectar widgets
        self.io.set_output(self.root.ids.console_output)
        self.io.set_input(self.root.ids.console_input)
        # Crear Console Manager
        self.console = ConsoleManager(io=self.io)
        self.console = ConsoleManager()
        # Mostrar bienvenida
        self.console.mostrar_bienvenida()

        return self.root

    # =====================================
    # EJECUTAR COMANDO
    # =====================================

    def ejecutar(self):

        # Leer comando desde el TextInput
        comando = self.io.read()

        if not comando:
            return

        # Mostrar el comando escrito
        self.io.write(f"\nLUMEN > {comando}")

        # Guardar en historial
        self.console.registrar_historial(comando)

        try:

            # Ejecutar comando
            self.console.ejecutar_comando(comando)

        except Exception as e:

            self.io.error(str(e))


if __name__ == "__main__":
    LumenApp().run()
