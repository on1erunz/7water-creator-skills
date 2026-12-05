#!/usr/bin/env python3
"""Regression tests for lint_draft.py."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path


SCRIPT = Path(__file__).with_name("lint_draft.py")

BAD_CASES = [
    "真正值得追求的，不是从此什么都不干，而是慢慢拥有一种能力。",
    "并不是你不努力，而是这个系统在消耗你。",
    "并非所有人都适合上班，而是很多人没有别的选择。",
    "不要继续硬卷，要把力气放回自己身上。",
    "这个问题没有消失，而是换了一种形式。",
    "重点不是赚钱，是重新拿回时间。",
    "你要慢慢获得时间主权，而不是把最好的八小时继续卖掉。",
    "别再只追热点，要建立自己的判断。",
]

GOOD_CASES = [
    "真正值得追求的，是慢慢长出一种能力。",
    "更准确地说，问题落在时间主权上。",
    "把力气放回自己身上，先恢复判断力。",
    "你要慢慢获得时间主权，留住一天里最好的八小时。",
]


def run_lint(text: str) -> subprocess.CompletedProcess[str]:
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as handle:
        handle.write(text)
        path = Path(handle.name)
    try:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(path)],
            text=True,
            encoding="utf-8",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
    finally:
        path.unlink(missing_ok=True)


def main() -> int:
    failures: list[str] = []

    for text in BAD_CASES:
        result = run_lint(text)
        if result.returncode != 1 or "BANNED_PATTERNS_FOUND" not in result.stdout:
            failures.append(f"Expected a detected pattern: {text}\n{result.stdout}{result.stderr}")

    for text in GOOD_CASES:
        result = run_lint(text)
        if result.returncode != 0:
            failures.append(f"Expected OK but got failure: {text}\n{result.stdout}{result.stderr}")

    if failures:
        print("\n".join(failures))
        return 1

    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
