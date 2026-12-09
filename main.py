#!/usr/bin/env python3
"""make.fun entry: The One-Sentence Office Joke-Off. Writes the joke to /output/entry.txt."""
import pathlib

JOKE = "I muted myself to think of an objection; by the time I unmuted, the feature had shipped."

def main() -> None:
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE, encoding="utf-8")
    print(JOKE)

if __name__ == "__main__":
    main()
