"""Write the alarm clock's 5 A.M. text to /output/entry.txt."""

import os

ENTRY = "Morning! I told the microwave you'd be vertical by now, don't make me a liar."


def verify(path):
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    line = text.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in line or not line.endswith("."):
        raise ValueError("entry must be one line ending with a period")
    if line != ENTRY:
        raise ValueError("entry read back does not match")
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    verify(path)


if __name__ == "__main__":
    main()
