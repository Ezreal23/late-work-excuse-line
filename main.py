"""Write the one-line late-to-work excuse entry to /output/entry.txt."""

import os

LINE = (
    "Alibi writes a boss-ready late excuse in one tap. Pick sincere or "
    "absurd, copy, send: 'My cat held an 8:55 meeting and wouldn't "
    "adjourn.' Download free today!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
