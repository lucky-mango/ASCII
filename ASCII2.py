import cv2
import time
import sys
import os

ascii_chars = "@%#*+=-:. "[::-1]

def pixel_to_char(val):
    return ascii_chars[int(val / 256 * len(ascii_chars))]

output_width = 120
output_height = 28
fps = 30

os.system("")  # Enable ANSI escape codes
cap = cv2.VideoCapture("855835-hd_1920_1080_30fps.mp4")

print("Video opened?", cap.isOpened())  # Check video loaded

print("\033[2J")  # Clear screen once

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        resized = cv2.resize(gray, (output_width, output_height))

        ascii_frame = "\n".join(
            "".join(pixel_to_char(px) for px in row) for row in resized
        )

        sys.stdout.write("\033[H" + ascii_frame)
        sys.stdout.flush()

        time.sleep(1 / fps)

except KeyboardInterrupt:
    print("\n[EXIT] Video stopped.")
finally:
    cap.release()
