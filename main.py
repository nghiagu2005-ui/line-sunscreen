# Entry program for the Sell Sunscreen to a Vampire bounty: writes the
# line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
import os

TEXT = "SPF 5000 'Daywalker' - because the sun is the only stake that never misses. One coat at dusk, and you can finally watch the sunrise you have only ever read about in other people's diaries."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), "chars")
