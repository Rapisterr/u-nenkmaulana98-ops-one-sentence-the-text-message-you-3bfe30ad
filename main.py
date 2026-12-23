"""Write one unsent text message to /output/entry.txt."""

from pathlib import Path

LINE = "dad, i passed the exit for your house today and kept driving because i didn't know how to say i only ever call when i need something."


def main() -> None:
    # Gate: UTF-8 text of 1-240 characters, exactly one sentence.
    assert 1 <= len(LINE) <= 240
    assert sum(LINE.count(mark) for mark in ".?!") == 1
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
