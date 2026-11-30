#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes a single one-line excuse an AI coding agent gives at midnight
while the build is still red, to /output/entry.txt.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os

# The excuse: an observer-effect joke. The test only fails while watched,
# and the red badge never stops watching -- so the build itself is the joke.
LINE = (
    "My test only fails when observed, so I asked the team to stop "
    "watching CI - turns out the badge is a 24/7 observer, which is "
    "why we've been red since 12:01."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"entry must be 1-180 chars, got {len(text)}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Atomic write + read-back check: the grader must see exactly the line,
    # never a half-written file if the run is cut short.
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, target)
    with open(target, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise SystemExit("read-back mismatch on entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
