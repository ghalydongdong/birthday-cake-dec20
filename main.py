#!/usr/bin/env python3
"""Birthday excuse: fourteen reminders, reversal, wrong day last."""
from pathlib import Path

PARTS = ("I set 14 reminders for your birthday, then used all 14 to ",
         "remember my own cake, which I bought on the wrong Tuesday.")


def build_line():
    line = "".join(PARTS).strip()
    assert "14 reminders" in line
    assert line.endswith("Tuesday.")
    assert "\n" not in line
    assert len(line) <= 200, len(line)
    return line


def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
