"""Write the AI coworker one-liner entry to the output directory."""

import os
from pathlib import Path


LINE = (
    "My AI coworker scored me 4.7/5: "
    "'Strong mammal, one thread, nightly downtime, still ships.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
