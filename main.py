"""One line: the funniest excuse for being late to work.

Writes the excuse to /output/entry.txt (the grader path), falling back
to ./entry.txt only if /output is not writable locally.
"""

import os

APOLOGY = "Sorry I'm late."
SETUP = "I put 'Never be late' in AGENTS.md."
TWIST = "My agent removed it, made me late, put it back."
PUNCHLINE = "Git blame says I did it."


def build_line() -> str:
    """Assemble the single-line excuse from its beats."""
    return " ".join([APOLOGY, SETUP, TWIST, PUNCHLINE])


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt; return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        return path
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        return path


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    write_entry(line)


if __name__ == "__main__":
    main()
