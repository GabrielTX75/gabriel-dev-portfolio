import json
from pathlib import Path
f=Path("prompts.json"); data=json.loads(f.read_text()) if f.exists() else []
while True:
 op=input("\n1 listar 2 adicionar 3 buscar 0 sair: ")
 if op=="0": break
 if op=="1":
  for i,x in enumerate(data,1): print(i,x["titulo"],"—",x["texto"])
 elif op=="2":
  t=input("Título: ").strip(); p=input("Prompt: ").strip()
  if t and p: data.append({"titulo":t,"texto":p}); f.write_text(json.dumps(data,ensure_ascii=False,indent=2))
 elif op=="3":
  q=input("Buscar: ").lower()
  for x in data:
   if q in x["titulo"].lower() or q in x["texto"].lower(): print(x)
