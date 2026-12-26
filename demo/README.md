# Demo: downlink window planning

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every item, priority, size, and window in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 window_demo.py

## What it does

1. It receives 10 invented items, each with an identifier, a priority, and a size, and 2 invented windows with capacities of 30 and 20.
2. Intake rejects a duplicate item, a missing identifier, a missing size, and an invalid size, which leaves 6 accepted items.
3. It considers accepted items in priority order against the remaining capacity of each window.
4. It places item 1, item 2, and item 4 in window 1, and item 3 and item 6 in window 2, with a planned size of 50 out of 50.
5. It reports item 5 as queued for a later window. It sends no transmission, and the transmissions sent count stays at zero.

## Expected result

Six items are accepted and four are rejected, one for each named reason. Five items are placed and one item is queued. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Arthel product and not flight software. It processes no real satellite data, reads no live feed, models no link quality, and sends nothing to any ground system.
