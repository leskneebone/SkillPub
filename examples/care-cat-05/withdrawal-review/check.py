"""Check the fictional F7 observations offline. No live requests."""
import csv
from pathlib import Path

STAGES = ["receipt", "cutoff", "failed_build", "reissue", "weekly"]
CHANNELS = ["page", "api", "index", "bulk", "old_url", "origin_old", "cache_old"]


def check(rows):
    if [row["stage"] for row in rows] != STAGES:
        raise ValueError("Missing or out-of-order rehearsal stage")
    times = [int(row["minutes"]) for row in rows]
    if times[0] != 0 or any(a >= b for a, b in zip(times, times[1:])):
        raise ValueError("Invalid elapsed times")
    if times[1] > 24 * 60:
        raise ValueError("Suppression verified after one day")
    if times[-1] < 7 * 24 * 60:
        raise ValueError("Weekly check too early")
    for row in rows:
        stage = row["stage"]
        for channel in CHANNELS:
            if stage == "receipt":
                expected = "stale"
            elif channel in ("old_url", "origin_old", "cache_old"):
                expected = "blocked"
            elif stage in ("cutoff", "failed_build"):
                expected = "blocked"
            else:
                expected = "clean"
            if row[channel] != expected:
                raise ValueError(f"{stage} / {channel} expected {expected}")
    return times[1], times[3]


if __name__ == "__main__":
    with Path(__file__).with_name("drill.csv").open(newline="") as data:
        rows = list(csv.DictReader(data))
    cutoff, reissue = check(rows)
    print(f"F7 verified suppression at {cutoff} min, clean reissue at {reissue} min")
    late = [dict(row, minutes=str(t)) for row, t in zip(rows, [0, 1441, 1450, 1500, 10080])]
    variants = [late, rows[:-1]]
    for stage, field in [(1, "api"), (1, "cache_old"), (2, "bulk"),
                         (3, "old_url"), (3, "origin_old"), (4, "bulk")]:
        trial = [row.copy() for row in rows]
        trial[stage][field] = "stale"
        variants.append(trial)
    for variant in variants:
        try:
            check(variant)
        except ValueError:
            continue
        raise AssertionError("Accepted a defective rehearsal")
    print(f"Rejected {len(variants)} altered rehearsals")
