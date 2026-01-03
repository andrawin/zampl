import os
import json

base_url = "https://raw.githubusercontent.com/andrawin/zampl/main/samples"
samples = {}

for folder in os.listdir("samples"):
    folder_path = os.path.join("samples", folder)
    if os.path.isdir(folder_path) and not folder.startswith('.'):
        files = []
        for file in sorted(os.listdir(folder_path)):
            if file.endswith(('.wav', '.ogg', '.mp3', '.flac')) and not file.startswith('.'):
                files.append(f"{base_url}/{folder}/{file}")
        if files:
            samples[folder] = files

with open("strudel.json", "w") as f:
    json.dump(samples, f, indent=2)

print("Generated strudel.json with", len(samples), "categories")
for key in samples:
    print(f"  {key}: {len(samples[key])} samples")
