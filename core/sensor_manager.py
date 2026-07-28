"""
================================================
💫 LUMEN OS
SENSOR MANAGER
Versión 0.1 Alpha
================================================

Administrador de sensores Android
================================================
"""


class SensorManager:

    def __init__(self):
        self.sensors = {}
        self.available = False


    def connect(self):

        try:

            from jnius import autoclass

            PythonActivity = autoclass(
                "org.kivy.android.PythonActivity"
            )

            Context = autoclass(
                "android.content.Context"
            )

            activity = PythonActivity.mActivity

            sensor_service = activity.getSystemService(
                Context.SENSOR_SERVICE
            )

            self.sensor_manager = sensor_service

            self.available = True

            return True


        except Exception as e:

            self.sensors["error"] = str(e)

            return False



    def scan(self):

        """
        Escanea sensores disponibles
        """

        if not self.available:
            self.connect()


        if self.available:

            try:

                sensor_list = (
                    self.sensor_manager.getSensorList(
                        -1
                    )
                )

                for sensor in sensor_list:

                    nombre = str(
                        sensor.getName()
                    )

                    tipo = str(
                        sensor.getType()
                    )

                    self.sensors[nombre] = tipo


            except Exception as e:

                self.sensors["error"] = str(e)


        return self.sensors



    def summary(self):

        return {
            "total_sensores": len(self.sensors),
            "sensores": self.sensors
        }
