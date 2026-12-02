"""Entry program: writes the final boss name to /output/entry.txt.

One name, 1-3 words, plain text, nothing else — the gate counts
characters (1-60), so no trailing newline is added.
"""

import os

TEXT = "The Drowned Choir"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
