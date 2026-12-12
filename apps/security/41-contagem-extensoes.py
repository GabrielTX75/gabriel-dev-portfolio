from pathlib import Path
from collections import Counter
p=Path(input("Pasta: ")).expanduser()
if not p.is_dir(): raise SystemExit("Pasta inválida.")
c=Counter(x.suffix.lower() or "[sem extensão]" for x in p.rglob("*") if x.is_file())
for ext,n in c.most_common(): print(f"{ext}: {n}")
