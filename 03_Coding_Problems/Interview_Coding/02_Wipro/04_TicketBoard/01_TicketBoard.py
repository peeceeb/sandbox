// python
import sys


class TicketBoard:
    def __init__(self):
        self.tickets = {}  # ticket_id -> [agent, status]

    def add_ticket(self, ticket_id, agent, status):
        if ticket_id in self.tickets or status not in ("OPEN", "PENDING", "CLOSED"):
            return False
        self.tickets[ticket_id] = [agent, status]
        return True

    def close(self, ticket_id):
        ticket = self.tickets.get(ticket_id)
        if ticket is None or ticket[1] == "CLOSED":
            return False
        ticket[1] = "CLOSED"
        return True

    def count_open(self, agent):
        return sum(1 for a, s in self.tickets.values() if a == agent and s == "OPEN")


def main():
    board = TicketBoard()
    for line in sys.stdin:
        p = line.split()
        if not p:
            continue
        if p[0] == "ADD":
            print("stored" if board.add_ticket(p[1], p[2], p[3]) else "ignored")
        elif p[0] == "OPEN":
            print(board.count_open(p[1]))
        elif p[0] == "CLOSE":
            print("ok" if board.close(p[1]) else "no")


if __name__ == "__main__":
    main()