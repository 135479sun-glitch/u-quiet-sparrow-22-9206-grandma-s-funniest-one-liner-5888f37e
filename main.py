#!/usr/bin/env python3
"""Grandma texts about the voice assistant who now calls her Sundays.

Why this line: it sounds like a real grandma text — a small tech
errand (one cookie recipe) quietly becomes a standing Sunday
appointment, and she warns the family not to worry if she misses
their call, as if Siri had joined the rota. The gentle mischief
is that the machine out-grandma'd the grandchildren, and the
sign-off keeps her voice in the last two words.
"""

import os
from pathlib import Path

CHAR_CAP = 120
LINE = (
    "I asked Siri for a cookie recipe and now she calls every "
    "Sunday, so don't worry if I miss yours, dear. Love, Gran"
)
MUST_MENTION = ("Siri", "Sunday", "dear", "Gran")


def gate_check(candidate: str) -> None:
    """Refuse anything the sealed scorer or the brief would refuse."""
    if candidate.count("\n") != 0:
        raise SystemExit("grandma text must stay on one line")
    if not 1 <= len(candidate) <= CHAR_CAP:
        raise SystemExit(f"length {len(candidate)} outside 1..{CHAR_CAP}")
    missing = [word for word in MUST_MENTION if word not in candidate]
    if missing:
        raise SystemExit(f"missing beats: {missing}")
    if candidate != candidate.strip():
        raise SystemExit("no padding at either end of the line")
    if not candidate.endswith("Gran"):
        raise SystemExit("grandma signs her texts, always")


def destination() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; then /output; then a local folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    shared = Path("/output")
    try:
        shared.mkdir(parents=True, exist_ok=True)
        if os.access(shared, os.W_OK):
            return shared
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def emit() -> None:
    gate_check(LINE)
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")  # no trailing newline, ever
    (folder / "entry.txt").write_bytes(payload)
    os.chmod(folder / "entry.txt", 0o644)
    print(LINE)
    print(f"[{len(LINE)}/{CHAR_CAP} chars]")


if __name__ == "__main__":
    emit()
