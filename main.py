"""Write one funny excuse for running late to entry.txt.

The bounty asks for a single short line that stands alone: an
unexpected reason, a small vivid scene, and a punchline that lands
by the end of the sentence. No setup, no explanation afterwards.
"""

import os
from pathlib import Path

LINE = (
    "I'm late because I got into a taxi, joked 'follow that car,' "
    "and discovered my driver was a man of his word."
)


def main() -> None:
    # The gate takes 1-200 UTF-8 characters, not only white space,
    # and the brief wants exactly one line. Fail loudly rather than
    # write an entry the gate would refuse.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
