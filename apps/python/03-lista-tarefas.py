# Lista de tarefas salva em tarefas.txt
from pathlib import Path
FILE=Path("tarefas.txt")
def load(): return FILE.read_text(encoding="utf-8").splitlines() if FILE.exists() else []
def save(items): FILE.write_text("\n".join(items),encoding="utf-8")
items=load()
while True:
    print("\n1 listar | 2 adicionar | 3 concluir/remover | 0 sair")
    op=input("> ")
    if op=="1":
        for i,t in enumerate(items,1): print(f"{i}. {t}")
    elif op=="2":
        t=input("Nova tarefa: ").strip()
        if t: items.append("[ ] "+t); save(items)
    elif op=="3":
        for i,t in enumerate(items,1): print(i,t)
        try: items.pop(int(input("Número: "))-1); save(items)
        except (ValueError,IndexError): print("Número inválido")
    elif op=="0": break
