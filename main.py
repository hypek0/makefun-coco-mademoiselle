import os

os.umask(0o022)

recipe = (
    "Coco-inspired (not the formula), 10 g at 20%: weigh 2.00 g concentrate on a 0.01 g scale — "
    "bergamot FCF 18% (0.36 g), sweet orange 12% (0.24), jasmine accord 14% (0.28), "
    "rose accord 12% (0.24), lychee accord 6% (0.12), patchouli 10% (0.20), vetiver 6% (0.12), "
    "vanilla accord 10% (0.20), white musk accord 12% (0.24); total 100%. "
    "Add base, then heart, then citrus into a glass vial, top to 10.00 g with perfumer's alcohol, "
    "cap and roll gently. Rest dark; blotter-test days 3, 7 and 14, spray only after day 14. "
    "Too sharp: swap 0.05 g bergamot for 0.05 g musk. "
    "Too sweet: swap 0.05 g vanilla for 0.05 g vetiver. "
    "Patch-test, follow each supplier's IFRA limit, keep off broken skin; flammable."
)

folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(folder, exist_ok=True)

target = os.path.join(folder, "entry.txt")
with open(target, "w", encoding="utf-8") as handle:
    handle.write(recipe + "\n")

os.chmod(target, 0o644)
