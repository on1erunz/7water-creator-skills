"""Check paragraph identity and multiplicity without modifying either file."""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import re


def load(path):
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".json":
        parts = json.loads(text)
    else:
        parts = re.split(r"\n(?:[ \t]*\n)+", text.strip("\n"))
    if not isinstance(parts, list) or not all(isinstance(x, str) for x in parts):
        raise ValueError("expected an array of strings")
    if not any(x.strip() for x in parts):
        raise ValueError("empty document")
    return parts


def compare(source, result):
    positions = defaultdict(deque)
    for i, part in enumerate(source, 1):
        positions[part].append(i)
    order = [positions[p].popleft() if positions[p] else None for p in result]
    missing = sorted(i for queue in positions.values() for i in queue)
    extra = [i for i, origin in enumerate(order, 1) if origin is None]
    return dict(ok=not (missing or extra), original_order_in_result=order,
                missing_original=missing, unmatched_result=extra)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        report = compare(load(args.before), load(args.after))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
