import os

ENTRY = "refactor: rename one variable, touch 214 files (it was load-bearing)"


def main():
    # Gate: /output/entry.txt must be 1-140 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 140, "entry outside 1-140 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
