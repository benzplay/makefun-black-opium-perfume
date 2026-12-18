#!/usr/bin/env python3
"""Write a beginner Black Opium-inspired perfume recipe to /output/entry.txt."""
import os

ENTRY = """Black Opium-inspired perfume, 30g batch (15% scent)
Weigh on a 0.01g scale into a clean glass beaker:
Vanilla absolute 1.30g
Coffee CO2 extract (black coffee) 0.80g
Jasmine absolute 0.55g
Orange blossom absolute 0.45g
Pear accord oil 0.50g
Patchouli essential oil 0.35g
Cedarwood essential oil (cedar) 0.30g
Pink pepper essential oil 0.25g
Perfumer's alcohol (190-proof ethanol) 25.50g
Mix base to top: patchouli, cedar, vanilla, coffee, jasmine, orange blossom, pear, pink pepper. If vanilla is thick, warm beaker in lukewarm water; stir 2 minutes. Add alcohol slowly, stir until clear, funnel into a dark glass spray bottle, label and date it.
Macerate 2-4 weeks (3 ideal) in a cool dark cupboard, shake daily in week 1, then weekly. Rest 48 hours before use; coffee and vanilla soften and blend.
Patch test first: spray inner elbow, wait 24 hours; stop and wash if redness, itching or burning occurs. Flammable: keep from flame, eyes, children and broken skin. External use only."""


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry is whitespace-only"
    lowered = text.lower()
    for keyword in (
        "black coffee", "vanilla", "jasmine", "orange blossom", "pear",
        "pink pepper", "patchouli", "cedar", "g", "macerate", "patch test",
        "24 hours", "flammable",
    ):
        assert keyword in lowered, f"missing keyword: {keyword}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
