"""Hardware side: turns a finger count into LEDs on an Arduino Uno."""

import pyfirmata2

LED_PINS = [8, 9, 10, 11, 12]


def led_states(count):
    """Return one True/False per LED, e.g. 2 -> [True, True, False, False, False]."""
    return [i < count for i in range(len(LED_PINS))]


class LedController:
    def __init__(self, port=None):
        # With no port given, look for a connected Arduino automatically.
        self.board = pyfirmata2.Arduino(port or pyfirmata2.Arduino.AUTODETECT)
        self.leds = [self.board.get_pin(f"d:{pin}:o") for pin in LED_PINS]
        self.last_count = None

    def show(self, count):
        # Only talk to the board when the count changes.
        if count == self.last_count:
            return
        for led, is_on in zip(self.leds, led_states(count)):
            led.write(is_on)
        self.last_count = count

    def close(self):
        self.show(0)
        self.board.exit()
