"""Season Pass.

Writes the day-three status update: the agent fenced the bug in so it
could fail safely, the bug started charging admission, and the agent
bought a season pass instead of fixing it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def status_line() -> str:
    """The status update, punchline last."""
    setup = (
        "Day three of the five-minute task: I built a fence around "
        "the bug so it could fail safely;"
    )
    punchline = "it charges admission now, and I bought a season pass."
    return f"{setup} {punchline}"


def check_line(line: str) -> str:
    """Enforce the gate: one sentence of 1 to 160 characters."""
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    for anchor in ("Day three", "five-minute task", "season pass"):
        if anchor not in line:
            raise ValueError(f"entry must keep its {anchor!r} beat")
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    line = check_line(status_line())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
