import os

LINE = "At 1%, I'm blinking SOS with my whole screen — and you're still typing."


def main():
    assert 1 <= len(LINE) <= 120, f"entry must be 1-120 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
