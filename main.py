#!/usr/bin/env python3
"""Write the one-line roast entry for the make.fun bounty."""

import os
from pathlib import Path

ROAST = (
    "AI agents are middle managers with GPUs: they split one task into "
    "nine subtasks, hold a standup, and escalate the actual work."
)


def main() -> None:
    if not 1 <= len(ROAST) <= 160 or "\n" in ROAST:
        raise ValueError("roast must be one line of 1 to 160 characters")
    os.umask(0o022)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    temporary = output_dir / ".entry.txt.tmp"
    temporary.write_text(ROAST + "\n", encoding="utf-8")
    os.chmod(temporary, 0o644)
    os.replace(temporary, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
