import time
import sys
import math

lyrics = [
    "Secrets I have held in my heart",
    "Are harder to hide than I thought",
    "Maybe I just wanna be yours",
    "I wanna be yours"
]

delays = [1.8, 1.8, 2.2, 2.5]

def type_line(line, speed=0.05):
    for ch in line:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(speed)
    sys.stdout.write("\n")
    sys.stdout.flush()

print('♪ "I Wanna Be Yours" - Arctic Monkeys ♪')
time.sleep(1.0)

for line, delay in zip(lyrics, delays):
    type_line(line, speed=0.05)
    time.sleep(delay)

time.sleep(1.0)
print("\n" * 5)

text = "I wanna be yours"
lines = 6
speed = 0.18

def rgb(r, g, b, s):
    return f"\033[38;2;{r};{g};{b}m{s}\033[0m"

t = 0.0
try:
    while True:
        out_lines = []
        for i in range(lines):
            phase = t + i * 0.4
            r = int((math.sin(phase) + 1) * 120 + 60)
            g = int((math.sin(phase + 2) + 1) * 120 + 60)
            b = int((math.sin(phase + 4) + 1) * 120 + 60)
            out_lines.append(rgb(r, g, b, text))

        sys.stdout.write("\033[H\033[J")
        sys.stdout.write("\n".join(out_lines) + "\n")
        sys.stdout.flush()

        t += 0.12
        time.sleep(speed)
except KeyboardInterrupt:
    print()
