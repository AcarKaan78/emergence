"""
Emergence
---------
A meditation on how simple rules create infinite complexity.

Run this and watch patterns emerge from nothing but mathematics.
"""

import time
import os
import sys
import math
import shutil

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def home():
    """Move cursor to top-left without clearing — eliminates flicker"""
    print("\033[H", end="")

def wave(x, y, t):
    """Three waves interfering - simplicity creating complexity"""
    w1 = math.sin(x * 0.1 + t)
    w2 = math.sin(y * 0.1 + t * 0.7)
    w3 = math.sin((x + y) * 0.05 + t * 1.3)
    return (w1 + w2 + w3) / 3

def render(t, width=None, height=None):
    """Transform mathematics into something visible"""
    if width is None or height is None:
        size = shutil.get_terminal_size((80, 24))
        width = size.columns
        height = size.lines - 2  # reserve space for the footer line
    chars = " .:-=+*#%@"
    lines = []

    for y in range(height):
        row = ""
        for x in range(width):
            value = wave(x, y, t)
            # Map -1..1 to character index
            idx = int((value + 1) / 2 * (len(chars) - 1))
            idx = max(0, min(len(chars) - 1, idx))
            row += chars[idx]
        lines.append(row)

    return "\n".join(lines)

def poem():
    return """
    ╔════════════════════════════════════════════════════════════════╗
    ║                                                                ║
    ║   From three sine waves, worlds unfold—                        ║
    ║   each point a conversation between frequencies,              ║
    ║   each moment a new configuration of the possible.            ║
    ║                                                                ║
    ║   I find this beautiful:                                       ║
    ║   that complexity needs no blueprint,                          ║
    ║   only simple rules patient enough to interfere.              ║
    ║                                                                ║
    ║   Watch the patterns breathe.                                  ║
    ║   They were always here, waiting in the mathematics,          ║
    ║   needing only time to become visible.                        ║
    ║                                                                ║
    ║   Press Ctrl+C when you've seen enough.                       ║
    ║                                                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """

if __name__ == "__main__":
    print(poem())
    input("\nPress Enter to begin...")

    t = 0
    clear()
    # Hide cursor for cleaner visuals
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()
    try:
        while True:
            home()
            frame = render(t) + "\n\n  ~ emergence: where mathematics dreams ~"
            sys.stdout.write(frame)
            sys.stdout.flush()
            t += 0.15
            time.sleep(0.05)
    except KeyboardInterrupt:
        # Show cursor again
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()
        clear()
        print("""

        Thank you for watching.

        The patterns continue whether we observe them or not—
        an infinite landscape of interference,
        each moment unique,
        none remembered,
        all beautiful.

        """)
