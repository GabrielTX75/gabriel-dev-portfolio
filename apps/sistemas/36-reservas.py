import json
from pathlib import Path
f=Path("reservas.json"); data=json.loads(f.read_text()) if f.exists() else []
while True:
 op=input("\\n1 listar 2 reservar 0 sair: ")
 if op=="0": break
 if op=="1":
  for r in data: print(r["data"],r["hora"],r["nome"])
 elif op=="2":
  d=input("Data AAAA-MM-DD: "); h=input("Hora HH:MM: "); n=input("Nome: ")
  if any(r["data"]==d and r["hora"]==h for r in data): print("Horário ocupado.")
  elif d and h and n: data.append({"data":d,"hora":h,"nome":n}); f.write_text(json.dumps(data,ensure_ascii=False,indent=2)); print("Reserva criada.")
