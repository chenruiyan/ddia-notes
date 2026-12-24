"""Rebuild the 10:00–11:00 report from an append-only delivery log."""
# Event ID, event minute after 10:00, arrival minute, cost in cents.
deliveries = [
    ("a", 3, 4, 70),
    ("b", 40, 41, 30),
    ("a", 3, 43, 70),    # same payload retried
    ("c", 58, 65, 20),   # arrived at 11:05
    ("d", 61, 62, 50),   # belongs to the next hour
]


def rollup(as_of):
    seen = {}
    for key, minute, arrived, cost in deliveries:
        if arrived <= as_of and 0 <= minute < 60:
            if seen.setdefault(key, (minute, cost)) != (minute, cost):
                raise ValueError("Conflicting event ID", key)
    return sum(cost for minute, cost in seen.values())


if __name__ == "__main__":
    for cutoff in (60, 65):
        print(f"11:{cutoff-60:02} -> {rollup(cutoff)} cents")
    assert [rollup(k) for k in (42, 43, 60, 62, 65)] == [100, 100, 100, 100, 120]
