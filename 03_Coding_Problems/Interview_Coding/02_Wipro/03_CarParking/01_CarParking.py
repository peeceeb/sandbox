import sys
import re

DAILY_CAP = 20


class ParkingLog:
    def __init__(self):
        self.visits = []

    def add_visit(self, raw):
        """Parse 'plate,HH:MM,HH:MM' and store the visit. Return True if stored, False if ignored."""
        fields = raw.split(",")

        if len(fields) != 3:
            return False

        plate = fields[0].strip()
        entry = fields[1].strip()
        exit_time = fields[2].strip()

        if not plate:
            return False

        def parse_time(value):
            if not re.fullmatch(r"\d{2}:\d{2}", value):
                return None

            hours, minutes = map(int, value.split(":"))

            if hours > 23 or minutes > 59:
                return None

            return hours * 60 + minutes

        start = parse_time(entry)
        end = parse_time(exit_time)

        if start is None or end is None or end <= start:
            return False

        duration = end - start

        if duration <= 15:
            fee = 0
        else:
            fee = min(DAILY_CAP, ((duration + 59) // 60) * 2)

        self.visits.append((plate, fee))
        return True

    def get_total_fee(self, plate):
        """Return the total fee for the plate (0 if unknown)."""
        return sum(
            fee for stored_plate, fee in self.visits
            if stored_plate == plate
        )

    def get_top_spender(self):
        """Return the plate with the highest total fee, or None."""
        if not self.visits:
            return None

        totals = {}

        for plate, fee in self.visits:
            totals[plate] = totals.get(plate, 0) + fee

        return min(totals, key=lambda p: (-totals[p], p))


def main():
    log = ParkingLog()
    for raw_line in sys.stdin:
        line = raw_line.rstrip("\n")
        if not line.strip():
            continue
        cmd, _, rest = line.partition(" ")
        if cmd == "VISIT":
            print("stored" if log.add_visit(rest) else "ignored")
        elif cmd == "FEE":
            print(log.get_total_fee(rest.strip()))
        elif cmd == "TOP":
            plate = log.get_top_spender()
            print("none" if plate is None else f"{plate}={log.get_total_fee(plate)}")


if __name__ == "__main__":
    main()


###Remember alll