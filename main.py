import traceback

from kivy.app import App
from kivy.uix.label import Label

from lumen_terminal.widgets.terminal_view import TerminalView


class LumenApp(App):

    def build(self):

        try:
            return TerminalView()

        except Exception:

            error = traceback.format_exc()

            with open("/sdcard/lumen_error.txt", "w") as f:
                f.write(error)

            return Label(
                text=error,
                font_size=12
            )


if __name__ == "__main__":
    LumenApp().run()
