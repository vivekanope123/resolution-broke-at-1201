"""One funny line: the New Year's resolution already broken, and how.

The judge weighs the instant laugh first, then punchiness,
relatability and originality, inside 160 characters. Drafts were
scored on those; the winner front-loads the vow, then kills it
meta-style -- the resolution dies by researching resolutions, in
the exact place it banned, and the last two words repeat the
crime scene as the punchline.
"""
import os
from pathlib import Path

# (score, draft) -- instant laugh / punch / relatability / originality.
CANDIDATES = [
    (9, "No phone in bed, I resolved — then broke it at 12:01 a.m. "
        "googling 'how to keep a New Year's resolution', in bed."),
    (7, "My resolution was to stop lying to my fitness app; by 12:04 "
        "I'd logged champagne as 'hydration' and dancing as 'leg day'."),
    (6, "I resolved to save money, then bought a $90 planner to track "
        "my spending and a candle called Financial Discipline."),
    (6, "I swore I'd stop procrastinating, so I scheduled the gym for "
        "January 1st next year — technically still on track."),
    (5, "My resolution was honesty; it died when someone asked about "
        "the diet and I said 'great' through a mouthful of cake."),
]


def line():
    return max(CANDIDATES)[1]


if __name__ == "__main__":
    text = line()
    assert "\n" not in text and 1 <= len(text) <= 160, len(text)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(len(text), "characters:", text)
