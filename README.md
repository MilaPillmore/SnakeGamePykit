# Snake Game for PyKit Explorer

A classic Snake game implementation for the PyKit Explorer hardware platform, featuring tilt controls, proximity sensor activation, and audio/visual feedback.

---

## Table of Contents

- [Hardware Requirements](#hardware-requirements)
- [How to Play](#how-to-play)
- [Features](#features)
- [Installation](#installation)
- [Game Colors](#game-colors)
- [Dependencies](#dependencies)
- [Audio Files](#audio-files)

---

## Hardware Requirements

- PyKit Explorer board
- LCD Display (240x135 pixels)
- APDS9960 proximity sensor
- IMU sensor (for tilt controls)
- NeoPixel LEDs
- Audio output speaker

---

## How to Play

1. **Start the game**: Wave your hand near the proximity sensor (threshold > 50) to begin
2. **Control the snake**: Tilt the device to change direction:
   - Tilt **LEFT** to move left
   - Tilt **RIGHT** to move right
   - Tilt **UP** to move up
   - Tilt **DOWN** to move down
3. **Objective**: Eat the red food to grow longer and increase your score
4. **Avoid**: Hitting the walls (gray border) or the snake's own body

---

## Features

| Feature | Description |
|---------|-------------|
| Tilt Controls | Uses IMU sensor for intuitive motion-based steering |
| Proximity Activation | Touch-free game start via proximity sensor |
| Visual Feedback | NeoPixel LEDs flash green on start, red on game over, rainbow on new high score |
| Audio Effects | Sound effects for game start, eating food, and game over |
| High Score Tracking | Persists across game sessions (until device reset) |
| Grid-based Display | 8x8 pixel cells on a 30x16 grid |

---

## Installation

1. Copy `code.py` to the root of your CIRCUITPY drive
2. Ensure all required modules are in the `/API` folder
3. Place the required audio files in the `/AudioFiles` folder
4. Power on or reset your PyKit Explorer

---

## Game Colors

| Element | Color |
|---------|-------|
| Background | Black |
| Snake Head | Green |
| Snake Body | Dark Green |
| Food | Red |
| Border | Gray |

---pykit_explorer
lcd_display
apds9960
imu_sensor
neopixels
audio_out
displayio

## Dependencies
pykit_explorer
lcd_display
apds9960
imu_sensor
neopixels
audio_out
displayio
---

## Audio Files

Place these WAV files in an `AudioFiles/` directory:

| File | Purpose |
|------|---------|
| `304.wav` | Game start sound |
| `210.wav` | Food eaten sound |
| `140.wav` | Game over sound |
| `320.wav` | New high score sound |

---
