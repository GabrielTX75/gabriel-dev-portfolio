# Organiza arquivos por extensão na pasta indicada (pré-visualiza antes).
from pathlib import Path
import shutil
p=Path(input("Pasta para organizar: ")).expanduser()
if not p.is_dir(): raise SystemExit("Pasta não encontrada.")
files=[x for x in p.iterdir() if x.is_file()]
for f in files: print(f.name,"->",f.suffix[1:].lower() or "sem_extensao")
if input("Mover arquivos? (s/N): ").lower()!="s": raise SystemExit("Cancelado.")
for f in files:
    folder=p/(f.suffix[1:].lower() or "sem_extensao"); folder.mkdir(exist_ok=True)
    dest=folder/f.name
    if not dest.exists(): shutil.move(str(f),str(dest))
print("Organização concluída.")
