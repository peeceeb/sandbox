
import sys


class LeagueTable:
    def __init__(self):
        self.points = {}
        self.goal_diff = {}

    def record_match(self, home, away, home_goals, away_goals):
        for team in (home, away):
            self.points.setdefault(team, 0)
            self.goal_diff.setdefault(team, 0)
        self.goal_diff[home] += home_goals - away_goals
        self.goal_diff[away] += away_goals - home_goals
        if home_goals > away_goals:
            self.points[home] += 3
        elif home_goals < away_goals:
            self.points[away] += 3
        else:
            self.points[home] += 1
            self.points[away] += 1

    def get_table(self):
        return sorted(
            self.points,
            key=lambda t: (-self.points[t], -self.goal_diff[t], t) ##Remember
        )


def main():
    league = LeagueTable()
    for line in sys.stdin:
        p = line.split()
        if not p:
            continue
        if p[0] == "MATCH":
            league.record_match(p[1], p[2], int(p[3]), int(p[4]))
        elif p[0] == "TABLE":
            t = league.get_table()
            print(" ".join(t) if t else "none")


if __name__ == "__main__":
    main()