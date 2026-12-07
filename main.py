"""Entry for make.fun: "Your Cat's Name and Why It's Called That: One Line".

Writes a single line of plain text -- the cat's name and the story behind it --
to /output/entry.txt. Stdlib only, no network, no reads outside this repo.
"""

import os

ENTRY = (
    "My cat's called Toast because as a kitten he napped on the toaster "
    "and woke up warm, brown, and smelling faintly of bread."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
