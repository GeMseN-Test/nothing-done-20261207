"""Nothing Done, Beautifully Explained — one standup line."""

import os
from pathlib import Path

LINE = (
    "Yesterday I spent six hours bisecting a flaky payments test in CI, "
    "proved it only fails when I run it, and shipped the fix: "
    "I don't run it anymore."
)


def main() -> None:
    # The whole entry is the single line above; write it where the
    # grader expects it and nothing else.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
