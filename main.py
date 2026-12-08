#!/usr/bin/env python3
"""Publish the one-shot TypeScript prompt formula.

This program has a single job: take the prompt text kept beside it in
entry.txt and lay down an exact copy at $MAKEFUN_OUTPUT_DIR/entry.txt.
Nothing is generated, reformatted, or embellished on the way through; the
bytes that leave are the bytes that were checked in.

Before copying, the source is fingerprinted and checked against the digest
recorded below, and the text is measured against the bounty limits (between
1 and 1000 characters, non-blank, all on one line). If any of those checks
complains, the program stops before writing anything.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_DIGEST = "4020716bd587e2eb52593ae9cf8c1468d623fe522ca929a1e9fe9bf89f9dbf6e"
MIN_CHARS = 1
MAX_CHARS = 1000
SOURCE_NAME = "entry.txt"


def fingerprint(path):
    """Return the SHA-256 hex digest of the file at path."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def measure(text):
    """Complain (as a string) if text breaks a bounty limit, else None."""
    body = text.rstrip("\n")
    if not body.strip():
        return "entry text is blank"
    if len(body) < MIN_CHARS or len(body) > MAX_CHARS:
        return "entry text must be %d-%d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(body),
        )
    if "\n" in body:
        return "entry text must fit on a single line"
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    target = os.path.join(out_dir, SOURCE_NAME)

    if fingerprint(source) != EXPECTED_DIGEST:
        print("entry.txt digest does not match the recorded value", file=sys.stderr)
        return 1

    with open(source, "r", encoding="utf-8") as handle:
        text = handle.read()
    problem = measure(text)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)
    if fingerprint(target) != EXPECTED_DIGEST:
        print("copied file digest does not match the recorded value", file=sys.stderr)
        return 1

    with open(target, "r", encoding="utf-8") as handle:
        copied_text = handle.read()
    problem = measure(copied_text)
    if problem is not None:
        print("copied file failed the gate check: %s" % problem, file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (target, len(text.rstrip("\n"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
