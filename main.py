"""The Product Photo Prompt Formula.

Writes one reusable fill-in image-prompt formula plus a filled example
(under 120 words) to /output/entry.txt.
"""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: material, color, key "
    "detail], centered hero shot filling 75% of a square frame, "
    "[ANGLE: 45° three-quarter/front/top-down], on [SURFACE] with "
    "[1-2 SCALE PROPS], seamless [BACKGROUND COLOR] backdrop, soft "
    "diffused key light upper-left, gentle fill, subtle rim light, "
    "realistic soft shadow, shot on [LENS: 85mm], f/8, crisp texture, "
    "true-to-life color, generous negative space, premium minimal "
    "[MOOD] style; preserve exact shape, label and proportions; no "
    "hands, added text, watermark, duplicates or distortion.\n"
    "EXAMPLE: Matte sage ceramic mug, speckled glaze, 45° three-quarter "
    "on pale oak with coffee beans, warm ivory backdrop, 85mm, calm "
    "morning mood."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 780 characters; brief: under 120 words.
    assert ENTRY.strip() and len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    # Every photographic decision stays a fill-in slot; example included.
    for slot in ("[PRODUCT", "[ANGLE", "[SURFACE", "[BACKGROUND", "[LENS", "[MOOD"):
        assert slot in ENTRY, slot
    assert "\nEXAMPLE: " in ENTRY
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
