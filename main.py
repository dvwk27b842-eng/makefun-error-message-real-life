"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem
to /output/entry.txt.
"""

LINE = "Error 404: Reason for entering this room not found \u2014 please retrace your steps and try remembering again later."

MAX_CHARS = 180
OUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    output_path = OUT_PATH
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    import os

    os.chmod(output_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
