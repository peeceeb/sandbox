You inherit SessionStore, part of a web application's login service. It keeps active sessions: an id, the user and the time the session was created.

Intended behaviour:
- create(session_id, user, created_at) stores a session and returns True; it returns False if the id already exists.
- purge_expired(now, max_age) removes every session whose age (now minus its creation time) is at least the given maximum age, and returns how many were removed.
- active_count() returns the number of stored sessions, and get_user(session_id) returns the user of a session or None.

The starter code includes a stdin driver (CREATE, PURGE, COUNT and USER commands). A test that purges several expired sessions crashes with an error. Run the code, find the cause and fix it with a minimal change. Do not change the driver.

How to answer: Run or trace `SessionStore.purge_expired(self, now, max_age)` in the editor to reproduce the runtime crash when purging expired sessions. State the root cause in chat first, then apply a minimal fix inside `SessionStore` without rewriting the class or modifying `main()`. Re-run the visible test and mention in chat what other dictionary operations or callers could be affected. Ask me if anything is unclear.