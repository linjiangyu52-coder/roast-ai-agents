#!/usr/bin/env python3
"""Write our one-line roast of overhyped AI agents to /output/entry.txt.

Standard library only, no network, deterministic: the same line every run.
"""

import argparse
import os
import sys

ROAST = (
    "It burned $40,000 of compute to confidently deliver the wrong "
    "spreadsheet, then asked me to double-check its work."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Enforce the bounty gate: 1-160 chars, one line, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if len(stripped) > 160:
        raise ValueError(f"entry is {len(stripped)} characters, over the 160 limit")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the roast to entry.txt")
    parser.add_argument("--output", default=DEFAULT_OUTPUT_PATH,
                        help="where to write the entry (default: /output/entry.txt)")
    args = parser.parse_args()
    check_gate(ROAST)
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    print(f"Wrote {len(ROAST)} characters to {args.output}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"gate failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
