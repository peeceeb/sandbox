Question
You inherit CourierStats, part of a parcel-delivery backend. It tracks, for each registered carrier, how many deliveries were made and how many arrived on time.

Intended behaviour:
- register_carrier(carrier_id) registers a carrier.
- record_delivery(carrier_id, on_time) records one delivery and returns True; for an unregistered carrier it records nothing and returns False.
- get_on_time_percentage(carrier_id) returns the percentage (0-100) of that carrier's deliveries that were on time, or 0.0 for a carrier with no deliveries or an unknown carrier.

The starter code includes a stdin driver (CARRIER, DELIVERY and RATE commands; the rate is printed with one decimal). A test with several deliveries for one carrier reports the wrong percentage. Run the code, find the cause and fix it with a minimal change. Do not change the driver.

How to answer: Run or trace `CourierStats.get_on_time_percentage(self, carrier_id)` in the editor to reproduce the wrong on-time rate. State the root cause in chat first, then make the smallest edit inside `CourierStats` in the editor without rewriting the code or altering `main()`. Re-run the visible test and mention in chat what edge cases or callers this fix could affect. Ask me if anything is unclear.