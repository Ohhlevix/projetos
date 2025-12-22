import time
import math
import random
from colorama import init, Fore, Style

init(autoreset=True)

text = "Eu Te Amo..."
frames = 60
colors = [Fore.CYAN, Fore.MAGENTA, Fore.BLUE, Fore.GREEN, Fore.YELLOW]

for frame in range(frames):
    print("\n" * 2, end="")

    for row in range(8):
        line = ""
        offset = math.sin((frame / 6) + (row / 2))
        intensity = (offset + 1) / 2
        color = colors[int(intensity * (len(colors) - 1))]

        for ch in text:
            if ch == " ":
                line += "  "
                continue

            if random.random() < 0.04:
                ch_show = random.choice("❤★☆✦✧.")
            else:
                ch_show = ch

            if intensity > 0.8 and random.random() < 0.2:
                style = Style.BRIGHT
            else:
                style = Style.NORMAL

            line += style + color + ch_show + Style.RESET_ALL + " "

        print(line)
        time.sleep(0.06)  

    time.sleep(0.12)       

final_color = random.choice(colors)
print("\n" * 2)
print(final_color + Style.BRIGHT + "❤  " + text + "  ❤" + Style.RESET_ALL)


# >>>>>G<<<<<<