#!/usr/bin/env python3
"""Write the dog's text message to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Kevin, I buried your left Air Jordan in Mrs. Alvarez's yard at 6:42. "
    "Digging it up costs two sausages and no bath talk."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(output_dir, 0o755)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
