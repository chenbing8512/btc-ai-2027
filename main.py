import os

LINE = "By the end of 2027, Bitcoin will likely trade above $150,000, and AI agents \u2014 not people \u2014 will sign more than half of all Bitcoin transactions."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)
print(f"Wrote {len(LINE)} characters to /output/entry.txt")
