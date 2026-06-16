import pykit_explorer
import time
from lcd_display import LCDDisplay, Colors
from apds9960 import APDS9960Sensor
import random
import displayio
from imu_sensor import IMUSensor
import board
from neopixels import NeoPixels
from audio_out import AudioOutput

# Grid setup (8x8 pixel cells)
GRID_SIZE = 8
GRID_W = 240 // GRID_SIZE  # 30 cells
GRID_H = 135 // GRID_SIZE  # 16 cells

lcd = LCDDisplay()
lcd.backlight_on()
px = NeoPixels()
audio  = AudioOutput()

i2c = board.I2C()  # Create the shared I2C bus once
imu = IMUSensor(i2c)  # Pass it to IMU
sensor = APDS9960Sensor(i2c)  # Pass same bus to proximity sensor
sensor.enable_proximity()

game_on = False #Boolean for the sensor

high_score = 0 #High Schore tracker

last_tilt = None #Direction tracker
tilt_count = 0

group, palette = lcd.make_group(Colors.BLACK)

imuLabel0 = lcd.add_label(group, "Snake", 120, 10, scale = 5, color = Colors.PURPLE)
imuLabel1 = lcd.add_label(group, "Tap the", 120, 65, scale = 2, color = Colors.WHITE)
imuLabel2 = lcd.add_label(group, "sensor to start", 120, 85, scale = 2, color = Colors.WHITE)


def draw_cell(x, y, color):
    px, py = x * GRID_SIZE, y * GRID_SIZE
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            if px + i < 240 and py + j < 135:
                bitmap[px + i, py + j] = color

def clear_screen():
    for x in range(240):
        for y in range(135):
            bitmap[x, y] = 0

def spawn_food(snake):
    while True:
        pos = (random.randint(1, GRID_W-2), random.randint(1, GRID_H-2))
        if pos not in snake:
            return pos

def draw_border():
    # Top edge
    for x in range(240):
        for y in range(GRID_SIZE):
            bitmap[x, y] = 4
    # Bottom edge
    for x in range(240):
        for y in range(135 - GRID_SIZE, 135):
            bitmap[x, y] = 4
    # Left edge
    for x in range(GRID_SIZE):
        for y in range(135):
            bitmap[x, y] = 4
    # Right edge
    for x in range(240 - GRID_SIZE, 240):
        for y in range(135):
            bitmap[x, y] = 4

while True:
    prox = sensor.proximity  # 0-255, higher = closer
    
    if prox > 50:  # Adjust threshold as needed
        game_on = True
        audio.play_wav("AudioFiles/304.wav")
        px.fill(Colors.GREEN)
        time.sleep(0.5)
        px.off()
    else:
        palette[0] = Colors.BLACK
    
    time.sleep(0.05)

    if game_on == True:
        # Create bitmap for drawing
        bitmap = displayio.Bitmap(240, 135, 5)
        palette = displayio.Palette(5)
        palette[0] = Colors.BLACK   # background
        palette[1] = Colors.GREEN   # snakehead
        palette[2] = Colors.RED     # food
        palette[3] = Colors.DARK_GREEN #snake
        palette[4] = Colors.GRAY

        group = displayio.Group()
        group.append(displayio.TileGrid(bitmap, pixel_shader=palette))
        lcd.display.root_group = group

        # Initialize game
        snake = [(GRID_W // 2, GRID_H // 2)]
        direction = (1, 0)
        food = spawn_food(snake)
        current_score = 0
        draw_cell(snake[0][0], snake[0][1], 1)
        draw_cell(food[0], food[1], 2)
        draw_border()

        while True:
            # Tilt to change direction
            tilt = imu.tilt_direction()
            if tilt == last_tilt:
                tilt_count += 1
            else:
                tilt_count = 1
                last_tilt = tilt

            if tilt_count >= 2:  # Must hold for 23 frames (~0.30 sec)
                if tilt == "LEFT":
                    direction = (-1, 0)
                if tilt == "RIGHT":
                    direction = (1, 0)
                if tilt == "UP":
                    direction = (0, 1)
                if tilt == "DOWN":
                    direction = (0, -1)

            # Move head
            head = snake[0]
            new_head = (head[0] + direction[0], head[1] + direction[1])

            # Check collisions (wall or self)
            if (new_head[0] < 1 or new_head[0] >= GRID_W-1 or
                new_head[1] < 1 or new_head[1] >= GRID_H or
                new_head in snake):
                # Game over screen
                clear_screen()
                game_on = False
                px.fill(Colors.RED)
                imuLabel4 = lcd.add_label(group, "Game", 120, 0, scale = 5, color = Colors.RED)
                imuLabel5 = lcd.add_label(group, "Over", 120, 50, scale = 5, color = Colors.RED)
                imuLabel6 = lcd.add_label(group, f"Score: {current_score}", 120, 100, scale=2, color=Colors.YELLOW)
                audio.play_wav("AudioFiles/140.wav")
                time.sleep(1.5)
                px.off()
                group, palette = lcd.make_group(Colors.BLACK)

                #Try Again Screen
                if current_score > high_score:
                    high_score = current_score
                    imuLabel7 = lcd.add_label(group, f"New High Score!", 120, 50, scale=2, color=Colors.YELLOW)
                    imuLabel8 = lcd.add_label(group, f"{high_score}", 120, 75, scale=2, color=Colors.YELLOW)

                    px.rainbow_cycle(cycles=2)
                    audio.play_wav("AudioFiles/320.wav")
                    px.off()
                group, palette = lcd.make_group(Colors.BLACK)
                imuLabel9 = lcd.add_label(group, "Snake", 120, 5, scale = 5, color = Colors.PURPLE)
                imuLabel10 = lcd.add_label(group, "Tap the sensor", 120, 60, scale = 2, color = Colors.WHITE)
                imuLabel11 = lcd.add_label(group, "to try again", 120, 80, scale = 2, color = Colors.WHITE)
                imuLabel12 = lcd.add_label(group, f"High Score: {high_score}", 120, 105, scale=2, color=Colors.YELLOW)
                break


            # Add new head
            snake.insert(0, new_head)
            draw_cell(new_head[0], new_head[1], 1)

            #Change old head to body color (dark green)
            if len(snake) > 1:
                draw_cell(snake[1][0], snake[1][1], 3)

            # Eat food or move tail
            if new_head == food:
                current_score += 1
                audio.play_wav("AudioFiles/210.wav")
                food = spawn_food(snake)
                draw_cell(food[0], food[1], 2)
            else:
                tail = snake.pop()
                if tail[0] == 0 or tail[0] == GRID_W-1 or tail[1] == 0 or tail[1] == GRID_H:
                    draw_cell(tail[0], tail[1], 4)  # Restore grey border
                else:
                    draw_cell(tail[0], tail[1], 0)  # Clear to black

            time.sleep(0.15)