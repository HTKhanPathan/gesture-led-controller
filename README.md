# Gesture LED Controller

Hold up fingers to a webcam, and the same number of LEDs light up on an Arduino Uno.

<!-- Add your demo here: ![Demo](demo.gif) -->

**About this project:** I built the original version during my 2026 internship at STEMverse, a STEM education company in Pakistan. This version was cleaned up with AI assistance (Claude).

## How it works

```
Webcam -> main.py (counts raised fingers) -> controller.py -> USB / Firmata -> 5 LEDs
```

- `main.py` finds a hand with cvzone and MediaPipe, then counts the raised fingers.
- `controller.py` lights that many LEDs. It knows nothing about the camera, so either side can change alone.
- The LEDs turn off when no hand is visible and when the program closes.

## Parts

- Arduino Uno and USB cable
- 5 LEDs
- 5 resistors, 220 ohm
- Breadboard and jumper wires
- Webcam

## Wiring

Connect each pin to a resistor, then the LED's long leg. Connect every short leg to GND.

| LED | Uno pin |
|---|---|
| 1 | 8 |
| 2 | 9 |
| 3 | 10 |
| 4 | 11 |
| 5 | 12 |

## Setup

**Arduino:** in the Arduino IDE, install the **Firmata** library if needed, open **File > Examples > Firmata > StandardFirmata**, and upload it to the Uno. Close the Serial Monitor afterwards.

**Python:** use Python 3.12. The pinned MediaPipe version does not support the newest Python releases.

Windows:

```
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Mac or Linux:

```
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```
python main.py                 # find the Arduino automatically
python main.py --port COM3     # or choose the port yourself
python main.py --no-board      # camera only, no Arduino needed
```

Press `q` in the video window to quit.

## Known limits

- Tracks one hand at a time.
- Works best with the palm facing the camera, fingers pointing up, and good lighting.

## Next steps

- Smooth the count over several frames to reduce flicker
- Add sound, for a multi-sensory counting aid for children with learning differences
