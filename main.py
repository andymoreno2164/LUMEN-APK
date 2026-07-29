import traceback
from kivy.app import App
from kivy.lang import Builder

from lumen_io.kivy_io import KivyIO
from consolaprincipal.console_manager import ConsoleManager


class LumenApp(App):

    def build(self):
        try:
            self.root = Builder.load_file("ui/main.kv")

            self.io = KivyIO()
            self.io.set_output(self.root.ids.console_output)
            self.io.set_input(self.root.ids.console_input)

            self.console = ConsoleManager()
            self.console.mostrar_bienvenida()

            return self.root

        except Exception:
            with open("/sdcard/lumen_error.txt", "w") as f:
                f.write(traceback.format_exc())
            raise

    def ejecutar(self):
        try:
            comando = self.io.read()

            if not comando:
                return

            self.io.write(f"\nLUMEN > {comando}")
            self.console.registrar_historial(comando)
            self.console.ejecutar_comando(comando)

        except Exception:
            self.io.error(traceback.format_exc())


if __name__ == "__main__":
    LumenApp().run()
