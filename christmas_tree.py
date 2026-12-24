#!/usr/bin/env python3
"""Christmas tree with blinking lights in the terminal. Ctrl+C to quit."""
import random
import sys
import time

HEIGHT = 16          # rows of foliage
LIGHT_DENSITY = 0.2  # share of foliage cells holding a light
FRAME_DELAY = 0.4    # seconds between blinks

RESET = "\033[0m"
GREEN = "\033[32m"
DIM = "\033[2m"
BOLD = "\033[1m"
BROWN = "\033[38;5;94m"
YELLOW = "\033[93m"
LIGHT_COLORS = ["\033[91m", "\033[93m", "\033[94m", "\033[95m", "\033[96m", "\033[97m"]


def build_tree():
    """Return the foliage as rows of cells: None for needles, or a colour for a light."""
    rows = []
    for y in range(HEIGHT):
        row = []
        for _ in range(2 * y + 1):
            is_light = y > 0 and random.random() < LIGHT_DENSITY
            row.append(random.choice(LIGHT_COLORS) if is_light else None)
        rows.append(row)
    return rows


def render(rows, star_on):
    width = 2 * HEIGHT + 1
    out = []
    star = (BOLD + YELLOW if star_on else DIM + YELLOW) + "★" + RESET
    out.append(" " * (width // 2) + star)
    for y, row in enumerate(rows):
        line = " " * (HEIGHT - y)
        for colour in row:
            if colour is None:
                line += GREEN + "*" + RESET
            elif random.random() < 0.6:
                line += BOLD + colour + "o" + RESET   # light on
            else:
                line += DIM + colour + "." + RESET    # light off
        out.append(line)
    for _ in range(2):
        out.append(" " * (width // 2 - 1) + BROWN + "|||" + RESET)
    message = "Merry Christmas!"
    out.append("")
    out.append(" " * max(0, (width - len(message)) // 2) + BOLD + "\033[91m" + message + RESET)
    return "\n".join(out)


def main():
    rows = build_tree()
    sys.stdout.write("\033[?25l\033[2J")  # hide cursor, clear screen
    try:
        star_on = True
        while True:
            sys.stdout.write("\033[H" + render(rows, star_on) + "\n")
            sys.stdout.flush()
            star_on = not star_on
            time.sleep(FRAME_DELAY)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(RESET + "\033[?25h\n")  # restore cursor
        sys.stdout.flush()


if __name__ == "__main__":
    main()
