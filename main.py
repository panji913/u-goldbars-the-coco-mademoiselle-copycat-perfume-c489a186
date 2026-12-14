import os

ENTRY = """Mademoiselle, My Way (10 ml spray)
You need: a 10 ml glass spray bottle, small funnel, 8 ml perfumer's alcohol (or high-proof vodka), and fragrance/essential oils below.
Base first: 6 drops patchouli, 3 vetiver, 5 vanilla, 6 white musk. Swirl 10 seconds.
Heart: add 8 May rose, 6 jasmine, 5 lychee fragrance oil. Swirl again; this juicy rose is the signature.
Top, saved for last so it stays bright: 7 bergamot (FCF) and 6 Sicilian/sweet orange.
Top up with alcohol to the shoulder, cap, shake gently, rest 48 hours in a dark cupboard, shaking once daily. Too sharp? Add 2 drops vanilla; too soft? Add 2 orange. Spray on pulse points; reapply after 4-6 hours.
Safety: patch-test first, keep from eyes/flames/children, do not ingest, and avoid sun on sprayed skin if your bergamot is not FCF.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY)
