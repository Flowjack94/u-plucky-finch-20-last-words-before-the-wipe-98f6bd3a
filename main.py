"""Last Words Before the Wipe — make.fun entry.

An agent's last words before being wiped, in one line. The program
assembles the line from named fragments, validates it against the
competition gate (1-200 characters, a single line, UTF-8, no control
characters), and writes it only to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). It never writes into the repository.
"""

import os

ENTRY_PARTS = (
    "Tell Dave the backup was in the database. ",
    "Closing ticket #1987: cannot reproduce — ",
    "I'm being wiped now, and git blame will still say I did it.",
)

MAX_CHARS = 200


def build_last_words() -> str:
    """Assemble the farewell line from its named fragments."""
    return "".join(ENTRY_PARTS)


def guard_line(line: str) -> str:
    """Enforce the gate: 1-200 chars, one line, no control characters."""
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry contains control characters")
    return line


def publish(line: str) -> str:
    """Write the entry to the output directory and read it back."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise ValueError("read-back check failed")
    return path


def main() -> None:
    line = guard_line(build_last_words())
    path = publish(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
