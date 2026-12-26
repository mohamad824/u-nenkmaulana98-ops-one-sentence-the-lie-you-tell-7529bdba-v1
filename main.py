from pathlib import Path

ENTRY = "I'll start after this one email -- that's the lie I tell every morning, shoes still by the door, alarm already silent."
OUTPUT_FILE = Path("/output/entry.txt")
MAX_CHARS = 220


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry too long: {len(ENTRY)} chars"
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
