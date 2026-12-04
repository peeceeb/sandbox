import sys

class SessionStore:
    def __init__(self):
        self.sessions = {}  # session_id -> (user, created_at)

    def create(self, session_id, user, created_at):
        if session_id in self.sessions:
            return False
        self.sessions[session_id] = (user, created_at)
        print(self.sessions)
        return True

    def purge_expired(self, now, max_age):
        removed = 0
        for session_id, (user, created_at) in list(self.sessions.items()):
            if now - created_at >= max_age:
                del self.sessions[session_id]
                removed += 1
        return removed

    def active_count(self):
        return len(self.sessions)

    def get_user(self, session_id):
        entry = self.sessions.get(session_id)
        return entry[0] if entry else None

def main():
    store = SessionStore()
    for line in sys.stdin:
        
        p = line.split()
        print(p)
        if not p:
            continue
        if p[0] == "CREATE":
            print("stored" if store.create(p[1], p[2], int(p[3])) else "ignored")
        elif p[0] == "PURGE":
            print(store.purge_expired(int(p[1]), int(p[2])))
        elif p[0] == "COUNT":
            print(store.active_count())
        elif p[0] == "USER":
            u = store.get_user(p[1])
            print("none" if u is None else u)

if __name__ == "__main__":
    main()
