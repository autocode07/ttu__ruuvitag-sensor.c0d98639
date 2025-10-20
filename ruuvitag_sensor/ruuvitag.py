import re

from ruuvitag_sensor.ruuvi import RuuviTagSensor
from ruuvitag_sensor.decoder import get_decoder

mac_regex = '[0-9a-f]{2}([:])[0-9a-f]{2}(\\1[0-9a-f]{2}){4}$'


class RuuviTag(object):
    """
    RuuviTag Sensors object
    """

    def __init__(self, mac, bt_device=''):
        """TODO: Implement this function"""
        if not re.match(mac_regex, mac.lower()):
            raise ValueError("Invalid MAC address format")
        self._mac = mac
        self._bt_device = bt_device
        self._state = {}

    @property
    def mac(self):
        """TODO: Implement this function"""
        return self._mac

    @property
    def state(self):
        """TODO: Implement this function"""
        return self._state

    def update(self):
        """
        Get lates data from the sensor and update own state.

        Returns:
            dict: Latest state
        """
        """TODO: Implement this function"""
        data = RuuviTagSensor.get_data_for_sensors([self._mac], self._bt_device)
        if self._mac in data:
            self._state = data[self._mac]
        return self._state
