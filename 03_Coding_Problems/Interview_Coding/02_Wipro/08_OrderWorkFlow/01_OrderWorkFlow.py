import sys


class OrderWorkflow:
    TRANSITIONS = {
        "PAY": {"CREATED": "PAID"},
        "SHIP": {"PAID": "SHIPPED"},
        "DELIVER": {"SHIPPED": "DELIVERED"},
        "CANCEL": {"CREATED": "CANCELLED", "PAID": "CANCELLED"},
    }

    def __init__(self):
        self.states = {}
        self.histories = {}

    def create_order(self, order_id):
        """Create an order in state CREATED. Return False if it already exists."""
        if order_id in self.states:
            return False
        self.states[order_id] = "CREATED"
        self.histories[order_id] = ["CREATED"]
        return True

    def apply(self, order_id, event):
        """Apply PAY, SHIP, DELIVER or CANCEL. Return True if the transition is valid."""
        current_state = self.states.get(order_id)
        if current_state is None:
            return False
        next_state = self.TRANSITIONS.get(event, {}).get(current_state)
        if next_state is None:
            return False
        self.states[order_id] = next_state
        self.histories[order_id].append(next_state)
        return True

    def get_state(self, order_id):
        """Return the current state, or None."""
        return self.states.get(order_id)

    def get_history(self, order_id):
        """Return the list of states the order has been in, oldest first."""
        return self.histories.get(order_id, []).copy()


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
