"""One funny line: the New Year's resolution I already broke.

Writes the line to /output/entry.txt (the harness gate: UTF-8, 1-160 chars).
"""

from pathlib import Path

LINE = "I resolved to stop impulse-buying houseplants. I now own seven ferns and a cactus named Regret."

# Gate the line exactly as the sealed scorer does: 1-160 chars, not only whitespace.
assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
assert LINE.strip(), "line must not be only whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
