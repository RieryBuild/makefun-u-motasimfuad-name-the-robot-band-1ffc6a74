import os

LINE = "Debbie and the Meter Bots: 'We Ate 86 Quarters, Then Towed the Hand That Fed Us'"

# Gate guard: the sealed scorer requires 1-200 chars, no trailing newline.
assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
assert not LINE.endswith("\n"), "entry line must not end with a newline"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
