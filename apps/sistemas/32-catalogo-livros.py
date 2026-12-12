import json
from pathlib import Path
f=Path("livros.json"); books=json.loads(f.read_text()) if f.exists() else []
while True:
 op=input("\\n1 listar 2 adicionar 3 remover 0 sair: ")
 if op=="0": break
 if op=="1":
  for i,b in enumerate(books,1): print(i,b["titulo"],"-",b["autor"])
 elif op=="2":
  t=input("Título: "); a=input("Autor: ")
  if t and a: books.append({"titulo":t,"autor":a}); f.write_text(json.dumps(books,ensure_ascii=False,indent=2))
 elif op=="3":
  try: books.pop(int(input("Número: "))-1); f.write_text(json.dumps(books,ensure_ascii=False,indent=2))
  except (ValueError,IndexError): print("Número inválido")
