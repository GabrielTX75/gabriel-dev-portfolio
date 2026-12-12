# Agenda simples persistida em JSON
import json
from pathlib import Path
f=Path("contatos.json")
dados=json.loads(f.read_text()) if f.exists() else {}
while True:
    op=input("\n1 listar 2 adicionar 3 buscar 0 sair: ")
    if op=="0": break
    if op=="1":
        for nome,tel in dados.items(): print(nome,":",tel)
    elif op=="2":
        nome=input("Nome: ").strip(); tel=input("Telefone: ").strip()
        if nome and tel: dados[nome]=tel; f.write_text(json.dumps(dados,ensure_ascii=False,indent=2))
    elif op=="3":
        nome=input("Nome: ").strip().lower()
        for n,t in dados.items():
            if nome in n.lower(): print(n,":",t)
