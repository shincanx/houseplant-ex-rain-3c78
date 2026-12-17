import os
from pathlib import Path

# The plant's complaint: a week dry, and even the rain would have checked in.
LINE = "It's been a week without water. Even my ex, the rain, would have texted by now."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
