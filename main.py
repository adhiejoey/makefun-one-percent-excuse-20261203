"""One-line excuse copier for the 1% battery bounty.

This little script takes the finished excuse stored next to it and
places an exact copy where the bounty harness expects it. It refuses
to copy anything that is not a single short line, so a broken or
empty excuse can never slip through silently.
"""

import os
import sys
from pathlib import Path


class ExcuseRejected(Exception):
    """Raised when the stored excuse breaks one of the bounty rules."""


def locate_source() -> Path:
    """Return the path of the excuse file sitting beside this script."""
    return Path(__file__).resolve().parent / "entry.txt"


def decide_destination() -> Path:
    """Pick the harness output folder, defaulting to /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen) / "entry.txt"


def inspect_text(raw: bytes) -> str:
    """Decode and check the excuse; complain loudly if it is unusable."""
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as problem:
        raise ExcuseRejected(f"excuse is not valid UTF-8: {problem}") from problem

    if not 1 <= len(text) <= 200:
        raise ExcuseRejected(
            f"excuse must be 1-200 characters long, got {len(text)}"
        )

    if "\n" in text or "\r" in text:
        raise ExcuseRejected("excuse must stay on one line, no line breaks allowed")

    return text


def carry_over() -> int:
    """Read, check, then copy the excuse byte for byte."""
    source = locate_source()

    if not source.is_file():
        print(f"missing excuse file: {source}", file=sys.stderr)
        return 1

    try:
        raw = source.read_bytes()
        inspect_text(raw)
    except ExcuseRejected as problem:
        print(f"invalid excuse: {problem}", file=sys.stderr)
        return 1
    except OSError as problem:
        print(f"cannot read excuse file: {problem}", file=sys.stderr)
        return 1

    target = decide_destination()

    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    except OSError as problem:
        print(f"cannot write output file: {problem}", file=sys.stderr)
        return 1

    print(f"excuse copied to {target} ({len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(carry_over())
