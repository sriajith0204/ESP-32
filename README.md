# ESP32 LED Blink

A minimal Arduino sketch to blink the onboard LED on an ESP32 development board.

## Circuit

- No external circuit required if your board has an onboard LED on **GPIO2** (default on most ESP32 dev boards, e.g. DOIT ESP32 DevKit).
- If you're using an external LED, connect:
  - LED anode → GPIO2 (through a ~220Ω resistor)
  - LED cathode → GND

## Code

```cpp
#define LED 2
void setup(){pinMode(LED,OUTPUT);}
void loop(){digitalWrite(LED,HIGH);delay(1000);digitalWrite(LED,LOW);delay(1000);}
```

## How It Works

1. `LED` is defined as GPIO2.
2. In `setup()`, the pin is configured as an output.
3. In `loop()`, the pin is toggled HIGH and LOW with a 1-second delay between each state, creating a blink effect.

## Setup Instructions

1. Install the [Arduino IDE](https://www.arduino.cc/en/software).
2. Add ESP32 board support:
   - Go to **File > Preferences**, add this URL to "Additional Board Manager URLs":
     `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
   - Go to **Tools > Board > Boards Manager**, search "esp32", and install it.
3. Select your board under **Tools > Board** (e.g. "ESP32 Dev Module").
4. Select the correct COM port under **Tools > Port**.
5. Copy the code above into a new sketch and click **Upload**.

## Customization

- Change the `delay(1000)` values (in milliseconds) to adjust blink speed.
- Change `LED` to a different GPIO number if using an external LED on another pin.

## License

Free to use and modify for personal or educational projects.
