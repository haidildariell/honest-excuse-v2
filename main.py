import os

LINE = (
    "Sorry, boss \u2014 at 4:47 I renamed the file FINAL_v9, felt so finished "
    "I went home; the report inside is still Tuesday's, but the name has "
    "never missed a deadline."
)


def write_entry(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"))
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_entry(local)
    except OSError:
        pass
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
