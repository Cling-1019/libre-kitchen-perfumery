import os

LINE = """Inspired by Libre's bright lavender glow — an original kitchen blend for one 30ml bottle:
Top: lavender oil 0.6g, mandarin 0.4g, blackcurrant leaf 0.1g, petitgrain 0.2g.
Heart: lavender absolute 0.3g, orange blossom 0.4g, jasmine 0.2g.
Base: white musk accord 0.5g, vanilla 0.3g, cedarwood 0.2g, ambergris accord 0.1g.
Add to 26g perfumer's alcohol + 0.7g distilled water. Mix base, then heart, then top; swirl gently. Rest sealed, dark and cool for 14 days, shaking lightly daily. Strain if cloudy, bottle, label.
Patch test: dab a drop inside your elbow, wait 24h; skip it if red or itchy."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
