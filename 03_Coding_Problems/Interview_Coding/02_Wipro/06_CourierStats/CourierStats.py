class CourierStats:
    def __init__(self):
        self.carriers = set()
        self.total = {}
        self.on_time = {}

    def register_carrier(self, carrier_id):
        self.carriers.add(carrier_id)

    def record_delivery(self, carrier_id, on_time):
        if carrier_id not in self.carriers:
            return False
        self.total[carrier_id] = self.total.get(carrier_id, 0) + 1
        if on_time:
            self.on_time[carrier_id] = self.on_time.get(carrier_id, 0) + 1
        return True

    def get_on_time_percentage(self, carrier_id):
        #print("carrier_id",carrier_id)
        total = self.total.get(carrier_id, 0) 
        #print("total",total)
        if total == 0:
            return 0.0
        return (self.on_time.get(carrier_id, 0) / total) * 100


def main():
    stats = CourierStats()
    for line in sys.stdin:
        p = line.split()
        if not p:
            continue
        if p[0] == "CARRIER":
            stats.register_carrier(p[1])
        elif p[0] == "DELIVERY":
            print("stored" if stats.record_delivery(p[1], p[2] == "ONTIME") else "ignored")
        elif p[0] == "RATE":
            print(f"{stats.get_on_time_percentage(p[1]):.1f}")


if __name__ == "__main__":
    main()