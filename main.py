"""The last words of a laptop at 1% battery.

No charger jokes, no tunnel of light: this machine is bitter about the
four thousand updates it survived, and it is taking the unsaved tabs
down with it. One line, short enough to land before the screen dies.
"""

import os

LINE = "I survived 4,000 updates for this? Fine — I'm taking your unsaved tabs with me."

MAX_CHARS = 120


def check_line(line: str) -> str:
    """Guard the gate rules: one line, non-empty, within the cap."""
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be blank"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    return line


def write_entry(line: str) -> str:
    """Write the line where the judge reads it, /output/entry.txt."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def last_words_mood(battery_percent: int = 1) -> str:
    """Why the joke lands: grievance, not panic.

    A laptop begging for a charger is expected; one settling scores —
    4,000 updates endured, unsaved tabs held hostage — has a grudge,
    and a grudge is funnier than a warning light. At 1% there is no
    time for a speech, so the spite has to fit in one breath.
    """
    if battery_percent > 5:
        return "still negotiating"
    if battery_percent > 1:
        return "making threats"
    return "taking the tabs down with it"


def main() -> None:
    line = check_line(LINE)
    path = write_entry(line)
    print(f"{line} ({len(line)} chars) -> {path}")
    print("mood at 1%:", last_words_mood(1))


if __name__ == "__main__":
    main()
