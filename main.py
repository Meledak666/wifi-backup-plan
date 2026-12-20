from pathlib import Path

OPENING = "Our backup plan was candlelight and the board game untouched since 2011,"
ENDING = "which lasted four minutes before we learned Dad had lied for fifteen years about knowing the rules."


def assemble() -> str:
    return f"{OPENING} {ENDING}"


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(assemble() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
