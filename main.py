"""Entry program: one Bitcoin price call for next Friday, for make.fun."""
from pathlib import Path

LINE = (
    "BTC closes next Friday at $46,850: the $48,288 rebound high "
    "gets sold into Friday options expiry, and spot bids that caught "
    "the $45,649 flush won't chase."
)


def get_line():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1-160 characters")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
