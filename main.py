#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off - entry writer."""
import os
import stat

ENTRY = (
    "My boss eyed my dripping shoes as I blamed the 8:04 train, "
    "then sniffed and said no rain fell\u2014only my burst kitchen pipe, warm and rusty."
)


def main():
    # Gate: one sentence, 1-140 chars, single line (competition contract).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"gate failed: {len(text)} chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
