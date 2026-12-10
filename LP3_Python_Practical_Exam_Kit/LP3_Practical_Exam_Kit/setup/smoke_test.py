"""Run a syntax check on all Python practicals. Run from the kit root."""
from pathlib import Path
root = Path(__file__).resolve().parents[1]
files = sorted(root.glob("Group_*/*.py"))
for file in files:
    compile(file.read_text(encoding="utf-8"), str(file), "exec")
    print("OK:", file.relative_to(root))
print(f"\nSyntax check passed for {len(files)} Python programs.")
