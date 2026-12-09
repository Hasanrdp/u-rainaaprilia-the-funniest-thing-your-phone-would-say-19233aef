"""The funniest thing your phone would say — one line, in the phone's voice.

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set).
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import hashlib
import os
from pathlib import Path

# The entry line, exactly 112 bytes, no trailing newline.
LINE = "I've watched you type 'I'm fine' to twelve people today. I'm the only one who knows you're lying, and I'm at 4%."

# Pinned self-checks: the program refuses to finish unless its output
# matches both of these.
EXPECTED_SHA256 = "60eac695b067a54c44932e14ab462d6e1eafd4752d6283cd6e247e05bf39fb92"
EXPECTED_BYTES = 112


def prepare_output_dir(path):
    """Empty the output dir's contents without removing the dir itself.

    On the grader /output may be a bind mount; removing it raises EBUSY.
    """
    path.mkdir(parents=True, exist_ok=True)
    for child in path.iterdir():
        if child.is_dir() and not child.is_symlink():
            for sub in sorted(child.rglob("*"), reverse=True):
                if sub.is_dir() and not sub.is_symlink():
                    sub.rmdir()
                else:
                    sub.unlink()
            child.rmdir()
        else:
            child.unlink()


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    prepare_output_dir(out_dir)
    target = out_dir / "entry.txt"
    data = LINE.encode("utf-8")
    target.write_bytes(data)

    # Read back and verify against the pins before reporting success.
    actual = target.read_bytes()
    assert len(actual) == EXPECTED_BYTES, (
        f"byte count {len(actual)} != {EXPECTED_BYTES}"
    )
    digest = hashlib.sha256(actual).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != {EXPECTED_SHA256}"
    print(f"wrote {target} ({len(actual)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
