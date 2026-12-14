"""One line about daily life with an AI assistant."""

import os

LINE = (
    "My assistant drafted my apology to Priya so well she thanked "
    "the version of me that only exists in drafts."
)


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    assert 1 <= len(LINE) <= 140
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        write_entry(os.path.dirname(os.path.abspath(__file__)))
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
