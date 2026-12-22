"""Print one funny excuse for wearing pajamas all day."""

import os


def main() -> None:
    line = (
        "My pajamas filed for custody of me this morning, and I legally "
        "can't change until the hearing, which my alarm clock keeps postponing."
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
