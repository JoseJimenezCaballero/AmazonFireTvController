import time

from ppadb.client import Client as AdbClient
from AmazonFireTv.Enums.Buttons import Buttons
import subprocess

class AmazonFireTv:
    def __init__(self,device_ip: str, host: str = "127.0.0.1", port: int = 5037):
        self._connect_to_device(device_ip)
        self._client = AdbClient(host=host, port=port)
        self._device = self._client.device(device_ip)

    def _connect_to_device(self, device_ip: str):
        result = subprocess.run(["adb", "connect", device_ip], capture_output=True, text=True)
        if "already connected" not in result.stdout:
            time.sleep(.3)  # Wait for the connection to establish
            print("Connected to device:", device_ip)
        else:
            print("Device already connected:", device_ip)

    def press_button(self, button: Buttons):
        self._device.shell(f"input keyevent {button.value}")

    def turn_on(self):
        self.press_button(Buttons.POWER)

    def turn_off(self):
        self.turn_on()

    def input_text(self, text: str):
        self._device.shell(f'input text "{text}"')

    def get_all_apps(self):
        output = self._device.shell("pm list packages -3")
        apps = [line.split(":")[1] for line in output.splitlines()]
        return apps

    def launch_app(self, package_name: str):
        self._device.shell(f"monkey -p {package_name} -c android.intent.category.LAUNCHER 1")

    def reboot(self):
        self._device.shell("reboot")