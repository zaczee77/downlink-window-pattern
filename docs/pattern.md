# Pattern note: plan the window before spending it

## Why planning happens before transmission

A window is brief, and time spent deciding during the window is time the window cannot give back. Checking identifier, priority, size, and fit ahead of the window puts the decision where it costs nothing but waiting, and leaves the window itself for the transmission step alone.

## Why priority order comes before arrival order

The earliest item to queue is not always the item that matters most. Sorting accepted items by priority gives critical items first claim on window capacity, routine items use what follows, and bulk items take what remains. An item that fits no window stays queued rather than displacing a more urgent item that was judged after it.

## Why each unit of capacity is spent once

A window plan only means something when placement updates the remaining capacity at once. The demo keeps a running remainder for each window and admits an item only when its full size fits what remains. An item that partly fits stays queued whole, so the plan never reports a placement the window cannot finish.

## Why a rejected item is never placed

An item with no identifier cannot be tracked, and an item with a repeated identifier would be counted twice. An item with no size, or a size that is not positive, cannot be judged against any window. An item with a priority nobody defined cannot be placed in the order. Naming the reason for each rejection lets the source fix the record and resubmit it, instead of the gap surfacing later as a missing result.

## Why the check sends nothing

Planning is a separate step from transmission. Sending has its own constraints and its own confirmation. Keeping the transmissions sent count at zero makes that boundary explicit and keeps a planning demo from standing in for a communication flow it does not model.

## What the demo models

1. An item list with identifiers, priorities, and sizes.
2. A window list with capacities.
3. A known priority list held in one place.
4. Intake checks for identifier presence, duplicates, size presence, positive size, and known priority.
5. Priority ordering of accepted items.
6. Placement into the earliest window with enough remaining capacity.
7. A queued list for items that fit no window.
8. A count of transmissions sent, which stays at zero.

## What the demo does not model

1. Real window schedules. The demo uses invented windows in memory only.
2. Link quality or weather. The demo models capacity only.
3. A transmission flow. The demo sends nothing and schedules nothing.
4. Flight rules. The demo encodes no mission or safety requirement.

## Grounding

The pattern connects to Arthel, a space native compute concept and interactive prototype by Nirmeet Rao, processing satellite data close to its source with sensor side computing and the ArthelOS runtime for constrained power, thermal, and communication conditions. No metrics, users, or outcomes are claimed for Arthel. The demo is framed as a reference demo only, and the items, priorities, sizes, and windows in the demo are invented for illustration.
