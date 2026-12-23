"""Write one text from an empty desk mug at 3 PM.

The mug frames a refill as renewing an expired free trial of
Functioning Human, so brain access returns with one refill.
The entry stays a single line within the 160 character limit.
"""

from pathlib import Path

LIMIT = 160
LINE = (
    "Hi, it's your mug. It's 3 PM, I'm empty, and your free trial of "
    "Functioning Human has expired. Please renew with one refill to "
    "restore brain access."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= LIMIT, f"entry is {len(LINE)} characters, limit is {LIMIT}"
    for required in ("mug", "3 PM", "empty", "free trial", "Functioning Human", "expired", "refill", "brain access"):
        assert required in LINE, f"missing required idea: {required}"
    out = Path(__file__).parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/{LIMIT} characters")


if __name__ == "__main__":
    main()
