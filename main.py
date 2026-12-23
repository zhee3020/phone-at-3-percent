import os
from pathlib import Path

ENTRY = "At 3%, I am choosing violence: your boarding pass stays, the 47 group-chat photos of someone's lunch are going down with me."


def validate(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 140
    assert text == text.strip()
    return text


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
