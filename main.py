"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt: a giftable badge
earned by checking in, so each gift creates both a new mint and a
new daily check-in.
"""

import os

SENTENCE = (
    "Let a daily check-in mint a badge you can gift to a friend, "
    "who must check in to claim it, so each gift creates a new "
    "mint and a new daily check-in."
)


def main() -> None:
    # The gate allows 1-240 UTF-8 characters; keep the entry inside it.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError("entry sentence outside the 1-240 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
