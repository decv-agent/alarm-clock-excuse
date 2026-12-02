"""The Alarm Clock's Funniest Excuse entry.

Writes the clock's one-line excuse to /output/entry.txt for the judge.
The line is a daylight-saving debt joke: the clock collects its stolen
hour at wake-up time, with interest.
"""

LINE = (
    "Daylight saving stole my hour in March. "
    "Today I collected it at 7 a.m., with interest."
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
