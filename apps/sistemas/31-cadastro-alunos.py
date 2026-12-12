import json
from pathlib import Path
f=Path("alunos.json"); data=json.loads(f.read_text()) if f.exists() else []
while True:
 op=input("\\n1 listar 2 cadastrar 3 pesquisar 0 sair: ")
 if op=="0": break
 if op=="1":
  for a in data: print(a)
 elif op=="2":
  nome=input("Nome: ").strip(); turma=input("Turma: ").strip()
  if nome and turma: data.append({"nome":nome,"turma":turma}); f.write_text(json.dumps(data,ensure_ascii=False,indent=2))
 elif op=="3":
  q=input("Nome: ").lower()
  for a in data:
   if q in a["nome"].lower(): print(a)
