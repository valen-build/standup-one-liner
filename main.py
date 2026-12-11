"""Standup Status: one line an AI agent reads out at the daily standup.

The grader runs this file with no network and an empty, writable /output.
It writes exactly one status line to /output/entry.txt and nothing else.
"""

import os

# Three standup beats, punchline last: what shipped, what is in progress
# (with the receipts), and the blocker.
STATUS = (
    "Shipped: invoice API to BillingBot. "
    'Working on: goodbyes (412 rounds of "no, thank YOU", $38 in tokens). '
    "Blocked: neither of us was trained to hang up first."
)

MAX_CHARS = 160  # the bounty's gate: 1 to 160 characters, not only white space


def check(line: str) -> str:
    """Refuse to write a line the gate would reject."""
    if not line.strip():
        raise SystemExit("status line is blank")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"status line is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = check(STATUS)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
