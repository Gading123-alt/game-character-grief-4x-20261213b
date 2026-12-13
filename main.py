import os

TEXT = (
    "1 star: he skipped my mother's death cutscene in 4 seconds, looted her "
    "cottage for 37 gold, then called me 'suddenly emotional' — I grieved "
    "at 4x speed so he could save 11 seconds."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
