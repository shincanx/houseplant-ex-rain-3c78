import os

# The plant's complaint: a week dry, and even the rain would have checked in.
LINE = "It's been a week without water. Even my ex, the rain, would have texted by now."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
