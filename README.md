# Downlink window pattern

A pattern note and a small runnable reference demo for planning which queued items fit into available downlink windows when communication time is limited. The pattern connects to Arthel, a space native compute concept and interactive prototype by Nirmeet Rao. Arthel processes satellite data close to its source, with sensor side computing and the ArthelOS runtime, for constrained power, thermal, and communication conditions.

## The problem

A downlink window has a fixed capacity, and that capacity can be spent only once. An item counted twice can appear in two windows at the same time, which makes the plan look complete when it is not. An item with no size recorded cannot be judged against any window at all. An item that partly fits a window still cannot be sent whole in that window.

The fix is to plan at intake, before any transmission step runs. An item needs an identifier, a known priority, and a positive size. Accepted items are considered in priority order. Each item is placed in the earliest window whose remaining capacity covers its full size, and the capacity it uses is subtracted at once. An item that fits no window stays queued for a later window. The check itself sends nothing, so the plan stays a plan rather than an action.

## What the pattern requires

1. Every item carries an identifier, a priority, and a size.
2. Intake rejects an item with no identifier as a missing identifier and a repeated identifier as a duplicate item.
3. Intake rejects an item with no size as a missing size and an item whose size is not positive as an invalid size.
4. Intake rejects an item whose priority is outside the known set as an unknown priority.
5. The known priority list is held in one place, so every item is judged against the same set.
6. Accepted items are considered in priority order, with critical before routine and routine before bulk.
7. An item is placed only when its full size fits the remaining capacity of a window.
8. Capacity used by a placed item is subtracted at once, so no unit of capacity is spent twice.
9. An item that fits no window is reported as queued, with no partial placement.
10. No transmission is sent by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented items and 2 invented windows into the check. Six items are accepted, four are rejected for four named reasons, five items are placed across the two windows, and one item stays queued. It reports a planned size of 50 out of a total capacity of 50, and the transmissions sent count stays at zero. All of its built in checks pass.

The docs folder holds the pattern note: why planning happens before transmission, why each unit of capacity is spent once, and what the demo does and does not model.

## What this is not

This demo is not the Arthel product and it is not flight software. It works on invented items in memory only, reads no file from disk, and contacts no satellite or ground system. A real system would add the steps this demo does not model, such as live window schedules, link quality, and an actual transmission flow. None of those are modeled here. No metrics, users, or outcomes are claimed for Arthel.

## Links

1. Portfolio: https://nirmeetrao.com
2. GitHub: https://github.com/Zaczee77
3. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
