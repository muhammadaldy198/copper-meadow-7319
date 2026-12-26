import os

LINE = (
    "Sorry, I dozed off on Dave's clicker, my forehead skipped 38 slides "
    "straight to 'Thank you' and ended his meeting early — you're welcome."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(len(LINE), "chars,", len(LINE.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
