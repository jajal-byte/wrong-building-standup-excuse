"""Write a wrong-building standup late-to-work excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = "Sorry I'm late — wrong building, security waved me in, and I did 15 minutes of someone else's standup."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
