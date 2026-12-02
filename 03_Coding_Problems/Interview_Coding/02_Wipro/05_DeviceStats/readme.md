Question
A smart-home hub sends readings as text lines of key=value pairs separated by spaces, in any order, for example 'device=thermo1 temp=21.5 mode=HEAT'. Implement on DeviceStats:

1) add_reading(raw): parse one line and store the reading, returning True; return False and ignore the line if any token does not contain exactly one '=', the device value is missing or empty, the temp key is missing, or the temperature is not a decimal number such as 21, 21.5 or -3.5 (no exponent, no leading '+', and digits on both sides of any decimal point). Other keys are ignored; if a key appears twice, the last one wins.

2) get_stats(device): Return a tuple (min, max, average, count) with the minimum, maximum, average and number of the device's stored temperatures, or None for an unknown device.

The stdin driver prints 'min=.. max=.. avg=.. n=..' (min and max with one decimal, the average with two), or 'none'.

How to answer: Edit the existing `DeviceStats` class in the editor and explain your solution in chat. Implement `add_reading(self, raw)` and `get_stats(self, device)` without rewriting the starter file or changing `main()` or existing method signatures. Walk through your token validation, duplicate-key handling, aggregation state, and time/space complexity in chat, then run or trace the visible test. Ask me if anything is unclear.

Your answer
THis is pretty complex problem to debug....Part 1 is relatively easier.... However, 