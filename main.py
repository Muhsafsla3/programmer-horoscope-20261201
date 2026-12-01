"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one exact horoscope line to ``<output>/entry.txt``.
Python 3.13, stdlib only, no network, fully deterministic.
"""

import os


ENTRY_TEXT = (
    "Mercury retrogrades into your production branch today: "
    "back up your confidence, deploy nothing, "
    "and let someone else merge first."
)


def get_output_dir():
    """Resolve the output directory from the environment, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def build_entry():
    """Return the exact one-line horoscope entry text."""
    return ENTRY_TEXT


def validate_entry(text):
    """Check the entry satisfies the sealed gate: 1-159 chars, not blank."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry text must not be only whitespace")
    if not 1 <= len(text) <= 159:
        raise ValueError("entry text must be 1-159 characters")
    if "\n" in text:
        raise ValueError("entry text must be a single line")
    return text


def write_entry(output_dir, text):
    """Write the entry text as UTF-8 to entry.txt inside output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    output_dir = get_output_dir()
    text = validate_entry(build_entry())
    write_entry(output_dir, text)


if __name__ == "__main__":
    main()
