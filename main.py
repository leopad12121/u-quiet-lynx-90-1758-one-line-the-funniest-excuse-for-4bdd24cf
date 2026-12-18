"""One Line: The Funniest Excuse for Being Late to Work — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'A goose held my street hostage and negotiations required all of my toast. Walking in now.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
