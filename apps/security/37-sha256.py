import hashlib
from pathlib import Path
p=Path(input("Caminho do arquivo: ")).expanduser()
if not p.is_file(): raise SystemExit("Arquivo não encontrado.")
h=hashlib.sha256()
with p.open("rb") as f:
 for chunk in iter(lambda:f.read(65536),b""): h.update(chunk)
print("SHA-256:",h.hexdigest())
