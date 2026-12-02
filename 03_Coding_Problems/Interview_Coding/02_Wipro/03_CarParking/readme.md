Question
A car park records each visit as a line 'plate,HH:MM,HH:MM' (entry time, then exit time on the same day, 24-hour clock). Implement on ParkingLog:

1) add_visit(raw): parse and store a visit and return True, or return False and ignore the line if it does not have exactly three comma-separated fields, the plate is empty after trimming, either time is not a valid two-digit HH:MM (hours 00-23, minutes 00-59; '24:00' and '9:30' are invalid), or the exit time is not later than the entry time.

The fee for one visit is: free if the visit lasts 15 minutes or less; otherwise 2 per started hour (so 16-60 minutes costs 2, 61-120 minutes costs 4, and so on), capped at 20 per visit.

2) get_total_fee(plate): the total of the fees of all stored visits for the plate (0 for an unknown plate).

3) get_top_spender(): the plate with the highest total fee, ties broken by the alphabetically first plate, or None if no visit has been stored (a plate whose visits were all free still counts).

The stdin driver prints 'plate=fee' for the top spender, or 'none'.

How to answer: Implement the required methods in the editor on `ParkingLog` and explain your approach in chat. Complete `add_visit(self, raw)`, `get_total_fee(self, plate)`, and `get_top_spender(self)` without altering existing signatures or the `main()` driver. Share your time-parsing rules, fee calculation, and time/space complexity in chat before or while coding, then run or trace the visible test. Ask me if anything is unclear.

Your answer
### **Approach**

I used a list to store every valid parking visit as `(plate, fee)`.

1\. `add_visit()`

- Split the input into three fields and validate the plate and time format.
- Convert entry and exit times into minutes.
- Calculate the parking duration.
- Apply the fee rules: up to 15 minutes is free; otherwise, charge 2 for every started hour, capped at 20.
- Store valid visits and return `True`; reject invalid visits with `False`.

2\. `get_total_fee(plate)`

- Iterate through stored visits and add fees for the requested plate.
- Return 0 if the plate has no visits.

3\. `get_top_spender()`

- Calculate the total fee for each plate using a dictionary.
- Select the plate with the highest total.
- If multiple plates have the same total, choose alphabetically first.
- Return `None` if there are no valid visits.

### **Complexity**

Let:

- V = total number of valid visits.
- P = number of unique vehicle plates.

| Method              | Time complexity |
| ------------------- | --------------- |
| `add_visit()`       | O(1)            |
| `get_total_fee()`   | O(V)            |
| `get_top_spender()` | O(V + P)        |

**Space complexity:** O(V + P), because visits and aggregated totals are stored.

### **Trade-offs**

- A list makes adding visits simple and efficient, but calculating an individual plate's total requires scanning all visits.
- A dictionary aggregates totals efficiently when finding the top spender.
- For a much larger dataset, I would maintain a running total per plate in a dictionary. This would make `get_total_fee()` O(1) and avoid recalculating totals for every top-spender request, at the cost of maintaining additional state.

**Overall:** I chose a simple list-based implementation because it is easy to maintain, satisfies the requirements, and is appropriate for a small-to-medium number of parking visits.