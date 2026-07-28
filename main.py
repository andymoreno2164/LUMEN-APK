"""
================================================
💫 LUMEN OS MOBILE CORE
Versión 0.2 Alpha
================================================
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

from core.android_bridge import AndroidBridge
from core.device_info import DeviceInfo
from core.battery_manager import BatteryManager
from core.sensor_manager import SensorManager


class LumenCore:

    def __init__(self):

        self.bridge = AndroidBridge()
        self.device = DeviceInfo()
        self.battery = BatteryManager()
        self.sensors = SensorManager()


    def iniciar(self):

        resultado = {}

        resultado["bridge"] = self.bridge.connect()

        resultado["device"] = self.device.scan()

        resultado["battery"] = self.battery.read()

        resultado["sensors"] = self.sensors.scan()

        return resultado



class LumenApp(App):

    def build(self):

        core = LumenCore()

        datos = core.iniciar()


        layout = BoxLayout(
            orientation="vertical",
            padding=20
        )


        mensaje = f"""
💫 LUMEN OS MOBILE CORE

ANDROID BRIDGE:
{datos['bridge']}


📱 DISPOSITIVO:

{datos['device']}


🔋 BATERÍA:

{datos['battery']}


📡 SENSORES:

{len(datos['sensors'])} detectados


🟢 LUMEN INICIADO
"""


        layout.add_widget(
            Label(
                text=mensaje,
                font_size=16
            )
        )


        return layout



if __name__ == "__main__":
    LumenApp().run()
