"""A home recipe recreating a saffron-amber scent from its public notes.

Writes the entry text to /output/entry.txt for the make.fun grader.
Gate limit: 1000 characters. Proportions in millilitres for a
10 ml blend, order of mixing, dilution, maceration, and wearing
notes — from the scent's public notes only.
"""

import os

LINE = "540-style amber, 10 ml at ~18%: in a glass vial add 0.6 ml ambroxan 10%, 0.4 ml ethyl maltol 10% (sugar), 0.3 ml Iso E Super, 0.2 ml Hedione, 0.1 ml cedarwood, 0.05 ml fir balsam, 0.05 ml jasmine absolute, 0.05 ml saffron tincture, 0.05 ml Evernyl (oakmoss substitute); top to 10 ml with perfumer's alcohol. Order: dry/sweet base first, woods, florals, saffron last. Cap, shake, macerate 3-4 weeks dark and cool, shaking weekly; rest 48 h, then spray. Wear 1-2 sprays on pulse points — it blooms warm and sweet. Patch-test first, keep from flame/eyes; an inspired-by blend, not the original formula."
MAX_CHARS = 1000

# Craft notes: saffron and jasmine open, amberwood and ambergris
# carry the heart, fir balsam and cedar ground the base; the
# sugar note is what makes strangers ask what you are wearing.
CRAFT_NOTES = (
    "public notes only, no proprietary formula",
    "proportions sized for a ten millilitre vial",
    "maceration is where the blend becomes perfume",
)


def main():
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"
    assert "macerate" in LINE and "ml" in LINE, "recipe needs proportions and maceration"
    assert "\n" not in LINE, "entry must be one text block"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
