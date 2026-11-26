from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ENTRY_PATH = BASE_DIR / "entry.txt"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    entry_bytes = ENTRY_PATH.read_bytes()
    entry_text = entry_bytes.decode("utf-8")
    if not 1 <= len(entry_text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in entry_text or "\r" in entry_text:
        raise ValueError("entry must be one line")
    if not entry_text.strip():
        raise ValueError("entry must not be whitespace-only")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry_bytes)
    if OUTPUT_PATH.read_bytes() != entry_bytes:
        raise RuntimeError("read-back verification failed")


if __name__ == "__main__":
    main()
