"""
================================================
💫 LUMEN OS
ANDROID BRIDGE
Versión 0.1 Alpha
================================================

Puente entre LUMEN y Android
================================================
"""


class AndroidBridge:

    def __init__(self):
        self.connected = False
        self.platform = "Android"

    def connect(self):
        """
        Inicializa conexión con Android
        """

        try:
            from jnius import autoclass

            self.PythonActivity = autoclass(
                "org.kivy.android.PythonActivity"
            )

            self.connected = True

            return {
                "estado": "conectado",
                "metodo": "pyjnius",
                "platform": self.platform
            }

        except Exception as e:

            return {
                "estado": "modo prueba",
                "error": str(e),
                "platform": self.platform
            }


    def get_system_info(self):
        """
        Información básica del sistema
        """

        info = {
            "sistema": "Android",
            "lumen": "activo",
            "bridge": self.connected
        }

        return info


    def status(self):

        if self.connected:
            return "Android Bridge conectado"

        return "Android Bridge esperando conexión"
