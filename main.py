"""Write one text message from an empty desk mug at 3 PM."""

from pathlib import Path

TEXT = (
    "Hi, it's your mug. It's 3 PM, I'm empty, and your free trial of "
    "Functioning Human has expired. Please renew with one refill to "
    "restore brain access."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry must be 1 to 160 characters, got {len(TEXT)}")
    output = Path(__file__).resolve().parent / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
