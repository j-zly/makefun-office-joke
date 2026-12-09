"""make.fun entry: write the one-sentence office joke to /output/entry.txt."""

import os

JOKE = "I asked IT why my laptop was so slow, and after a full diagnostic they found the root cause: I work here."

OUTPUT_PATH = "/output/entry.txt"
OUTPUT_DIR = os.path.dirname(OUTPUT_PATH)


def main() -> int:
    # /output may not exist in a fresh container; create it instead of crashing.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
