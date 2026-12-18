import os

ENTRY = """Inspired by Black Opium, 50 g beginner batch

Fragrance 7.5 g:
- Vanilla absolute (or vanillin) 2.0 g
- Coffee CO2 extract 1.5 g
- Jasmine absolute 1.0 g
- Orange blossom absolute (or neroli) 0.8 g
- Pear accord (ester blend) 0.7 g
- Patchouli essential oil 0.7 g
- Cedarwood essential oil 0.5 g
- Pink pepper essential oil 0.3 g
Carrier: 42.5 g perfumer's alcohol or 190-proof neutral spirit = 50.0 g at 15%. All amounts suit a kitchen scale.

Method: In a clean glass bottle weigh base notes first: vanilla, coffee, patchouli, cedar. Add jasmine, orange blossom, pear, then pink pepper. Cap, rest concentrate 48 hours, add alcohol, shake gently.

Macerate 2-4 weeks in dark glass away from heat/light, shaking daily week one. Filter through a coffee filter into a spray bottle.

Patch test inside the elbow; wait 24 hours, stop if red or itchy. Flammable: keep from flame and eyes. Never use concentrate undiluted on skin."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
