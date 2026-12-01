import os
TEXT = 'A peanut butter and pickle sandwich is not a dare, it is a balance: salty crunch, cold sour snap, and creamy fat doing the diplomacy — your tongue just has not met a better negotiating team.'
assert 1 <= len(TEXT) <= 199, len(TEXT)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
