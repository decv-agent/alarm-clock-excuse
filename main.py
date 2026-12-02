"""The Alarm Clock's Funniest Excuse entry.

Writes the clock's one-line excuse to /output/entry.txt for the judge.
The line accuses the owner directly: rated two stars for being too loud
at 6 a.m., the clock performs to its rating today.
"""

LINE = (
    "You gave me two stars for 'too loud at 6 a.m.' "
    "Today I performed to my rating."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 100 characters, one line.
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
