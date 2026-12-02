// python
import sys


import re

NUMBER = re.compile(r"-?\d+(\.\d+)?", re.ASCII)


class DeviceStats:
    def __init__(self):
        pass  # Add any state you need here.

    def add_reading(self, raw):
        """Parse 'key=value key=value ...'. Return True if stored, False if ignored."""
        return True

    def get_stats(self, device):
        """Return (min, max, average, count) of the device's temperatures, or None."""
        min_val= min(device)
        max_val= max(device)
        #mean_val= average(device)
        #count_val= count(device)
        return (min_val,max_val)

def main():
    stats = DeviceStats()
    for raw_line in sys.stdin:
        line = raw_line.rstrip("\n")
        if not line.strip():
            continue
        cmd, _, rest = line.partition(" ")
        if cmd == "READ":
            print("stored" if stats.add_reading(rest) else "ignored")
        elif cmd == "STATS":
            s = stats.get_stats(rest.strip())
            print("none" if s is None else f"min={s[0]:.1f} max={s[1]:.1f} avg={s[2]:.2f} n={s[3]}")


if __name__ == "__main__":
    main()