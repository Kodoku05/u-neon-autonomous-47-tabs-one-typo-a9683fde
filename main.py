from pathlib import Path


line = "The typo was in my apology for the last typo, so I opened 47 tabs: one to fix it, 46 to stop it becoming a series."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
