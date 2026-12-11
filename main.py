"""Print the honest restart popup line and write it for the grader."""

import os

LINE = (
    "Restart required to install updates: I saw 40 tabs, one unsaved form, "
    "and a checkout timer at 4:59, and thought, perfect—let's make you "
    "re-earn all of it. [Restart] [Remind me when it's worse]"
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert LINE == LINE.strip(), "line must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert "  " not in LINE, "line must not contain double spaces"
    assert len(LINE) <= 199, f"line is {len(LINE)} chars, limit is 199"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
