"""Write one deterministic Bitcoin forecast with a single-sentence rationale."""

import os
from pathlib import Path


ENTRY_TEXT = "Bitcoin $45,908 at 00:00 UTC on 8 December 2026. Dec 5's $43,060 low above $42,000 support signals exhaustion after $3.6B in liquidations, fueling a 23.6% retracement of $59,640-$41,666 to just below $45,938 resistance."


def main():
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    written_text = output_path.read_text(encoding="utf-8")
    assert written_text == ENTRY_TEXT and 1 <= len(written_text) <= 280


if __name__ == "__main__":
    main()
