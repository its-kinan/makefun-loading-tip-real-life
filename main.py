#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life."""

import os
from pathlib import Path

TIP = (
    "Tip: Start dinner before you sit down after work, "
    "or dinner is shredded cheese eaten over the sink."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name, "")
        if value.strip():
            return Path(value.strip())
    return Path("/output")


def main() -> None:
    # Fail loudly rather than ever emitting an out-of-spec tip.
    assert TIP.strip()
    assert len(TIP) <= 160
    assert len(TIP.split()) <= 25
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TIP.encode("utf-8"))


if __name__ == "__main__":
    main()
