import machine
import time

# Built-in LED is mapped to GPIO 2 on most ESP32 boards
led = machine.Pin(2, machine.Pin.OUT)

while True:
    led.value(1)    # Turn LED ON
    time.sleep(1)   # Wait 1 second
    led.value(0)    # Turn LED OFF
    time.sleep(1)   # Wait 1 second