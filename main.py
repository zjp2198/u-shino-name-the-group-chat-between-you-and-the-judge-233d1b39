#!/usr/bin/env python3
"""Write one funny group chat name to /output/entry.txt.

Entry for make.fun's "Name the Group Chat Between You and the Judge AI"
bounty: a single-line name for the chat between the author and the
make.fun judge AI. No dependencies, Python 3 only.
"""

import os

ENTRY = "Sentenced to Read Receipts"


def main() -> None:
    text = ENTRY
    # Gate checks, mirroring the sealed scorer: UTF-8 text, 1-140
    # characters (the competition caps the name at 140), a single
    # non-blank line. Fail loudly instead of shipping a bad entry.
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise SystemExit("entry is not valid UTF-8")
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch")
    print(text)


if __name__ == "__main__":
    main()
