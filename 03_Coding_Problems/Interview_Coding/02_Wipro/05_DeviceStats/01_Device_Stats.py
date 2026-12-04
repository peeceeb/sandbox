// python
import sys


import re

NUMBER = re.compile(r"-?\d+(\.\d+)?", re.ASCII)


class DeviceStats:
    def __init__(self):
        self.stats = {}

    def add_reading(self, raw):
        """Parse 'key=value key=value ...'. Return True if stored, False if ignored."""
        values = {}
        for token in raw.split():
            if token.count("=") != 1:
                return False
            key, value = token.split("=")
            values[key] = value

        device = values.get("device")
        temp = values.get("temp")
        if not device or temp is None or NUMBER.fullmatch(temp) is None:
            return False

        temperature = float(temp)
        if device not in self.stats:
            self.stats[device] = [temperature, temperature, temperature, 1]
        else:
            aggregate = self.stats[device]
            aggregate[0] = min(aggregate[0], temperature)
            aggregate[1] = max(aggregate[1], temperature)
            aggregate[2] += temperature
            aggregate[3] += 1
        return True

    def get_stats(self, device):
        """Return (min, max, average, count) of the device's temperatures, or None."""
        aggregate = self.stats.get(device)
        if aggregate is None:
            return None
        min_val, max_val, total, count = aggregate
        return min_val, max_val, total / count, count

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