"""
================================================
💫 LUMEN OS
BATTERY MANAGER
Versión 0.1 Alpha
================================================

Administrador de batería Android
================================================
"""


class BatteryManager:

    def __init__(self):
        self.connected = False
        self.data = {}


    def connect(self):

        try:

            from jnius import autoclass

            PythonActivity = autoclass(
                "org.kivy.android.PythonActivity"
            )

            IntentFilter = autoclass(
                "android.content.IntentFilter"
            )

            Intent = autoclass(
                "android.content.Intent"
            )

            activity = PythonActivity.mActivity

            battery_intent = activity.registerReceiver(
                None,
                IntentFilter(
                    Intent.ACTION_BATTERY_CHANGED
                )
            )

            self.battery_intent = battery_intent
            self.connected = True

            return True


        except Exception as e:

            self.data["error"] = str(e)

            return False



    def read(self):

        """
        Lee información actual de batería
        """

        if not self.connected:
            self.connect()


        if self.connected:

            try:

                level = self.battery_intent.getIntExtra(
                    "level",
                    -1
                )

                scale = self.battery_intent.getIntExtra(
                    "scale",
                    -1
                )

                status = self.battery_intent.getIntExtra(
                    "status",
                    -1
                )


                porcentaje = (
                    level * 100 / scale
                    if scale > 0
                    else 0
                )


                self.data = {

                    "bateria": f"{porcentaje:.0f}%",
                    "nivel": level,
                    "estado": status

                }


            except Exception as e:

                self.data["error"] = str(e)


        return self.data



    def summary(self):

        return {
            "modulo": "Battery Manager",
            "activo": self.connected,
            "datos": self.data
        }
