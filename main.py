import os

ENTRY = """Delina-inspired DIY perfume (about 30 ml)
You need a clean 30 ml glass spray bottle, 20 ml perfumer's alcohol (or 190-proof vodka), 2 ml distilled water, and small fragrance/essential oils.
1) Base first: 1 ml vanilla oil, 8 drops cashmeran, 8 drops musk, 3 drops incense, 4 drops cedar, 3 drops vetiver. Swirl gently.
2) Heart: 28 drops Turkish rose, 16 drops peony, 2 drops nutmeg. Swirl again.
3) Bright top: 16 drops lychee, 7 drops rhubarb, 10 drops bergamot.
4) Pour in the alcohol, then the water; cap and shake gently 30 seconds.
5) Macerate in a dark cupboard 2 weeks, shaking 10 seconds daily, then rest 2 days. The rose softens as the lychee-rhubarb sparkle settles over the warm vanilla-musk base.
Safety: alcohol is flammable—mix away from flames/heat, ventilate, label the bottle, keep from eyes and broken skin. Patch test first: dilute 1 spray in 1 teaspoon water, dab on inner elbow, wait 24 hours; if it itches or reddens, wash off and do not wear it."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
