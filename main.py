import os

TEXT = (
    "Midnight Counter (30g, 20% oils): perfumer's alcohol 24.00g; coffee absolute/CO2 1.80g; "
    "vanilla absolute 1.20g; jasmine absolute 0.45g; orange blossom absolute 0.30g; pear accord 0.35g; "
    "pink pepper CO2 0.15g; patchouli oil 0.45g; cedarwood oil 0.30g. "
    "Warm alcohol in glass to hand-warm; dissolve vanilla, patchouli and cedar first, then coffee until almost black, "
    "then jasmine and orange blossom, pear next, pink pepper last for sparkle. Cap and shake 30 seconds. "
    "Macerate dark and cool 14 days, shaking daily in week 1; chill 24h, coffee-filter, then cure 7 more days before wearing. "
    "Patch test: 1 drop on inner elbow, wait 24h; stop if red or itchy; avoid eyes and broken skin; flammable. "
    "Coffee stays bitter and dark, vanilla only rounds it: deep gourmand, not cafe latte."
)


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    for term in ("coffee", "vanilla", "jasmine", "orange blossom", "pear",
                 "pink pepper", "patchouli", "cedar", "Macerate", "cure",
                 "Patch test", "g;"):
        assert term in TEXT, term
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"{len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
