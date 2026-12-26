"""Downlink window planning reference demo.

Plain Python, no external packages, no network calls.
Every item, priority, size, and window below is invented for illustration.
This plans no real transmission and sends nothing.
"""


KNOWN_PRIORITIES = ["critical", "routine", "bulk"]

SAMPLE_WINDOWS = [
    {"id": "window 1", "capacity": 30},
    {"id": "window 2", "capacity": 20},
]

SAMPLE_ITEMS = [
    {"id": "item 1", "priority": "critical", "size": 12},
    {"id": "item 2", "priority": "critical", "size": 10},
    {"id": "item 3", "priority": "routine", "size": 15},
    {"id": "item 4", "priority": "routine", "size": 8},
    {"id": "item 5", "priority": "bulk", "size": 10},
    {"id": "item 6", "priority": "bulk", "size": 5},
    {"id": "item 6", "priority": "bulk", "size": 5},
    {"id": "", "priority": "critical", "size": 5},
    {"id": "item 9", "priority": "routine", "size": None},
    {"id": "item 10", "priority": "routine", "size": 0},
]


def plan(items, windows):
    accepted = []
    rejections = []
    seen_ids = set()

    for item in items:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        size = item.get("size")
        if size is None:
            rejections.append("missing size")
            continue
        if size <= 0:
            rejections.append("invalid size")
            continue
        priority = item.get("priority", "")
        if priority not in KNOWN_PRIORITIES:
            rejections.append("unknown priority")
            continue
        seen_ids.add(item_id)
        accepted.append(item)

    rank = {name: index for index, name in enumerate(KNOWN_PRIORITIES)}
    ordered = sorted(accepted, key=lambda entry: rank[entry["priority"]])

    remaining = {window["id"]: window["capacity"] for window in windows}
    window_order = [window["id"] for window in windows]
    assigned = {}
    queued = []
    planned_size = 0

    for item in ordered:
        placed = None
        for window_id in window_order:
            if item["size"] <= remaining[window_id]:
                placed = window_id
                break
        if placed is None:
            queued.append(item["id"])
        else:
            remaining[placed] -= item["size"]
            assigned[item["id"]] = placed
            planned_size += item["size"]

    return {
        "received": len(items),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "assigned": assigned,
        "queued": sorted(queued),
        "planned_size": planned_size,
        "total_capacity": sum(window["capacity"] for window in windows),
        "transmissions_sent": 0,
    }


def main():
    result = plan(SAMPLE_ITEMS, SAMPLE_WINDOWS)

    print("Downlink window planning reference demo")
    print("All sample items, priorities, sizes, and windows are invented.")
    print(f"Items received: {result['received']}")
    print(f"Items accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for item_id in sorted(result["assigned"]):
        print(f"Planned: {item_id} in {result['assigned'][item_id]}")
    print(f"Queued for a later window: {', '.join(result['queued'])}")
    print(f"Planned size: {result['planned_size']} of {result['total_capacity']}")
    print(f"Transmissions sent: {result['transmissions_sent']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "invalid size",
        "missing identifier",
        "missing size",
    ]
    assert result["assigned"] == {
        "item 1": "window 1",
        "item 2": "window 1",
        "item 3": "window 2",
        "item 4": "window 1",
        "item 6": "window 2",
    }
    assert result["queued"] == ["item 5"]
    assert result["planned_size"] == 50
    assert result["total_capacity"] == 50
    assert result["transmissions_sent"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()
