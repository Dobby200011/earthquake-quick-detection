import random
import time

# Threshold for earthquake detection (adjustable)
THRESHOLD = 2.5   # m/s^2 (example value)

print("Earthquake Quick Detection System Started...\n")

while True:
    # Simulated ground acceleration value
    acceleration = random.uniform(0.0, 5.0)

    print(f"Ground Acceleration: {acceleration:.2f} m/s²")

    if acceleration > THRESHOLD:
        print("⚠️ EARTHQUAKE ALERT! Strong vibration detected ⚠️\n")
    else:
        print("Normal condition\n")

    time.sleep(1)  # Read data every 1 second
