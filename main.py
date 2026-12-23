import os
ENTRY = 'I stopped between 12 and 14 because the man who mashes my Close Door button before anyone can board deserved a floor of his own, with no door at all.'
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
# v2: final after draft review against the brief (specific floors, the hated Close Door button, punchline last).
