import os

RECIPE_LINES = [
    "Inspired-by Black Opium, 30 g batch (about 35 ml).",
    "Weigh (0.01 g scale) into a clean glass bottle:",
    "perfumer's alcohol 95% 25.50 g; vanilla absolute 10% 1.20 g;",
    "coffee absolute 10% 0.90 g; jasmine absolute 10% 0.60 g;",
    "orange blossom absolute 10% 0.45 g; pear accord 10% 0.35 g;",
    "pink pepper oil 10% 0.20 g; patchouli oil 0.30 g;",
    "cedarwood oil 0.30 g; distilled water 0.20 g. Total 30.00 g.",
]

STEPS = [
    "Steps: add patchouli, cedar, vanilla, coffee; swirl 1 minute.",
    "Add jasmine, orange blossom, pear, pink pepper; swirl again.",
    "Pour in alcohol slowly, then water; cap, shake gently 30 seconds.",
    "Label/date. Macerate dark/cool 14 days, shake daily, cure 7 more",
    "days untouched; rest 48 hours after any adjustment.",
    "Coffee/vanilla lead, white flowers soften, pear/pink pepper sparkle,",
    "patchouli/cedar hold the dry-down.",
    "Safety: flammable; keep from flame/eyes. Patch-test one spray on",
    "inner elbow, wait 24 hours, stop if red/itchy. Not on broken skin,",
    "in pregnancy, or children. Store from heat/sunlight.",
]


def main():
    text = "\n".join(RECIPE_LINES + STEPS) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
