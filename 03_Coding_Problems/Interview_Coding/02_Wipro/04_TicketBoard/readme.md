Question
You inherit TicketBoard, part of a customer-support backend. Each ticket has an id, an assigned agent and a status of OPEN, PENDING or CLOSED.

Intended behaviour:
- add_ticket(ticket_id, agent, status) stores a ticket and returns True; it returns False, changing nothing, if the id already exists or the status is not one of the three.
- close(ticket_id) sets a ticket to CLOSED and returns True; it returns False for an unknown ticket or one that is already closed.
- count_open(agent) returns how many tickets assigned to that agent have the status OPEN.

The starter code includes a stdin driver (ADD, OPEN and CLOSE commands). A test that adds open tickets reports that the agent has none. Run the code, find the cause and fix it with a minimal change. Do not change the driver.

How to answer: Run or read `TicketBoard.count_open(self, agent)` in the editor to reproduce why open tickets are not counted. State the root cause in chat first, then make the smallest edit inside `TicketBoard` without rewriting the class or changing `main()`. Re-run the visible test and explain in chat what else in Python string comparison or `TicketBoard` this issue could affect. Ask me if anything is unclear.

Your answer
I ran the code first and checked the log carefully. It pointed me to line number 22 where I see the problem. I quickly navigate to identify what was the problem and encounter keyword "is" which is not correct way to assign a value to variable. I replaced it with "=="