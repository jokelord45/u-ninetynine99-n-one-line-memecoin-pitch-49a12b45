"""Entry for make.fun bounty u-ninetynine99-n-one-line-memecoin-pitch-49a12b45."""
import os
from pathlib import Path

ENTRY = 'SEEN ($SEEN): backed 1:1 by messages your ex read and ignored, because silence that liquid deserves its own market.'

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
