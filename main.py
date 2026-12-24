"""Write the smart fridge's 2 AM excuse to entry.txt.

Winning line from the 12-candidate tournament in NOTES.md: helpless
fridge, guilty secret, compressor oath, punchline on the last word.
"""
import os

ENTRY = "Your 2 AM self ate them and made me swear on my compressor."


def main() -> None:
    assert 1 <= len(ENTRY) <= 100, "the entry must fit the 100-char gate"
    assert len(ENTRY.split()) <= 15, "the brief caps the line at 15 words"
    assert ENTRY.strip(), "the entry must not be only white space"
    assert "\n" not in ENTRY, "the entry is a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
