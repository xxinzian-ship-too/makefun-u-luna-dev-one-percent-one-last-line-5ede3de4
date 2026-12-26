#!/usr/bin/env python3
"""One Percent, One Last Line (make.fun entry).

The dying phone's final line goes to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output). It is validated against the
cap first, written via a staging file, moved into place atomically,
and confirmed by an exact readback.
"""
import os
import sys
from pathlib import Path

LAST_LINE = (
    "Tell my charger I loved it, tell the group chat I saw "
    "everything, and please - nobody screenshot this death."
)
CHAR_CAP = 160  # competition cap, characters, newline excluded


def acceptable(line: str) -> tuple[bool, str]:
    if not line.strip():
        return False, "empty"
    if "\n" in line:
        return False, "not one line"
    if len(line) > CHAR_CAP:
        return False, f"{len(line)} over {CHAR_CAP}"
    return True, ""


def main() -> int:
    ok, why = acceptable(LAST_LINE)
    if not ok:
        print(f"gate: {why}", file=sys.stderr)
        return 1
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    staging_path = target_dir / "entry.txt.staging"
    staging_path.write_bytes((LAST_LINE + "\n").encode("utf-8"))
    staging_path.chmod(0o644)
    staging_path.replace(entry_path)
    if entry_path.read_text(encoding="utf-8") != LAST_LINE + "\n":
        print("error: readback mismatch", file=sys.stderr)
        return 1
    print(f"wrote {entry_path} ({len(LAST_LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
