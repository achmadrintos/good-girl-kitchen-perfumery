"""Write the Good Girl-inspired kitchen perfumery recipe entry."""

import os

ENTRY = """Good Girl-inspired perfume, 30 g batch (20% concentrate)
Almond-coffee sparkle, a tuberose and jasmine sambac heart, then tonka, cacao and vanilla in a sweet warm base.
Weigh (0.1 g scale) into a dark glass bottle: tuberose absolute 1.4 g, jasmine sambac absolute 1.2 g, coffee absolute 0.8 g, almond accord 0.7 g, tonka bean absolute 0.7 g, cacao absolute 0.6 g, vanilla absolute 0.6 g, perfumer's alcohol (96% ethanol) 24.0 g.
Warm capped absolutes in warm (not hot) water 5 minutes to pour. Add to bottle, swirl, add half the alcohol, shake 1 minute, add the rest, shake again.
Macerate 3 weeks cool and dark, shaking daily in week 1, then weekly. If cloudy, coffee-filter it, cure 3 more days, decant to a spray bottle, label with the date.
Patch-test inside the elbow 24 hours; stop if it itches/reddens. Cosmetic-grade materials only, within supplier limits; never bitter-almond oil. Avoid eyes, broken skin, flames; do not ingest; keep from children. Inspired-by, not the original."""


def main() -> None:
    # Concentrate is 6.0 g in 24.0 g alcohol: a 30 g, 20% small batch.
    assert 1 <= len(ENTRY) <= 1000
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
