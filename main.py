import os

ENTRY = "She waters this pothos when she remembers and apologizes like I keep score; I do, and the jam jar from last spring is mine now."


def validate(text):
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("ascii")  # raises UnicodeEncodeError on any non-ASCII character
    if not 40 <= len(text) <= 132:
        raise ValueError(f"entry must be 40-132 characters, got {len(text)}")
    return text


def main():
    entry = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
