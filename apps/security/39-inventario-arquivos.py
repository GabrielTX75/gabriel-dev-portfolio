from pathlib import Path
root=Path(input("Pasta para inventariar: ")).expanduser()
if not root.is_dir(): raise SystemExit("Pasta não encontrada.")
for p in sorted(root.rglob("*")):
 if p.is_file():
  try: print(f"{p.stat().st_size/1024:9.1f} KB  {p.suffix or '[sem extensão]'}  {p.relative_to(root)}")
  except OSError: pass
