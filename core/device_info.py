"""
================================================
💫 LUMEN OS
DEVICE INFO
Versión 0.1 Alpha
================================================

Información del dispositivo Android
================================================
"""


class DeviceInfo:

    def __init__(self):
        self.info = {}


    def scan(self):

        try:

            from jnius import autoclass

            Build = autoclass(
                "android.os.Build"
            )

            self.info = {

                "fabricante": str(
                    Build.MANUFACTURER
                ),

                "marca": str(
                    Build.BRAND
                ),

                "modelo": str(
                    Build.MODEL
                ),

                "dispositivo": str(
                    Build.DEVICE
                ),

                "android": str(
                    Build.VERSION.RELEASE
                ),

                "sdk": str(
                    Build.VERSION.SDK_INT
                ),

                "producto": str(
                    Build.PRODUCT
                )

            }


        except Exception as e:

            self.info = {

                "modo": "prueba",

                "error": str(e)

            }


        return self.info



    def summary(self):

        return {

            "modulo": "Device Info",

            "datos": self.info

        }
