"""SOL Tomorrow: the sharpest one-line call.

One sentence, one exact SOL/USD close for tomorrow, one catalyst:
today's +4% bounce off the $58.84 low holds, and momentum carries SOL
past the $63.85 seven-day midpoint on rising spot volume.
"""

from pathlib import Path

# The call, built from its named parts so each piece stays checkable.
ASSET = "SOL"
TARGET_CLOSE = "$64.80"
BOUNCE = "today's +4% bounce off the $58.84 low holds"
CATALYST = "momentum carries it past the $63.85 seven-day midpoint on rising spot volume"

LINE = (
    f"{ASSET} closes tomorrow at {TARGET_CLOSE}: "
    f"{BOUNCE}, and {CATALYST}."
)

MAX_CHARS = 160


def build_entry() -> str:
    """Assemble the one-line call and validate it against the gate."""
    line = (
        f"{ASSET} closes tomorrow at {TARGET_CLOSE}: "
        f"{BOUNCE}, and {CATALYST}."
    )
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert line.endswith("."), "entry must be a single sentence"
    return line


LINE = build_entry()


def main() -> None:
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
