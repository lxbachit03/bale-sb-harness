"""Select one review from anonymous, current evidence supplied on stdin."""
import argparse
from datetime import datetime, timedelta, timezone
import json
import sys


def instant(value):
    when = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if when.tzinfo is None:
        raise ValueError("include a UTC offset or Z")
    return when.astimezone(timezone.utc)


def choose(rows, now):
    if not isinstance(rows, list):
        raise ValueError("expected a JSON list")
    due, pending = [], []
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or set(row) - {"state", "at"}:
            raise ValueError("use only state and at")
        state = row.get("state")
        if state in ("gap", "assisted", "claimed"):
            priority, action = {"gap": (0, "repair"), "assisted": (2, "transfer"),
                                "claimed": (3, "diagnose")}[state]
            due.append((priority, now, index, action))
        elif state in ("independent", "recalled"):
            # Both intervals start at the first independent demonstration.
            start = instant(row["at"])
            if start > now:
                raise ValueError("future evidence")
            day7 = start + timedelta(days=7)
            if state == "recalled" and now < start + timedelta(hours=48):
                raise ValueError("recall is too early")
            when = day7 if state == "recalled" else start + timedelta(hours=48)
            if when <= now:
                due.append((1, when, index, "day7" if now >= day7 else "recall"))
            else:
                pending.append(when)
        elif state != "retained":
            raise ValueError("unknown evidence state")
    if due:
        _, _, index, action = min(due)
        return {"index": index, "action": action}
    result = {"action": "advance" if rows else "diagnose"}
    if pending:
        result["next_due"] = min(pending).isoformat()
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--now", help="ISO time with offset for a reproducible replay")
    args = parser.parse_args()
    try:
        now = instant(args.now) if args.now else datetime.now(timezone.utc)
        print(json.dumps(choose(json.load(sys.stdin), now)))
    except (ValueError, KeyError, AttributeError, TypeError, OverflowError):
        parser.error("invalid state or timestamp; verify evidence before selecting a review")
