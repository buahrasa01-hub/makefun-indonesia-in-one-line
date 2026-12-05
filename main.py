"""
make.fun competition entry: Indonesia in one line.

Generates a single descriptive line about Indonesia and writes it to
``entry.txt`` in the output directory. The entry text is fixed and
deterministic, never changes between runs, and contains no trailing
newline.

Output directory resolution:
    1. ``MAKEFUN_OUTPUT_DIR`` environment variable
    2. ``OUTPUT_DIR`` environment variable
    3. ``/output`` (hard-coded fallback)

Only the Python standard library is used; no network access is required.
"""

import os

ENTRY_TEXT = (
    "Book Indonesia: dawn above Bromo's clouds, rendang for lunch, "
    "bare feet in Bali's warm surf by sunset — one day, three reasons to stay."
)

OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Return the directory where ``entry.txt`` should be written."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def write_entry(out_dir: str) -> str:
    """Write the entry text to ``entry.txt`` inside ``out_dir``.

    Creates the directory (and any parents) if missing. Returns the full
    path to the written file.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return path


def main() -> None:
    """Entry point: resolve dir, write entry, exit with status 0."""
    write_entry(resolve_output_dir())
    raise SystemExit(0)


if __name__ == "__main__":
    main()
