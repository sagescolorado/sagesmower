import pygame
import time
from ticlib import TicUSB

# Initialize pygame and joystick
pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    raise RuntimeError("No game controller found.")
joystick = pygame.joystick.Joystick(0)
joystick.init()

# Connect to Tic T500
tic = TicUSB()
#print("Connected to Tic:", tic.get_serial_number())

# Constants
STEPS_PER_INCH = 200  # Adjust this to match your hardware
TRAVEL_DISTANCE_INCHES = 4
TRAVEL_STEPS = int(STEPS_PER_INCH * TRAVEL_DISTANCE_INCHES)

# Initialize Tic
tic.deenergize()
tic.exit_safe_start()
tic.energize()

def move_motor(direction):
    current_position = tic.get_current_position()
    if direction == "forward":
        target = current_position + TRAVEL_STEPS
    elif direction == "backward":
        target = current_position - TRAVEL_STEPS
    else:
        return
    print(f"Moving {direction} to target: {target}")
    tic.set_target_position(target)

# Button mapping (adjust if needed)
FORWARD_BUTTON = 5  # Typically 'A' on Xbox controller
BACKWARD_BUTTON = 4  # Typically 'B'

print("Ready. Press LTrigger to move forward, RTrigger to move back.")

try:
    while True:
        for event in pygame.event.get():
            if event.type == pygame.JOYBUTTONDOWN:
                if event.button == FORWARD_BUTTON:
                    move_motor("forward")
                elif event.button == BACKWARD_BUTTON:
                    move_motor("backward")
        time.sleep(0.01)

except KeyboardInterrupt:
    print("Stopping motor and exiting.")
    tic.deenergize()
    pygame.quit()
