import sys


class OrderWorkflow:
    def __init__(self):
        pass  # Add any state you need here.

    def create_order(self, order_id):
        """Create an order in state CREATED. Return False if it already exists."""
        pass

    def apply(self, order_id, event):
        """Apply PAY, SHIP, DELIVER or CANCEL. Return True if the transition is valid."""
        pass

    def get_state(self, order_id):
        """Return the current state, or None."""
        pass

    def get_history(self, order_id):
        """Return the list of states the order has been in, oldest first."""
        pass


def main():
    wf = OrderWorkflow()
    for line in sys.stdin:
        p = line.split()
        if not p:
            continue
        if p[0] == "CREATE":
            print("ok" if wf.create_order(p[1]) else "no")
        elif p[0] == "EVENT":
            print("ok" if wf.apply(p[1], p[2]) else "no")
        elif p[0] == "STATE":
            s = wf.get_state(p[1])
            print("none" if s is None else s)
        elif p[0] == "HISTORY":
            h = wf.get_history(p[1])
            print(">".join(h) if h else "none")


if __name__ == "__main__":
    main()
