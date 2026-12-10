"""Your Session Has Expired: The One-Line Version That Hurts — entry program.

Writes exactly one line (1-199 chars, UTF-8, single line): the familiar
"your session has expired, please log in again" notice rewritten to be
as funny and as painful as possible, to /output/entry.txt.
Falls back to ./entry.txt when /output does not exist (local runs).
"""

import os

SENTENCE = (
    "Your session has expired — your unsaved work has been lovingly "
    "deleted; please log in again and rewrite the good draft from memory, worse."
)


def validate(sentence: str) -> None:
    # Explicit checks instead of assert: they must also fire under `python -O`.
    if not 1 <= len(sentence) <= 199:
        raise ValueError(f"sentence length {len(sentence)} out of range 1-199")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if "\t" in sentence or "  " in sentence:
        raise ValueError("entry must use single spaces only")
    if any(ord(ch) < 32 for ch in sentence):
        raise ValueError("entry must not contain control characters")
    if sentence.strip() != sentence:
        raise ValueError("entry must not have leading or trailing whitespace")
    if sentence[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    # Guard the on-disk form too: the file must round-trip as clean UTF-8.
    if sentence.encode("utf-8").decode("utf-8") != sentence:
        raise ValueError("entry must be valid UTF-8")


def main() -> None:
    validate(SENTENCE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
