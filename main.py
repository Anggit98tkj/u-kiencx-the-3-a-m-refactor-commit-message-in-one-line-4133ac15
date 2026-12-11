"""Write one funny 3 a.m. refactor commit message to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "3 a.m. refactor complete: I renamed everything that scared me, "
    "deleted the file that knew too much, and the app still waves back."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
