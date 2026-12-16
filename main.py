#!/usr/bin/env python3
"""Write the one-line excuse for the load-bearing workaround contest."""

from pathlib import Path

LINE = (
    "In my defense, I said temporary before three clients built their "
    "error handling around that fallback's typos in production; now "
    "removing it is a breaking change with a pager attached."
)


def output_path() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> int:
    output_path().write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
