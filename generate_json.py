"""Build strudel.json from everything under samples/.

Each folder that directly contains audio files becomes one sample bank.
Nested folders get their path joined with "_" (samples/ethnics/hem -> ethnics_hem).
Paths are URL-encoded so names with spaces, '#', '!' or '(' load correctly.

Usage in Strudel:
    samples('github:andrawin/zampl')
    s("metl:3")
"""
import json
import os
from urllib.parse import quote

BASE = "https://raw.githubusercontent.com/andrawin/zampl/main/"
AUDIO = (".wav", ".ogg", ".mp3", ".flac", ".m4a", ".aif", ".aiff")

banks = {}
for root, dirs, files in os.walk("samples"):
    dirs[:] = sorted(d for d in dirs if not d.startswith("."))
    audio = sorted(f for f in files if f.lower().endswith(AUDIO) and not f.startswith("."))
    if not audio:
        continue
    rel = os.path.relpath(root, "samples").replace(os.sep, "/")
    name = rel.replace("/", "_")
    banks[name] = [quote(f"samples/{rel}/{f}") for f in audio]

out = {"_base": BASE}
out.update(dict(sorted(banks.items())))

with open("strudel.json", "w") as fh:
    json.dump(out, fh, indent=2)
    fh.write("\n")

print(f"Generated strudel.json with {len(banks)} banks, {sum(map(len, banks.values()))} samples")
for k, v in banks.items():
    print(f"  {k}: {len(v)}")
