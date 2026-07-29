from kivy.app import App
from kivy.uix.label import Label


class LumenApp(App):

    def build(self):

        try:
            from .widgets.terminal_view import TerminalView

            return TerminalView()

        except Exception as e:

            return Label(
                text=f"ERROR:\n{e}"
            )


if __name__ == "__main__":
    LumenApp().run()
