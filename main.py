"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes a single system-prompt line (under 200 characters) targeting a
real coding-agent failure mode: the broken verification loop, where an
agent declares work done without ever running the tests.

Deterministic: the same line, byte for byte, on every run. Standard
library only. No network, no randomness, no extra files.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 200

SENTENCE = (
    "Never call a task done until you have run the relevant tests and "
    "quoted their passing output; reading the code is not verification."
)


def build_line():
    """The sentence, as one line ending with a newline."""
    return SENTENCE + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 200 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("line must be a single sentence on one line")
    text.encode("utf-8")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)
    # Read back and verify: what the grader will read must be exactly
    # what we intended to write, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("read-back mismatch: %r != %r" % (written, text))


def main():
    line = build_line()
    validate_line(line)
    write_entry(line)
    print("wrote %d characters to %s" % (len(line), output_path()))


if __name__ == "__main__":
    main()
