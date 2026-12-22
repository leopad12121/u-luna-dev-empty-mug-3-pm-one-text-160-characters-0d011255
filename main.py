#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes one text (1-160 characters) to /output/entry.txt, or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set, as if an empty desk
coffee mug texts its owner at 3 PM begging a refill.

Ten candidates were drafted in CANDIDATES.md. The pick turned on a
betrayal — the owner sipping a water bottle "like we never happened"
— and was revised to open as a timestamped check-in ("empty since
11:04") while keeping the closing line, where the laugh lives:
"refill me and i'll forget everything."
"""

import os
from pathlib import Path

LINE = (
    "3pm check-in from your mug: empty since 11:04, watching you sip "
    "from a water bottle like we never happened. refill me and i'll forget everything."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    try:
        out_dir.chmod(0o755)
    except PermissionError:
        pass

    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n"
    print(f"wrote {target}: {len(LINE)} characters, one line")


if __name__ == "__main__":
    main()
