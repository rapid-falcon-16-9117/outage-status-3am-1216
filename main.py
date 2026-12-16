"""Emit the 3 A.M. outage status line for the make.fun entry."""

import os
from pathlib import Path

STATUS_LINE = (
    "3 A.M. status: production is down, rollback's running, "
    "no ETA yet \u2014 this page is currently our most reliable product."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    if len(STATUS_LINE) > 140:
        raise ValueError(f"status line is {len(STATUS_LINE)} chars, limit is 140")
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(STATUS_LINE + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
