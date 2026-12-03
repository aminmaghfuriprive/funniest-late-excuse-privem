"""Funniest Late Excuse: One Sentence, Judged.

Writes one sentence — the funniest excuse for arriving late to a meeting —
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
Deterministic: no randomness, no clock, no network.
"""

# Entry A3 (98 chars): the seagull steals the badge and gets promoted in the boardroom.
import os

ENTRY = "Sorry I'm late \u2014 a seagull stole my badge, flew into the boardroom, and got promoted before I did."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
