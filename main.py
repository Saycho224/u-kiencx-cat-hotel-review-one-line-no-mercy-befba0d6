"""Cat Hotel Review entry program.

Copies the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output) and verifies the copy is a valid gate entry: UTF-8 text of
1 to 159 characters, not only whitespace.
"""

import hashlib
import os
import shutil

ENTRY_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 159


def main() -> None:
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY_NAME)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, ENTRY_NAME)

    with open(source, "rb") as handle:
        source_raw = handle.read()
    source_digest = hashlib.sha256(source_raw).hexdigest()

    shutil.copyfile(source, target)

    with open(target, "rb") as handle:
        raw = handle.read()
    if hashlib.sha256(raw).hexdigest() != source_digest:
        raise SystemExit("copy failed sha256 verification")
    text = raw.decode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
