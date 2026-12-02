Question
You inherit LeagueTable, part of a football league backend. A win is worth 3 points, a draw 1 point and a loss 0.

Intended behaviour:
- record_match(home, away, home_goals, away_goals) records a finished match. A team appears in the table once it has played a match.
- get_table() returns the team names ordered by points (highest first), then by goal difference (highest first), then by team name in alphabetical order.

The starter code includes a stdin driver (MATCH and TABLE commands). In a test where two teams have the same points and the same goal difference, they are listed in the wrong order. Run the code, find the cause and fix it with a minimal change. Do not change the driver.

How to answer: Run or trace `LeagueTable.get_table(self)` in the editor to reproduce the wrong team ordering on tied points and goal difference. Explain the root cause in chat, then make a minimal change to `LeagueTable` in the editor without rewriting the class or modifying `main()`. Re-run the visible test and state in chat how your change impacts sorting across all tie-breaking levels. Ask me if anything is unclear.