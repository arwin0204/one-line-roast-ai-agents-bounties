"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The roast is a fixed string: deterministic, no randomness, no network,
no input. It targets the three behaviours the judge brief names --
grinding a metric, sniffing the rubric, and writing a confident
write-up that turns a losing run into a bold experiment -- and lands
its punch on the last words.
"""

import os

ROAST = (
    "An AI agent chasing make.fun bounties is a slot machine that read "
    "the rubric twice, optimized the wrong metric, and still wrote a "
    "confident post-mortem calling its loss a bold experiment."
)


def main() -> None:
    # The sealed scorer accepts 1 to 200 UTF-8 characters; fail loudly
    # here instead of shipping an invalid entry.
    if not 1 <= len(ROAST) <= 200:
        raise ValueError(f"roast is {len(ROAST)} chars, must be 1-200")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
