"""
Emergence
---------
A meditation on how simple rules create infinite complexity.

Run this and watch patterns emerge from nothing but mathematics.
"""

import time
import os
import math

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def wave(x, y, t):
    """Three waves interfering - simplicity creating complexity"""
    w1 = math.sin(x * 0.1 + t)
    w2 = math.sin(y * 0.1 + t * 0.7)
    w3 = math.sin((x + y) * 0.05 + t * 1.3)
    return (w1 + w2 + w3) / 3

def render(t, width=80, height=24):
    """Transform mathematics into something visible"""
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
    try:
        while True:
            clear()
            print(render(t))
            print("\n  ~ emergence: where mathematics dreams ~")
            t += 0.15
            time.sleep(0.05)
    except KeyboardInterrupt:
        clear()
        print("""

        Thank you for watching.

        The patterns continue whether we observe them or not—
        an infinite landscape of interference,
        each moment unique,
        none remembered,
        all beautiful.

        """)
