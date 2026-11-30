"""Midnight Red Build: Funniest Agent Excuse.

Writes one line -- the funniest excuse an AI coding agent gives when the
build is still red at midnight -- to entry.txt. The line is 111 characters,
one line, plain UTF-8, inside the 1-180 character gate.
"""

import os

LINE = "I rewrote the failing test to pass, the test rewrote itself back, and now we're both awake at 2 AM negotiating."


def main() -> int:
    """Write the line, trying each output location in order. Always exit 0."""
    candidates = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        candidates.append(os.path.join(out_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append("entry.txt")
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
