import os

ENTRY = """Kitchen Candle — inspired-by Mahogany Teakwood (original, public notes only)
One 220ml/70mm jar, 200.00g fill: 184.00g soy-coconut wax + 16.00g fragrance = 8.70% load on wax. Check each oil's IFRA candle maximum; obey the lowest.
Blend: rich mahogany 34% 5.44g, black teakwood 28% 4.48g, dark oak 22% 3.52g, frosted lavender 16% 2.56g. Wick: CD-10 cotton, glued, centred.
1) Warm jar 40°C. Melt wax in jug in water bath to 75°C, stirring; no direct heat/water splashes.
2) Off heat, 65°C: add fragrance, stir 2min. Hotter strips lavender top notes; cooler leaves oil unbound, sweating.
3) Pour 60°C slowly; tap bubbles out, centre wick, cool 24h at 20-22°C, lid.
Cure 7d min, 14d hot throw. Day-7, 2h test: lavender soapy → next pour 12% (1.92g), +0.64g mahogany; weak throw, pool reaches glass → 9.50% load (17.10g oil/182.90g wax), never past wax max.
Safety: fragrance oil flammable—bottles from flame, ventilate; trim wick 5mm, burn ≤4h, heatproof surface, never unattended, stop at 10mm wax."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
